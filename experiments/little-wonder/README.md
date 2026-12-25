R072C: At startup resolve P4 separately. Save unambiguous configuration yaw locally for this machine. Recover from malformed rows or conflicts matching the backup. Otherwise retry every 15 seconds without writing servos. A missing key in a nonempty file with no backup uses vendor default zero. No physical alignment measurement. Remove the local trim.json after mechanical reindexing. Reinstall restarts this service.

# Little Wonder | Topgro source checkpoint, R072

**Mission:** let PiDog look around continuously. Record whether the head actually turns, returns to center and continues after the laptop disconnects. A servo write is not a position measurement.

## What came from Topgro

The December 24 R067 intake contains three generations of the same instrument. The archive preserves their original flags and code for reproducibility. Do not launch all three. They use the same local port. The poster lives in the original triad server as LIGHT_HTML on /room. Its contents match the historical R035 copy. This is a selected source snapshot, without private machine data, credentials, live feeds or a bootable system image.

| Source | Role |
|---|---|
| [Adjoint poster](archive/adjoint.html) | Original extracted HTML. Requires the original /frame and /light endpoints. |
| [R005J](archive/DSR_R005J_little_wonder.py) | Inject the first witness into the upstream room page |
| [R005K](archive/DSR_R005K_head_witness.py) | Check camera and IIO observations |
| [R005M](archive/DSR_R005M_active_gaze.py) | Explore yaw and compare before/after windows |
| [Field calculation](field.py) | Extracted numerical core and original synthetic test with standalone imports |
| [R072](yaw.py) | Local continuous yaw, independent of browser and transport |

The adjoint scatters row and column samples back onto a 96 by 54 grid and normalizes by coverage. This reconstructs an image field. It does not locate a physical lamp or establish a direction in the neck frame. R005M chose random angles. R072 continues exploration without treating an unidentified ADC as a photometer. Test a repeatable head-relative response to a fixed lamp before weighting future target choices. Never use an external camera's whole-frame brightness as a head-relative measurement.

## Offline tests

Run python3 test_yaw.py without hardware. With numpy and scipy installed run python3 field.py and each historical Python script with --self-test. No motor commands required.

## Local deployment only

This is a local autonomy option, independent of Topgro and Matrix. Use only if the hardware switch independently cuts servo power in the actual wiring and autonomous restart is desired. Software cannot read or verify that switch. Power restoration can move the head immediately to the current command. Start on a supported chassis near neutral with cables and joints clear, power cutoff in reach, and no other motor program. The vendor PWM timer is shared. Locks exclude cooperating controllers only. No torque, stall or position feedback. Supervise initial operation. This is not qualified for unattended use.

From a client with an already authenticated SSH alias pony, run bash install-from-gram.sh once. It installs a user service on the dog, requests user lingering if needed, and starts motion immediately. Expect center, +4, center, -4, center, then varied targets within four degrees of calibrated yaw with 3–10 second pauses. Position changes are requested in one-degree increments. Hardware errors stop the service. Linger=yes is required for user service startup without login.

Stop and disable future startup with ssh pony 'systemctl --user disable --now pony-little-wonder.service'. A normal stop requests center. Use the hardware cutoff for immediate power removal. To resume use ssh pony 'systemctl --user enable --now pony-little-wonder.service'. Installation does not modify the Topgro gateway, SSH trust, Matrix or camera configuration.

## Next receipt

Record the actual observed directions, center return, any cable interference, switch behavior, and continued looks after SSH disconnect. Check those observations before increasing travel or adding axes. Preserve the existing service as the single local owner. Topgro supervision remains unimplemented in this local option.
