# White Fang · Cloarks Optical Instrument

Can a camera send one reference image per second while reporting LED motion on every frame? Try the rates independently before connecting a camera.

## Run the replay

Use a C11 compiler, make and Python 3 on Linux. Run in this directory.

```sh
make test
mkdir -p demo
cd demo
printf 'caps\nstatus\nrun 60\n' | ../coi
```

With no arguments the fixture moves one red, amber and green patch across a 64 × 36 frame. For your own tightly packed, processed NV12 file use `../coi sample.nv12 640 360`. Width must be divisible by eight and height by four. Both are bounded at 8192. Keep captures private. PGM files contain recognizable scene detail.

Run interactively with these lines.

```text
begin
set photo 30
set light 2
set rag 1
commit
run 60
quit
```

Each divisor selects frames starting at sequence one. Zero disables that output. At 30 input frames per second the defaults correspond to 1, 15 and 30 Hz. Replay runs as fast as the host permits. It makes no timing or sensor-rate claim.

Commands are lowercase ASCII lines. Use caps, status, begin, abort, commit, restore, set, run and quit. Changes outside a transaction apply immediately. An invalid operation cancels a pending transaction. Run accepts 1–10000 frames. Divisors accept 0–10000. Restore resets divisors without rewinding the input. Each command reports OK, ERR or EOF. Frame lines begin with a JSON object. Filter on the opening brace when recording measurements.

- luma_photo names an exclusive-create PGM of unscaled Y codes. Existing files produce photo_error. Use a fresh working directory for each run.
- Y8x4 contains 32 row-major cell means. No radiometric calibration is implied.
- centroids contains one weighted image-wide center per color, or null. Coordinates start at the upper left pixel center (0,0). Multiple sources of the same color merge. These are candidates, not identities. The conversion assumes limited-range BT.601. Clip risk counts threshold crossings and cannot recover saturated colors.
- acquisition_ns is null because an untimed file supplies no hardware timestamps.

The reference executable has no camera, motor, firmware or network access. It reads standard input and optional NV12 data and writes local images. [Instrument specification and qualification plan](SPEC.md) · [White Fang Echo](../echo/)
