# PONY · PiDog V2 laboratory

**How much can a camera learn from eleven lights on a robot dog?**

Explore the SunFounder PiDog V2 from your own computer. Preview head movement, analyze light in a photo, open the Blender model or replay inertial measurements. If you have a PiDog, a single measurement can help settle a question the software cannot answer.

[Try Little Wonder](experiments/little-wonder/) · [Explore the optics](#start-with-the-lights) · [Run the demo](#run-the-demo) · [Open the rig](#open-the-rig) · [Contribute a measurement](#which-hip-spacing-matches-your-dog)

![Projected locations for the same eleven chest LEDs under two mounting assumptions. Circles show the vertical board and crosses show the tilted board.](docs/chest-projection.svg)

## [White Fang · Cloarks Optical Instrument](white-fang/coi/)\n\nReplay synthetic LED motion or an NV12 recording in C. Compare independent photo, illumination and centroid sampling rates.\n\n## [White Fang · Echo and acoustic direction](white-fang/echo/)

Follow a moving head’s ultrasonic range or try three-microphone delay estimation with synthetic sound. The stock collar reports a bearing. Live three-track mixing needs a separate compatible audio input.

## [PiDog V2 field guide](field-guide/)

[Illustrated head wiring repair](field-guide/visuals/README.md#four-loose-head-wires) · [Manufacturer image addresses](field-guide/visuals/map.json)

Start with a [symptom](field-guide/diagnostics.md), a [part or port](field-guide/catalog/parts.csv), or an [assembly step](field-guide/atlas/README.md). For example, [an ultrasonic return of −1](field-guide/diagnostics.md#q16) leads to the two signal wires, the matching drawing and the manufacturer’s test. [Machine-readable entry point](field-guide/manifest.json).

## Habitat · PiDog and Cloarks

[Explore the shared light field](habitat/README.md) · [Device inventory](habitat/targets.json)

Replay a turn through the PiDog neck rig, place directional measurements in centimetre voxels and test alternating camera observations. The synthetic suite runs without a robot. Hardware integrations are optional.

## Little Wonder

See how a PiDog looks around with a small, repeatable head movement experiment. From the extracted repository, run this command with Python 3.10 or later. No robot or additional packages are needed.

```sh
python3 experiments/little-wonder/preview.py
```

[Open the Little Wonder guide](experiments/little-wonder/) for photo analysis and optional robot setup. The hardware version runs independently on the Pi after installation.

## Start with the lights

[Download the project ZIP](https://github.com/Vitra-Lumenhart/PONY/archive/refs/heads/main.zip), extract it, and open **`optics/r002/index.html`** in your browser. Everything the viewer needs lives in that file. It works offline and never requests camera access.

1. Start at **sample 806**. All eleven chest LEDs are in view. Choose a calibration frame to see which channels the experiment would illuminate.
2. Open `optics/r001/index.html` beside it at the same sample. R001 assumes a vertical board. R002 tilts it 28° and moves the emitter centers to follow the carrier.
3. Try another sample in both viewers. Look for an emitter that disappears behind a part of the body.

We chose 806 because the difference is easy to see. At 1920 × 1080, the median shift in that view is **41.1 pixels**. Across all 11,435 chest projections visible in both simulations, it is **5.24 pixels**. The two studies share 4,096 virtual camera setups. Neither board placement has been measured on a physical V2.

[Read the paired experiment](optics/r002/README.md) · [Inspect the comparison data](optics/r002/comparison.json) · [See how the figure is drawn](tools/compare_view.py)

## Run the demo

On Linux, use Python 3.10+, GNU Make and a C11 compiler. No Python packages, ROS installation or robot are required.

```sh
git clone https://github.com/Vitra-Lumenhart/PONY.git
cd PONY
make demo
make test
```

The demo reads both atlases, decodes a pulse train without being told the original token, and estimates a turn from biased gyroscope samples. A reference run produced the following output.

```text
Optics     view 806  |  11 paired LEDs  |  median shift 41.1 px
Timecode   14 pulses  |  decoded token 42
IMU        60° commanded in simulation  |  59.98° relative yaw
All inputs synthetic. No hardware was accessed.
```

[Replay your own data](docs/REPLAY.md) · [Inspect the timecode](src/pony/timecode.py) · [Explore Raspberry Pi 4 sensing](docs/IMU_RF_PI4.md)

## CLOARKS instrument commissioning

[Read the commissioning plan and run the read-only preflight](optics/cloarks/README.md). It inventories an explicitly identified development camera without issuing actuator commands. The physical motion qualification and camera calibration remain separate from the offline optics demo.

## Open the rig

<p align="center"><img src="model/joel_reference_preview.png" width="600" alt="Three-quarter Blender render of the articulated PiDog reference in its zero-joint pose"></p>

Open [the Blender scene](model/PONY_Joel_Reference_R002.blend) from your local copy. In Pose Mode, select a joint, press **R Y Y** for local Y, move the mouse and press **Esc** to return to the original pose. The 12 moving joints follow the axes in [Joel Baptista’s PiDog ROS 2 model](https://github.com/Joel-Baptista/pidog_ros2). The preview shows the source model at joint zero.

The [Blender importer](model/build_joel.py) checks the transforms of 31 visual links at zero and in a mixed pose. The two optical scenes use their own simplified geometry. The mechanical rig still needs physical registration before its surfaces can predict optical occlusion.

[Model notes and build instructions](model/README.md) · [Joint coordinates and numerical checks](model/joel_model_receipt.json)

## Which hip spacing matches your dog?

Two public descriptions give different distances between the leg pivots. Both are useful starting points.

| Center to center | Optical baseline | ROS 2 reference |
|---|---:|---:|
| Front to rear | 117 mm | 120 mm |
| Left to right | 98 mm | 81 mm |

A measurement of the **left and right front hip axes** on an assembled V2 would help most. Include the kit revision, where you measured and how precise the reading is. [Read the measurement guide](docs/MEASURE.md) or [open a measurement report](https://github.com/Vitra-Lumenhart/PONY/issues/new?template=measurement.md).

## People and sources

Thank you to [Joel Baptista](https://github.com/Joel-Baptista/pidog_ros2) for the mechanical description and meshes, [x-io Technologies](https://github.com/xioTechnologies/Fusion) for Fusion, [EvanJayChou](https://github.com/EvanJayChou/pidog_rl_policy) for documenting the geometry questions that informed our baseline, and [SunFounder](https://github.com/sunfounder/pidog) for the hardware and SDK documentation.

PONY is an independent project by Vitra Lumenhart. [MIT license](LICENSE) · [Upstream notices and exact revisions](third_party/README.md) · [Community projects](docs/COMMUNITY.md) · [How to contribute](CONTRIBUTING.md)
