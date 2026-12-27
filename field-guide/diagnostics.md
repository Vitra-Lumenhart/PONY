# Diagnostic index

[Field guide](README.md) · [Part register](catalog/parts.csv) · [Drawing index](atlas/README.md)

Select a symptom. Checks are editorial summaries. The source links open SunFounder’s current instructions. Remove power before changing connectors. Do not start another hardware owner during a test.

- [Q1 · Edition identification](#q1)
- [Q2 · Python dependencies](#q2)
- [Q3 · Speech package installation](#q3)
- [Q4 · First demonstration](#q4)
- [Q5 · Action and sound selection](#q5)
- [Q6 · Sensor inventory](#q6)
- [Q7 · AI prerequisites](#q7)
- [Q8 · Reference position](#q8)
- [Q9 · Unstable walking](#q9)
- [Q10 · Local zero works, software motion fails](#q10)
- [Q11 · Camera absent](#q11)
- [Q12 · Playback failure](#q12)
- [Q13 · Recording failure](#q13)
- [Q14 · Missing sound bearing](#q14)
- [Q15 · No touch event](#q15)
- [Q16 · Missing ultrasonic range](#q16)
- [Q17 · Chest lighting fault](#q17)
- [Q18 · Shared sensor outage](#q18)
- [Q19 · Power and charging](#q19)
- [Q20 · Speech on Zero](#q20)
- [Q21 · Online voice setup](#q21)

## Q1

**Edition identification**

Read the controller marking and the host model before choosing a procedure.

**Evidence to retain**  Record the two revisions independently. A Pi 4 can carry a V5 HAT.

[SYS](parts.md#sys) · [HAT](parts.md#hat) · [PI4](parts.md#pi4) · [PI3](parts.md#pi3) · [PI5](parts.md#pi5) · [ZERO2](parts.md#zero2)

[Drawing pi4](atlas/README.md#r-pi4) · [Drawing stack](atlas/README.md#r-stack)

[SunFounder Q1](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q1-what-versions-of-pidog-are-available) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html)

## Q2

**Python dependencies**

Compare the active interpreter and installed packages with the supported installation sequence.

**Evidence to retain**  Confirm imports under the account that runs the service.

[SYS](parts.md#sys) · [PI4](parts.md#pi4) · [HAT](parts.md#hat)

[Drawing pi4](atlas/README.md#r-pi4)

[SunFounder Q2](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q2-how-do-i-install-the-required-modules) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_hardware.html)

## Q3

**Speech package installation**

Identify the failing package and processor architecture before changing the image.

**Evidence to retain**  Retain the failure log and verify synthesis independently of playback.

[PI4](parts.md#pi4) · [ZERO2](parts.md#zero2) · [PI3](parts.md#pi3) · [PI5](parts.md#pi5) · [SPK](parts.md#spk)

[Drawing stack](atlas/README.md#r-stack)

[SunFounder Q3](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q3-why-do-i-get-a-piper-tts-error-during-installation) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_hardware.html)

## Q4

**First demonstration**

Confirm the V2 assembly and support clearance before selecting a moving demo.

**Evidence to retain**  Record the demo and observed movement separately from software startup.

[SYS](parts.md#sys) · [STAND](parts.md#stand) · [SER](parts.md#ser)

[Drawing 41](atlas/README.md#r-41) · [Drawing 42](atlas/README.md#r-42)

[SunFounder Q4](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q4-how-do-i-run-the-first-demo) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html)

## Q5

**Action and sound selection**

Separate a movement request from an audio request and check the relevant capability.

**Evidence to retain**  Record which channel actually responded.

[SER](parts.md#ser) · [SPK](parts.md#spk) · [TAIL](parts.md#tail) · [HEAD](parts.md#head)

[Drawing 32](atlas/README.md#r-32) · [Drawing 63](atlas/README.md#r-63)

[SunFounder Q5](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q5-what-built-in-actions-and-sounds-are-available) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html)

## Q6

**Sensor inventory**

Identify which board produces the observation. Confirm its bus and acquisition time.

**Evidence to retain**  Distinguish unavailable, idle and responding.

[US](parts.md#us) · [TOUCH](parts.md#touch) · [SND](parts.md#snd) · [CAM](parts.md#cam) · [IMU](parts.md#imu)

[Drawing face](atlas/README.md#r-face) · [Drawing 37](atlas/README.md#r-37)

[SunFounder Q6](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q6-how-does-pidog-use-sensors) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_hardware.html)

## Q7

**AI prerequisites**

Verify local inputs and outputs before introducing inference or network dependencies.

**Evidence to retain**  Keep a reproducible local baseline.

[PI4](parts.md#pi4) · [CAM](parts.md#cam) · [SND](parts.md#snd) · [SPK](parts.md#spk)

[Drawing pi4](atlas/README.md#r-pi4) · [Drawing 66](atlas/README.md#r-66)

[SunFounder Q7](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q7-what-ai-features-does-pidog-support) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_camera_module.html)

## Q8

**Reference position**

Distinguish the V2 HAT zero operation from trim and mechanical indexing. Support the chassis first.

**Evidence to retain**  Check the neutral linkage against the drawing before any trajectory.

[SER](parts.md#ser) · [ZERO](parts.md#zero) · [ARM](parts.md#arm) · [STAND](parts.md#stand)

[Drawing 11](atlas/README.md#r-11) · [Drawing 44](atlas/README.md#r-44) · [Drawing 63](atlas/README.md#r-63)

[SunFounder Q8](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q8-do-i-need-to-calibrate-the-servos) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html)

## Q9

**Unstable walking**

Compare charge state, fasteners, mirrored geometry and trim before modifying gait parameters.

**Evidence to retain**  Recheck support and stance under the same conditions.

[SER](parts.md#ser) · [BAT](parts.md#bat) · [ARM](parts.md#arm) · [BODY](parts.md#body) · [STAND](parts.md#stand)

[Drawing 14](atlas/README.md#r-14) · [Drawing 19](atlas/README.md#r-19) · [Drawing legs](atlas/README.md#r-legs)

[SunFounder Q9](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q9-why-is-my-pidog-walking-unstably) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html)

## Q10

**Local zero works, software motion fails**

The local zero button can work independently of the host. Disconnect power and inspect header seating and alignment.

**Evidence to retain**  Test the host path separately. A successful zero does not verify software control.

[HAT](parts.md#hat) · [PI4](parts.md#pi4) · [GPIO](parts.md#gpio) · [ZERO](parts.md#zero) · [PWM](parts.md#pwm) · [SER](parts.md#ser)

[Drawing 02](atlas/README.md#r-02) · [Drawing 05](atlas/README.md#r-05) · [Drawing 06](atlas/README.md#r-06) · [Drawing 44](atlas/README.md#r-44)

[SunFounder Q10](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q10-servo-zeroing-works-but-calibration-example-doesn-t-move-any-servo) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html)

## Q11

**Camera absent**

Check camera enumeration. With power disconnected inspect both latches and confirm the Pi-specific ribbon.

**Evidence to retain**  Require a fresh frame from the intended device. Codec nodes alone do not prove detection.

[CAM](parts.md#cam) · [CSI](parts.md#csi) · [FFC](parts.md#ffc) · [FPC](parts.md#fpc) · [PI4](parts.md#pi4) · [PI5](parts.md#pi5)

[Drawing 04](atlas/README.md#r-04) · [Drawing 66](atlas/README.md#r-66) · [Drawing 67](atlas/README.md#r-67)

[SunFounder Q11](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q11-why-is-my-camera-not-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_camera_module.html)

## Q12

**Playback failure**

Identify the playback device and inspect output routing and volume.

**Evidence to retain**  Verify a known local sound before testing speech.

[SPK](parts.md#spk) · [HAT](parts.md#hat) · [PI4](parts.md#pi4)

[Drawing 05](atlas/README.md#r-05) · [Drawing skin-hat](atlas/README.md#r-skin-hat)

[SunFounder Q12](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q12-why-isnt-the-speaker-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html)

## Q13

**Recording failure**

Check capture-device selection, input level and conflicting audio owners. Use a consented local test.

**Evidence to retain**  An audio sample verifies recording only. Use Q14 for bearings.

[AUDIO](parts.md#audio) · [HAT](parts.md#hat) · [PI4](parts.md#pi4)

[Drawing 05](atlas/README.md#r-05) · [Drawing skin-hat](atlas/README.md#r-skin-hat)

[SunFounder Q13](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q13-why-isnt-the-microphone-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html)

## Q14

**Missing sound bearing**

Check SPI availability before opening the direction driver. With power off inspect the seven-pin route.

**Evidence to retain**  Test with a known sound direction. Silence alone cannot establish failure.

[SND](parts.md#snd) · [MIC](parts.md#mic) · [TR](parts.md#tr) · [SPI](parts.md#spi) · [SEVEN](parts.md#seven)

[Drawing 01](atlas/README.md#r-01) · [Drawing 06](atlas/README.md#r-06) · [Drawing skin-sound](atlas/README.md#r-skin-sound)

[SunFounder Q14](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q14-why-isnt-the-sound-direction-sensor-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_sound_direction.html)

## Q15

[Illustrated repair • four loose head wires](visuals/README.md#four-loose-head-wires)

**No touch event**

Observe each input separately. The contact indication is active low. Trace each lead with power disconnected.

**Evidence to retain**  Look for a repeatable high–low–high transition on each channel.

[TOUCH](parts.md#touch) · [D2](parts.md#d2) · [D3](parts.md#d3) · [FOUR](parts.md#four) · [3V3](parts.md#3v3) · [GND](parts.md#gnd)

[Drawing 71](atlas/README.md#r-71) · [Drawing 72](atlas/README.md#r-72) · [Drawing digital](atlas/README.md#r-digital)

[SunFounder Q15](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q15-why-doesn-t-the-touch-sensor-respond) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_dual_touch.html)

## Q16

[Illustrated repair • four loose head wires](visuals/README.md#four-loose-head-wires)

**Missing ultrasonic range**

Keep −1 as an invalid return. With power off trace white echo to D0 (GPIO17) and the ultrasonic yellow trigger to D1 (GPIO4). The other yellow lead belongs to touch.

**Evidence to retain**  Repeat the linked manufacturer test with one reader and a stationary target. If −1 persists after wiring checks, consult SunFounder.

[US](parts.md#us) · [D0](parts.md#d0) · [D1](parts.md#d1) · [FOUR](parts.md#four) · [3V3](parts.md#3v3) · [GND](parts.md#gnd)

[Drawing 72](atlas/README.md#r-72) · [Drawing digital](atlas/README.md#r-digital) · [Drawing 69](atlas/README.md#r-69) · [Drawing 70](atlas/README.md#r-70)

[SunFounder Q16](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q16-why-is-the-ultrasonic-sensor-not-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_ultrasonic_module.html)

## Q17

**Chest lighting fault**

Check the 3.3 V supply and I²C path. Distinguish the chest bar from status indicators.

**Evidence to retain**  Record bus presence separately from observed illumination. Use Q18 for simultaneous IMU loss.

[RGB](parts.md#rgb) · [PIX](parts.md#pix) · [I2C](parts.md#i2c) · [FOUR](parts.md#four) · [PWR](parts.md#pwr)

[Drawing 35](atlas/README.md#r-35) · [Drawing 36](atlas/README.md#r-36) · [Drawing skin-rgb](atlas/README.md#r-skin-rgb)

[SunFounder Q17](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q17-why-is-the-led-board-not-lighting-up-or-blinking-incorrectly) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_rgb_board.html)

## Q18

**Shared sensor outage**

Compare the two expected I²C addresses, IMU 0x36 and light bar 0x74. Inspect the common route before blaming two boards.

**Evidence to retain**  With power off isolate the IMU connection as described in Q18. Record which device recovers.

[IMU](parts.md#imu) · [RGB](parts.md#rgb) · [PIX](parts.md#pix) · [I2C](parts.md#i2c) · [FOUR](parts.md#four) · [JST](parts.md#jst)

[Drawing 36](atlas/README.md#r-36) · [Drawing 37](atlas/README.md#r-37) · [Drawing 39](atlas/README.md#r-39)

[SunFounder Q18](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q18-why-are-the-6-dof-imu-and-11-channel-rgb-board-not-working) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_6dof_imu.html)

## Q19

**Power and charging**

Check the charging supply and indicator against the controller revision. Keep USB input distinct from sensor supply pins.

**Evidence to retain**  A charging indicator cannot establish servo voltage under load.

[BAT](parts.md#bat) · [USB](parts.md#usb) · [SW](parts.md#sw) · [PWR](parts.md#pwr) · [HAT](parts.md#hat)

[Drawing 08](atlas/README.md#r-08) · [Drawing 09](atlas/README.md#r-09) · [Drawing 10](atlas/README.md#r-10) · [Drawing 11](atlas/README.md#r-11)

[SunFounder Q19](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q19-how-does-pidog-get-power) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_robot_hat.html)

## Q20

**Speech on Zero**

Separate synthesis latency from speaker failure. Compare local resource use before selecting another engine.

**Evidence to retain**  Measure time to first sound and document any network dependency.

[ZERO2](parts.md#zero2) · [SPK](parts.md#spk)

[Drawing 01-zero](atlas/README.md#r-01-zero) · [Drawing 03-zero](atlas/README.md#r-03-zero)

[SunFounder Q20](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q20-why-does-piper-tts-run-slowly-or-fail-on-raspberry-pi-zero) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_hardware.html)

## Q21

**Online voice setup**

Confirm connectivity and review what text would leave the device before selecting an online voice.

**Evidence to retain**  Use a non-sensitive phrase and verify playback separately.

[PI4](parts.md#pi4) · [ZERO2](parts.md#zero2) · [SPK](parts.md#spk)

[Drawing stack](atlas/README.md#r-stack)

[SunFounder Q21](https://docs.sunfounder.com/projects/pidog/en/latest/faq.html#q21-how-do-i-install-and-use-edgetts) · [Technical reference](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_hardware.html)
