# Little Wonder · Echo and acoustic direction

Open acoustic.html locally for the three-microphone workbench. The initial signal is generated noise. Drag its bearing and compare estimated direction with the two arrival delays. Test signal starts a synthesized audio graph. Use headphones at low level for monitoring. Stop closes any active input.

## One range, several looks

[SunFounder ultrasonic module](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_ultrasonic_module.html) uses D1 / BCM4 to trigger and D0 / BCM17 for the single echo. The two cans are transmitter and receiver. The head publisher retains three recent pings per update. At least two valid returns must agree within the greater of 4 cm and 8% of the shortest valid reading. A rejected group leaves the current beam blank. Prior directional samples carry individual timestamps and expire in 45 seconds. No measurements are copied into another sector.

Positive yaw means left in the reference renderer. Verify that convention on your chassis. Write an adjacent yaw.log with one JSON receipt per completed movement (event look or center, commanded_yaw in degrees, monotonic in seconds from the same Pi). Attribution requires the same receipt before and after a group, 0.4–1.9 seconds after completion, assuming a two-second minimum dwell. Physical angle is unmeasured. Without a receipt the live beam still works.

Touch is sampled as two active-low flags in forward / aft order, BCM27 / BCM22. A flag means contact during at least one poll of that group. Short touches may be missed. No movement is attached to touch.

## Read-only feed

On a Pi 4 with robot_hat and lgpio in the active Python environment, use one owner for the head sensors. Check 3V3 supplies, ground and signal assignments with power disconnected before attaching equipment. Stop any other sonar reader first. Run from this directory on the robot.

    flock -n senses.lock python3 -Bu head.py

Forward the loopback port from a workstation, substituting your own SSH alias.

    ssh -N -L 8798:127.0.0.1:8798 my-robot

Visit http://127.0.0.1:8798/ or /acoustic. GET /v1/head and /v1/range return the same latest JSON sample. Time is Unix seconds. Fields include raw_cm, cm, sectors, yaw, adc, touch, sound and bearing. No cameras or microphone recordings are transmitted. Unavailable or stale samples return HTTP 503 at the source. A service may run head.py under a local supervisor. Keep hardware ownership exclusive.

## What reaches the mixer

The [collar interface](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_b11_sound_direction.html) reports a bearing clockwise from the front using SPI. Install the vendor pidog distribution or point SOUND_DRIVER to its trusted sound_direction.py. Check /dev/spidev0.0. This program never edits boot settings. A missing SPI device leaves sonar available. Bearings expire after five seconds.

The stock interface does not supply three raw PCM streams. For live sound connect a synchronized three-channel capture interface to the browser computer and select it as the input. The browser must expose exactly three channels with microphone permission in a secure context. Stereo and mono are rejected. Live mic audio stays in the browser. Never interpret test audio as collar data.

For an equilateral array with side d, compute normalized pair correlations over 1,024 samples, limiting lag to d / 343 seconds. For delays b and c of B and C relative to A, the horizontal direction components are 343(c−b)/d right and 343(b+c)/(√3 d) forward. The third pair checks closure. Low correlation, incompatible magnitude and inconsistent delays suppress the estimate. This is a planar far-field demonstration. Reflections, periodic tones, channel processing and wrong spacing can bias the result. One bearing alone cannot triangulate range.

## Existing White Fang installation

install.py extends a White Fang gateway with an existing perspective route, sensor receiver and navigation helper. It preserves the animated skin and existing Blender hook. The gateway exposes /v1/head, with live false when stale, and /acoustic. strip.html sits above the existing scene. The publisher's forward subcommand emits newline JSON over SSH for the existing receiver. verify.py checks the forwarded feed and Blender receipt locally on the gateway. Use synchronized clocks. The workstation-specific deployment package is separate.

Run python3 test.py with Node installed for synthetic checks. The demos and tests require no raw recordings.

For two existing SSH hosts, relay-example.sh illustrates the relay configuration. Set ROBOT_HOST, OBSERVATORY_HOST, HEAD_DIR and RECEIVER_DIR for your installation. The receiving host must already run the White Fang Senses receiver. The direct loopback version works independently.

## Display refresh

The [range poster](strip.html) and [acoustic bench](acoustic.html) share the read-only head feed. The distance alongside the collar bearing describes the current ultrasonic beam. A sound source can be elsewhere. Browser capture and generated signals use the mixer independently of the robot.

For a gateway already running Echo and Senses, run `python3 refresh.py` in this directory on the gateway host. This backs up and updates three display files, verifies the served pages and restores the originals on verification failure. Reload the browser. No motion, sensor or relay restart is needed. Run it again after reinstalling an older POV renderer.

Each Field Notes tile keeps its last complete image in browser memory until replaced or reloaded. **Held** gives the time since the browser accepted that image. The brightness caption returns with a fresh frame. An empty tile means the session has yet to receive a usable image. Run `node test-camera.js` for synthetic failure and recovery checks.
