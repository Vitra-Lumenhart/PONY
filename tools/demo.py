"""Three deterministic, hardware-free checks that exercise PONY's public interfaces."""
import csv
import io
from pathlib import Path
import subprocess
import sys
from statistics import median
from math import dist

from compare_view import read, VIEW

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from pony.timecode import decode, plan


def main():
    first, second = read("r001"), read("r002")
    shift = median(dist(first[k], second[k]) for k in first)
    print(f"Optics     view {VIEW}  |  {len(first)} paired LEDs  |  median shift {shift:.1f} px")

    samples, t, end = [], 0, 0
    for level, duration in plan(42):
        end += round(duration * 1_000_000_000)
        while t < end:
            samples.append((t, 5 + 40 * level))
            t += 33_333_333
    result = decode(samples)
    assert result["valid"] and result["decoded"] == 42
    print(f"Timecode   {len(result['pulses'])} pulses  |  decoded token {result['decoded']}")

    data = io.StringIO()
    writer = csv.writer(data, lineterminator="\n")
    writer.writerow("t_s,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps,stationary".split(","))
    for i in range(280):
        moving = 160 <= i < 200
        writer.writerow((i / 20, 0, 0, 1, .1, -.15, .3 + 30 * moving, int(not moving)))
    p = subprocess.run([str(ROOT / "build/pony_imu_replay"), "20"],
                       input=data.getvalue(), capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr)
    row = list(csv.DictReader(io.StringIO(p.stdout)))[-1]
    yaw = float(row["yaw_relative_deg"])
    assert abs(yaw - 60) < 1 and row["yaw_absolute_observable"] == "0"
    print(f"IMU        60° commanded in simulation  |  {yaw:.2f}° relative yaw")
    print("All inputs synthetic. No hardware was accessed.")


if __name__ == "__main__":
    main()
