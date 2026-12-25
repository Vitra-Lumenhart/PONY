# Habitat · one observation, one optical center

A measurement belongs to the centimetre cube containing the camera at exposure.
A single view gives many directions from that point. A wall visible across
the room gets no fictitious measurements along the way.

## Try it on a laptop

Use Python 3.10+ from a PONY checkout. The test suite uses synthetic arrays,
a stationary chassis, simulated sensor samples and temporary files. It opens
no device and issues no actuator commands.

~~~sh
cd habitat
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python test_habitat.py
~~~

The rig test compares yaw with the reference Blender pivot and exercises pitch
and roll. The attitude test integrates 30 degrees over one second after four
seconds at rest. The camera test emits 144 rays per frame, skips a duplicate
slot, rejects a stale capture and replays two distinct origins.

## Where the code runs

[targets.json](targets.json) describes desired copies. Each role includes its
own files plus any referenced shared group. Use the repo-relative layout for
staging. Keep deployment receipts outside the public repository.

| Role | Owns | Runtime |
|---|---|---|
| PiDog | Spawn, time history, neck kinematics, private field | Python, NumPy, imufusion, existing SunFounder sensor owner |
| Topgro client and POV server | Room-frame archive, camera schedule, analysis, optional TF | Python, NumPy, Pillow, optional ROS 2 |
| Cloarks A and B | Existing image feed, compact local ring per SD | BusyBox sh and existing SSH access |
| Android | Optional independent orientation reference | Android SDK 18+, Kotlin |

From the repository root, record the release commit alongside the desired
inventory. On the destination run the same inventory tool against the copied
tree, or run it on a trusted readback of that tree for a small camera.

~~~sh
git rev-parse HEAD > revision.txt
python3 habitat/inventory.py PiDog . > expected.json
python3 habitat/inventory.py PiDog /path/to/copied/tree --compare expected.json > observed.json
~~~

Repeat with the other role names. Record device alias, UTC time, release,
expected and observed hashes, service status and a fresh sample separately.
Matching bytes only establish file identity. There are no claimed physical
deployments in this release. The camera runtime helper is staged at
/tmp/pony-light-store.sh on each camera. Compare its readback to the listed
file and refresh after reboot. Do not commit hostnames, credentials, room
geometry, snapshots or device logs.

## Four interfaces

