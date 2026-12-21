# Pi 4, IMU and known fields

## Edge plan

The [Raspberry Pi 4](https://www.raspberrypi.com/products/raspberry-pi-4-model-b/) has four Cortex-A72 cores, CSI camera input, Wi-Fi and hardware H.264 support. Exact clock, memory and operating temperature vary. The role of the Pi is **local sensing and safety supervision**, not simply forwarding bytes to a large model.

1. Keep one existing hardware-owner process. Sample the IMU there, attach a monotonic timestamp, convey calibrated units and actual rate. Log into a bounded local ring buffer.
2. Use Fusion or another measured estimator on the Pi. Attach attitude, gravity/acceleration rejection, bias and quality; no absolute yaw from the 6-axis IMU alone.
3. Camera work locally: Picamera2/libcamera, calibrated fixed intrinsics, small low-resolution images, RGB segmentation and centroid extraction. Identify emitters by known patterns only after calibration; fiducials and calibrated pose solve are a parallel validation path. `src/pony/vision.py` is an offline correctness reference, not a performance-tuned camera driver.
4. Maintain a wall-clock mapping separately from monotonic sensor time. Keep command servo angles distinct from measured angles. Frame authority: robot +X forward, +Y left, +Z up; camera optical frame separately fixed by a measured transform.
5. Publish bounded observations through the existing PONY authority only after review. Desired observation packet: schema version, clock domain, timestamp, source (simulated/replayed/measured), frame revision, calibrated IMU, relative attitude/quality, unidentified optical blobs and optional consented RF anchor aliases. No camera frames, private SSIDs/MACs, or motor commands in this benchmark layer by default.
6. A separate workstation performs large trials, Blender rendering, physical model fitting and heavier inference. The Pi keeps watchdog and safety authority even if the workstation fails.

`tools/pi4_probe.py` reads local board/CPU/memory/thermal capacity only. `tools/bench_replay.py` reports compiled replay throughput; no claim about Pi 4 is made from a desktop run. Test sensor-to-observation latency and CPU/thermal behavior on the actual device before setting rates. No kernel changes, dependency install, hardware initialization, or motor actuation included.

## SH3001

See [SunFounder IMU documentation](https://docs.sunfounder.com/projects/pidog/en/latest/) and [SDK SH3001 implementation](https://github.com/sunfounder/pidog/blob/cee4bff0874641143c1dad101a40ba88897a4c20/pidog/sh3001.py). The inspected SDK exposes calibrated data in g and degrees/s and nominal 16384 LSB/g and 16.4 LSB/(degree/s) for ±2g/±2000 dps. The older standalone driver configures different ranges; never infer conversion from chip name alone. The stock Pidog background loop sleeps 50 ms (nominal roughly 20 Hz before overhead). Do not start another I²C reader or instantiate an extra Pidog driver. Verify actual SDK revision, range register configuration, units, axis orientation and sample timing first. Do not reapply raw biases to already-calibrated values.

Fusion's MIT library supports gyro bias and accelerometer-based inclination correction with acceleration rejection. The experimental replay uses confirmed initial rest, explicit timestamps, limited gaps, nonfinite/overrange rejection and relative yaw. Run `make test`. It is not a replacement driver. Six-axis sensing cannot determine magnetic heading, observe absolute position, or provide drift-free displacement by integration. Rotating at known angles and temperature testing are better first experiments than higher sampling rates by assumption.

## RF known fields

A Wi-Fi antenna is not an IMU. An intentionally installed known anchor may provide a repeatable *conditional signature* of orientation/position in a fixed space; polarization, antenna pattern, multipath, distance, body shadow and people alter readings. Treat RF as a separate uncertain likelihood, not a direct correction to yaw. An external visual reference can reset heading after correct identification and calibration.

R002 `known_fields.py` compares only supplied fingerprints using local alphanumeric anchor aliases; insufficient common anchors, ambiguous likelihood or out-of-distribution values abstain. Its conditional scores are not calibrated probabilities. Collect only owned/consented anchors, no third-party device tracking, no MAC collection, no scanning/capture in this code. Start with a surveyed fixed tripod, controlled yaw/tilt and repeated measurements at identical and varied locations. Hold out whole sessions to estimate repeatability; test the reject option under changed furniture/people. Do not infer a location or absolute heading from RSSI alone.

[Nexmon CSI](https://github.com/seemoo-lab/nexmon_csi) supports selected Raspberry Pi 4 Broadcom firmware versions; that is not a generic Wi-Fi API. It modifies firmware and can disrupt connectivity. Consider only a spare isolated test device with permission and verified version/license later. The existing PONY networking and Wi-Fi are untouched.

## Optical bridge

The R001 atlas sampled 4,096 configurations and 18 candidate emitters. Its chest response has 11 emitters × RGB = 33 independent drive coefficients per sampled configuration. Linear superposition avoids enumerating every RGB combination before sensor clipping; measured PWM transfer, channel cross-talk, exposure, blur, ambient light, lens response, occlusion and saturation remain separate terms. The optical R002 experiment covers 20 sites in a separate proxy scene. Both optical atlases are independent of the ROS 2 mechanical rig. Physically measure emitters and camera; only then compute a replacement atlas with geometry revision, camera revision and hold-out measured residuals.
