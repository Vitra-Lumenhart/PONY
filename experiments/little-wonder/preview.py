"""Preview the same sequence as the robot without opening a device or socket."""
import argparse
import random
from robot.yaw import next_angle


def sequence(count, seed):
    rng = random.Random(seed)
    angle = 0
    for step in range(count):
        angle = (4, 0, -4, 0)[step] if step < 4 else next_angle(angle, rng)
        yield angle, rng.uniform(3, 10)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--seed", type=int, default=25)
    cli.add_argument("--looks", type=int, default=12)
    args = cli.parse_args()
    print("Little Wonder  |  simulated yaw, starting at center")
    print("   -4       0       +4    target   pause")
    for angle, delay in sequence(args.looks, args.seed):
        row = list("--------|--------")
        row[8 + 2*angle] = "o"
        print(f"    {''.join(row)}     {angle:+2} deg   {delay:.1f} s")