1. [SunFounder SH3001](https://github.com/sunfounder/python-sh3001) through the
   [PiDog SDK sensor cache](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_b10_imu.html).
   Call PiDog.sample inside the existing owner with a fresh, coherent accData
   and gyroData sample. The caller supplies its acquisition time, sensor-to-base
   rotation, g per count, degrees/s per count and raw stationary gyro bias.
   Verify units on the installed revision. The SDK and Robot HAT stay on the Pi.
2. [x-io Fusion](https://github.com/xioTechnologies/Fusion) via the pinned
   imufusion binding. This avoids editing the repository's existing
   [C replay snapshot](../third_party/README.md). Keep that verification separate.
   Initialize at rest. Withhold settled status during warm-up. Reject gaps
   above 100 ms and re-register before continuing. A six-axis IMU cannot
   establish absolute yaw or bound translation drift.
3. [ROS 2 robot_state_publisher](https://docs.ros.org/en/rolling/p/robot_state_publisher/)
   consumes the same Joel Baptista URDF. With ROS 2, launch_ros, sensor_msgs,
   rclpy and robot_state_publisher installed, run
   `ros2 launch ./habitat.launch.py` from here. In an existing rclpy node
   under /habitat use `send = ros_bridge.publisher(node)` then
   `send(ros_stamp, joint_radians)`. The three neck estimates go to
   /habitat/joint_states. The URDF root is body. TF link names use habitat/.
   Supply the separate spawn-to-body registration for a world overlay.
4. [Android game rotation vector](https://developer.android.com/develop/sensors-and-location/sensors/sensors_position).
   Include Rotation.kt in an Android app. Register a listener if the device
   offers TYPE_GAME_ROTATION_VECTOR. Log rotation(event) as JSON lines.
   Feed decoded records to pose.android with a separate Timeline and measured
   mount. Synchronize clocks externally before comparison. A phone is optional.

These are integration interfaces and upstream dependencies. Only the existing
vendor snapshots in third_party ship with PONY. ROS and Android need their
own runtimes. No phone data, SDK, camera firmware or motor service is installed
by running the tests.

## PiDog and the light square

Create one PiDog instance per boot inside a long-running owner. Keep the same
instance if the browser disconnects. A process restart loses this in-memory
session. The first body pose anchors position and orientation. The routine
uses the [mechanical reference](../model/README.md), the reference body offset
and a provisional eye at (0.099992, 0.000876, 0.201813) m. Supply a measured
zero_eye transform to Neck when available. Use forward X, left Y, up Z.
Convert servo signs, trims and biases to **URDF radians** in motor 9, 10, 11
order before ingestion. Commands estimate pose. They are not joint readback.

~~~python
from pony_sensor import PiDog
dog_model = PiDog(boot_id, sensor_to_base, gyro_scale, accel_scale, gyro_bias)
# Run for each fresh IMU sample from the hardware owner.
dog_model.sample(dog, t, joint_radians, settled, position=spawn_xyz)
# Queue an exposure until a later pose brackets its timestamp.
record = dog_model.sniff(exposure_t, rgb, [fx, fy, cx, cy], utc_seconds,
                         {"exposure_us": exposure_us, "gain": gain})
~~~

Use monotonic seconds on one clock. Reject moving brackets and unstable
images in the acquisition owner. Supply independent odometry for a walking
chassis. The default position is for a stationary stand. The URDF supplies
three moving neck pivots. The IMU tracks chassis attitude. The eye position
is model-derived and may be less accurate than its 1 cm address.

light.Field (module light.py) accumulates a symmetric second moment at 1 cm,
10 cm and 1 m. The initial square spans [-5,5) m on X and Y at 0 ≤ Z < 1 m.
Signed keys expand on observation. Each arrow stores [dx,dy,dz,R,G,B,sr].
Directions point toward apparent sources. RGB is relative linearized sRGB,
sr is midpoint solid angle. Frames must be rectified and evenly divisible
by the 16 × 9 tiling. Keep exposure, gain and white balance for comparisons.

The tensor sums luminance × solid angle × direction outer product. Its mean
over visits yields eigenvalues and an unsigned leading axis. Dark and nearly
degenerate observations have no resolved axis. This samples a subset of 4π.
Repeated views bias the estimate toward visited angles. The last 512 complete
records remain in RAM while cumulative moments persist for the session.
Field.predict estimates a chunk from inverse-distance-squared-like weights
without inserting observations. Walls and occlusion are unknown.

## Cloarks calibration loop

Topgro consumes two independently updated, rectified JPEG snapshots. The
existing feed must replace each file atomically and set its mtime to capture
time on the client clock. Use a fixed calibrated PTZ pose per feed. Pause the
loop and recalibrate after any move. Example configuration below uses
illustrative numbers only. Replace both poses and intrinsics before use.

~~~json
{
  "frame":"room-revision-1",
  "A":{"snapshot":"A.jpg","size":[2304,1296],"revision":"a1",
       "K":[1600,1600,1152,648],"pose":[[1,0,0,0],[0,1,0,0],[0,0,1,1],[0,0,0,1]]},
  "B":{"snapshot":"B.jpg","size":[2304,1296],"revision":"b1",
       "K":[1600,1600,1152,648],"pose":[[1,0,0,1],[0,1,0,0],[0,0,1,1],[0,0,0,1]]}
}
~~~

Run one coordinator with `python3 client.py settings.json archive --loop`.
Slots alternate every 180 seconds by Unix time. Each camera contributes once
per six minutes. Stale snapshots are rejected. Missed slots remain gaps.
Topgro stores compact JSON and retries failed transfers during the same slot.
Keep a dedicated archive per room revision. Plan retention for this archive.
Use `client.replay(Path("archive"), "room-revision-1")` to reconstruct the
shared room field. PiDog keeps an independent frame. Transform both eye and
ray directions and recompute moment and voxel before merging frames.

To opt into SD mirroring install pony-light-store.sh at the runtime path above,
create the dedicated pony-light directory and empty ENABLED marker under the
mounted /tmp/sdcard, and add sd_alias to each camera object with its verified
SSH alias. The helper checks the mount and marker and rotates 1,024 records
per camera (about 4.27 days at six-minute intervals, maximum 64 MiB of payload).
It never touches DCIM or changes mount flags. A read-only card or missing
helper leaves the client archive intact. Removing sd_alias disables transfers.
No raw images are sent back. Test on an expendable directory before use.

The API is suitable for a POV consumer. This release does not replace an
existing web page, acquire exclusive camera ownership or infer source identity.
