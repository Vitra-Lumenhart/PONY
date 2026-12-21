# Contributing to PONY

A measurement, a failed reproduction or a small correction is welcome. You can [submit a physical measurement](docs/MEASURE.md) without installing anything. To report a viewer problem, give the atlas revision, sample number and calibration frame.

For a code change, start from the current main branch, give your branch a short descriptive name, and include a test or an example that another person can run offline.

```sh
make check
# Only needed for Blender changes, using Blender 4.3.2
make check-model
```

The first command uses Python 3.10+, GNU Make, a C11 compiler, Node.js and sha256sum. It checks the snapshots, both optical archives, the offline viewers and the replay code. Rebuild in a disposable checkout because the generation scripts overwrite their own outputs.

- Keep each observation labeled as simulated, replayed or measured. Include units, coordinate frame, source revision and uncertainty where relevant.
- Preserve upstream files in `third_party/`. For a new dependency, document the revision, files, license and permission to redistribute. See [provenance](third_party/README.md).
- Avoid credentials, network addresses, unconsented imagery and device identifiers. Prefer a synthetic fixture.
- Contributions of original code are welcome under the [project MIT license](LICENSE). Credit other authors and keep their notices intact.

PONY uses an offline test suite. Changes requiring devices should explain how to exercise the same interface without hardware.
