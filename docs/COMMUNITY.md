# Community and sources

PONY builds on two MIT-licensed projects. The other links are related experiments and hardware references. A listing here does not imply affiliation, endorsement or use of another author’s code. License observations refer to the revisions reviewed.

| Project / revision | License status | Use in PONY | Contribution candidate |
|---|---|---|---|
| [EvanJayChou/pidog_rl_policy](https://github.com/EvanJayChou/pidog_rl_policy/tree/4ed43f09c380c28116cfc676a98526319c332a2c) | No explicit license located | Reference only; no code or policy copied | Physical V2 measurements, frame and joint comparison, ask about intended reuse terms |
| [Joel-Baptista/pidog_ros2](https://github.com/Joel-Baptista/pidog_ros2/tree/1e207df947c814a96358539da2b98d189b2f0d2e) | MIT | Exact 16-file snapshot; separate Blender adaptation | Reproducible mesh importer, rig check and hip-spacing measurement question |
| [Joel-Baptista/pidog_rl](https://github.com/Joel-Baptista/pidog_rl) | Terms unclear across files | Reference only | Ask for clarification; no MJCF/assets copied |
| [sunfounder/pidog](https://github.com/sunfounder/pidog/tree/cee4bff0874641143c1dad101a40ba88897a4c20) | GPL-2.0 indicated by repository | Runtime reference, not vendored | SH3001 calibration, sample-unit/time contracts and rig measurement fixture |
| [sunfounder/python-sh3001](https://github.com/sunfounder/python-sh3001/tree/97bc4632548d44baf784e499375b1aec7738c8a9) | GPL-2.0 indicated | Reference, distinct scale defaults | Compare calibrated units and ranges explicitly |
| [xioTechnologies/Fusion](https://github.com/xioTechnologies/Fusion/tree/1c688c3e924e22b3173c4475b334a9f2cf48f551) | MIT | Selected 18 exact files + our separate portable replay harness | No-magnetometer SH3001 fixture with synthetic timing |
| [seven-lynx/HoundMind](https://github.com/seven-lynx/HoundMind/tree/bc230070dfddf1dacc74946578f915409d12ba0f) | GPL-3.0 | Reference only | Exchange safety/calibration test ideas, simulated observations |
| [rockywuest/pidog-embodiment](https://github.com/rockywuest/pidog-embodiment/tree/eefb61659e0a38c5a77f2d184a3333095d02dd2a) | MIT | Reference (mock body/network architecture) | Mock observation schema; no network service import |
| [luxlike/pidog-ros2-guide](https://github.com/luxlike/pidog-ros2-guide/tree/29ca2cdbce8dc18f216b75e0ed0bf0707f8e36c8) | MIT | Reference (Pi 5 ROS2; porting not demonstrated) | Joint/frame mapping and Pi 4 test receipt |
| [dmd0822/ml-pidog-gate_tuning](https://github.com/dmd0822/ml-pidog-gate_tuning/tree/0f10f2c686083392de2c853bc058a7fda4d60457) | MIT | Reference (ML gait experimentation) | Shared synthetic gait fixtures, not real actuation |
| [raspberrypi/picamera2](https://github.com/raspberrypi/picamera2/tree/ae3f32ff8c80417f51d7e041dfbc1a71f9ee43d6) | BSD-2-Clause | Reference for eventual onboard camera pipeline | Small capture-to-centroid timing fixture |
| [AprilRobotics/apriltag](https://github.com/AprilRobotics/apriltag/tree/8948f956fe271014948eeb87f7f9bbc25646fd0a) | BSD-style license and notices; inspect license when vendoring | Reference | Calibrated pose/fiducial comparison |
| [seemoo-lab/nexmon_csi](https://github.com/seemoo-lab/nexmon_csi/tree/1232edf2cf1e7ae0561676c49e4dd4eb22c8a27e) | Inspect component notices before reuse | Reference only; specific Broadcom firmware, no patches or capture | Offline, consented bench experiment, only after isolated hardware review |
