# R043 — Vendor application retirement / replacement chassis

B is the development chassis. A remains unchanged as an optical reference.
The target runtime must not execute addx_app, including at boot. The current
kernel, sensor driver and ISP/encoder drivers may be retained; these are not
the vendor application. No camera recording.

## Run from Gram

    python3 tools/cloarks_retire_vendor.py --retire

This checks the exact chassis, root and native application identity, collects
a private local inventory, backs up the raw MTD partitions and checks their
lengths and SHA-256 hashes, then blocks the original program's executable
path and stops its process. It unlinks the path on a recognized writable
filesystem; on an immutable filesystem it installs a non-executable RAM
bind mount. Neither operation securely erases raw flash. The latter does
not persist across reboot. The existing watchdog is not modified, so the
native process could return after reboot. Do not power-cycle until a new boot
path is qualified. If SSH is lost, the retirement outcome is unverified.

The raw flash includes owner configuration, which must remain private. Do
not commit, upload or share the recovery directory. Raw MTD reads are not
proof of bootloader recovery, particularly for NAND; a working rescue boot
must be established before any flash rewrite.

### Replacement video

Compile tools/cloarks_video_probe.c on Gram for ARMv5TE and run against the
video character devices only after successful retirement. Probe verifies
standard V4L2 capture capability and enumerates formats; no frames, no
configuration writes. The result selects standard V4L2 versus an Anyka
vendor-driver ABI adapter.

The extracted addx_app ELF links libc, libstdc++, libgcc, libssl and
libcrypto dynamically; it does not list an independent dynamic Anyka video
SDK library. Do not assume the app's video functions survive its exit.

Potential upstream references:
- https://github.com/OpenIPC/linux (anyka-ak3918av100 branch)
- https://github.com/KD0000001/ak3918av100 (SDK lead; validate board/ABI)
- https://github.com/OpenIPC/divinus (AK3918 support marked in progress)
- https://openipc.org/cameras/vendors/anyka (AV100 work in progress)

Do not flash a generic image based on SoC name alone. Qualify sensor SC3332,
ISP, HEVC and RTL8188FTV Wi-Fi with the current kernel first, preferably
from RAM, and retain the proven MS32006 motor backend. The final flash image
must exclude addx_app and replace its boot/supervisor dependency. The
acceptance test is fresh video across bounded motor movements in a single
boot with no native PID, no vendor executable in active firmware, and no
recording writes. A hardware-live test is still required.
