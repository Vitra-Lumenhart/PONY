# Little Wonder

What can a robot learn by turning its head? Try a short sequence of looks on your computer, find bright regions in a photograph, or run continuous head movement on a SunFounder PiDog V2.

The movement routine explores small angles at random. The photo experiment runs separately. The robot does not yet turn toward detected lights.

## Try it in a minute

[Download PONY](https://github.com/Vitra-Lumenhart/PONY/archive/refs/heads/main.zip), extract the ZIP and open a terminal in the extracted repository. Use Python 3.10 or later. On Windows, substitute `py` for `python3` if needed.

```sh
cd experiments/little-wonder
python3 preview.py
```

Read the rows from top to bottom. Each circle marks a target angle. The center column is straight ahead. The first four looks are +4°, center, −4°, center. The rest vary. Try `python3 preview.py --seed 7 --looks 20` for another repeatable sequence. This preview needs only Python and never contacts a robot.

## Find light in a photo

Use a virtual environment for the optional image tools. From the Little Wonder directory on macOS or Linux, run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r optics/requirements.txt
.venv/bin/python optics/field.py
.venv/bin/python optics/analyze.py "path/to/photo.jpg"
```

Replace the last path with your own photo. On Windows use `.venv\\Scripts\\python.exe` in place of `.venv/bin/python`. Images stay on your computer.

The first script checks the calculation on a synthetic image with two bright regions. The second prints candidate centers and bounding boxes in a centered 2304 × 1296 crop, measured from the upper left. A reflection can look like a lamp. An empty list means no region met the detector's criteria.

The [field calculation](optics/field.py) samples rows and columns of a 96 × 54 grid. Its adjoint puts samples back at their original locations. Dividing by the number of contributions reconstructs the grid. Coverage describes sampling, not confidence in a light source.

## Optional hardware experiment

**Installing starts physical movement immediately and enables it at boot.** This is experimental. Use a supported PiDog with clear head travel, known mechanical alignment, an independent servo power cutoff and no other motor controller. Stay nearby during operation. The program has no switch readback, stall detection or measured joint position. The first center command may move farther than four degrees if the head starts off center.

You need Raspberry Pi OS with user systemd, a working [SunFounder setup](https://docs.sunfounder.com/projects/pidog/en/latest/), the Robot HAT Python package and the usual PiDog calibration file at `~/.config/pidog/pidog.conf`. The Pi user must have hardware access and permission to enable lingering for boot startup. On your computer, use OpenSSH with a previously verified host key and key-based login.

Replace `my-pidog` with your SSH alias or `user@host`. Run these commands from Little Wonder on your computer.

| Task | Command |
|---|---|
| Install and begin | `python3 control.py my-pidog install` |
| Check service and recent commands | `python3 control.py my-pidog status` |
| Stop and disable boot startup | `python3 control.py my-pidog stop` |
| Resume and enable boot startup | `python3 control.py my-pidog start` |

For a virtual environment on the Pi, append `--python /absolute/path/to/bin/python3` to the install command. Alternatively, run `bash robot/install.sh` directly on the Pi with the correct environment active. The Pi runs the loop locally after installation. Closing the laptop does not stop motion.

Only yaw channel P4 receives commands. Targets stay within ±4° of the configured center, with 3–10 second pauses. A normal stop requests center. Use the hardware cutoff for immediate power removal.

**Calibration and recovery.** A missing head entry in a nonempty configuration uses the last saved local trim or the vendor zero default. Zero is unmeasured. If conflicting entries cannot be resolved against the local backup, the service waits and retries every 15 seconds. Check the service log for actual command records. After reindexing the head, stop the service, recalibrate and remove the stale backup at `~/.local/state/little-wonder/trim.json` before restarting.

## Check or remove the software

Run `python3 -m unittest discover -s tests` on your computer to test movement planning and calibration handling. Tests simulate movement. Physical behavior still needs verification on your kit.

To uninstall, run the stop command first. On the Pi remove `~/.config/systemd/user/pony-little-wonder.service` and the installed `~/.local/share/little-wonder/yaw.py`, then run `systemctl --user daemon-reload`. Lingering is a user-wide setting and remains unchanged.

[Back to PONY](../../README.md) · [License](../../LICENSE)
