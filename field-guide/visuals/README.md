# Manufacturer image register

## Four loose head wires

[Repair page](../repair/head-wires.html) · [Step 72](../atlas/README.md#r-72) · [Q15](../diagnostics.md#q15) · [Q16](../diagnostics.md#q16)

With all power disconnected, trace the two yellow wires to their modules. On the V5 DIGITAL signal row with the switch on the left, connect touch yellow to 22 (D3), touch green to 27 (D2), sonar yellow to 4 (D1) and sonar white to 17 (D0). Check both 3V3 and ground pairs against step 72. Confirm the board markings before using this order.

[![SunFounder robohat_pinout_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/robohat_pinout_v5.png)](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#pinout)

[![SunFounder digitalio_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png)](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io)

## Retrieval contract

Resolve the name or alias in [catalog](../catalog/catalog.json), then use its exact part or FAQ ID in [map.json](map.json) → by_id → views. Open index.html#D0 locally for an example. A FAQ collects illustrations for its associated parts. An image can show the containing module. Empty lists fall back to the catalog assembly region. The scoped review covers the linked PiDog component and calibration pages plus two HAT layouts.

For a repair answer, first identify the revision and landmarks. Pair a whole-board view with a connector detail, trace the signal to its origin, give a power-isolated procedure and finish with a falsifiable test. Separate the user's measurements from expected behavior. Never infer wire identity from color alone.

Use image for the figure and source for its section. Multiply xywh by width, height, width, height respectively. Crops are approximate. Compare the SHA-256 of the original bytes before reusing coordinates in automated work. The viewer checks dimensions only. If the artwork changes, use the section until reviewed. Manufacturer artwork remains hosted by SunFounder.

## Source index

| View | Applicability | Part IDs | Source |
|---|---|---|---|
| [robohat_pinout_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/robohat_pinout_v5.png) | V5 | HAT GPIO DIG | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#pinout) |
| [digitalio_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | DIG D0 D1 D2 D3 3V3 GND US TOUCH | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [adcpin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/adcpin_v5.png) | V5 | ADC A0 A1 A2 A3 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#adc) |
| [btradc_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/btradc_v5.png) | V5 | A4 BAT | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#adc) |
| [pwmpin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/pwmpin_v5.png) | V5 | PWM SER P0 P1 P2 P3 P4 P5 P6 P7 P8 P9 P10 P11 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#pwm) |
| [i2cpin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/i2cpin_v5.png) | V5 | I2C | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#i2c) |
| [spipin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/spipin_v5.png) | V5 | SPI | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#spi) |
| [uartpin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/uartpin_v5.png) | V5 | UART | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#uart) |
| [ws2812pin_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/ws2812pin_v5.png) | V5 | HAT | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#ws2812-port) |
| [btn_led_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/btn_led_v5.png) | V5 | USR RST IND | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#buttons) |
| [speaker_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/speaker_v5.png) | V5 | SPK AUDIO | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#speaker-and-mic) |
| [btn_servo_zeroing_v5](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/btn_servo_zeroing_v5.png) | V5 | ZERO | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#servo-zeroing-button) |
| [robot_hat_pinout](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/robot_hat_pinout.png) | Older v2.0 • comparison only | HAT GPIO DIG | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#pinout) |
| [digitalio](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/digitalio.png) | Older v2.0 • comparison only | DIG D0 D1 D2 D3 3V3 GND US TOUCH | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#digital-io) |
| [adcpin](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/adcpin.png) | Older v2.0 • comparison only | ADC A0 A1 A2 A3 | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#adc) |
| [btradc](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/btradc.png) | Older v2.0 • comparison only | A4 BAT | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#adc) |
| [pwmpin](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/pwmpin.png) | Older v2.0 • comparison only | PWM SER P0 P1 P2 P3 P4 P5 P6 P7 P8 P9 P10 P11 | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#pwm) |
| [i2cpin](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/i2cpin.png) | Older v2.0 • comparison only | I2C | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#i2c) |
| [spipin](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/spipin.png) | Older v2.0 • comparison only | SPI | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#spi) |
| [uartpin](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/_images/uartpin.png) | Older v2.0 • comparison only | UART | [Section](https://docs.sunfounder.com/projects/robot-hat/en/v2.0/hardware_introduction.html#uart) |
| [cpn_imu](https://docs.sunfounder.com/projects/pidog/en/latest/_images/cpn_imu.png) | PiDog | IMU | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_6dof_imu.html#dof-imu) |
| [camera_module_pic](https://docs.sunfounder.com/projects/pidog/en/latest/_images/camera_module_pic.png) | PiDog | CAM | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_camera_module.html#camera-module) |
| [connect_ffc](https://docs.sunfounder.com/projects/pidog/en/latest/_images/connect_ffc.png) | PiDog | FFC CSI CAM | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_camera_module.html#assemble-the-camera-module) |
| [1.10_camera](https://docs.sunfounder.com/projects/pidog/en/latest/_images/1.10_camera.png) | PiDog | CAM | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_camera_module.html#assemble-the-camera-module) |
| [cpn_touchswitch](https://docs.sunfounder.com/projects/pidog/en/latest/_images/cpn_touchswitch.png) | PiDog | TOUCH | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_dual_touch.html#dual-touch-sensor) |
| [cpn_lightboard](https://docs.sunfounder.com/projects/pidog/en/latest/_images/cpn_lightboard.png) | PiDog | RGB PIX LED00 LED01 LED02 LED03 LED04 LED05 LED06 LED07 LED08 LED09 LED10 | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_rgb_board.html#channel-light-board) |
| [servo_metal](https://docs.sunfounder.com/projects/pidog/en/latest/_images/servo_metal.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html#sf006pro-servo) |
| [servo_internal](https://docs.sunfounder.com/projects/pidog/en/latest/_images/servo_internal.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html#sf006pro-servo) |
| [servo_duty](https://docs.sunfounder.com/projects/pidog/en/latest/_images/servo_duty.png) | PiDog | SER PWM | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html#sf006pro-servo) |
| [servo_metal_size](https://docs.sunfounder.com/projects/pidog/en/latest/_images/servo_metal_size.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_servo_sf006pro.html#sf006pro-servo) |
| [cpn_sound](https://docs.sunfounder.com/projects/pidog/en/latest/_images/cpn_sound.png) | PiDog | SND TR MIC | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/hardware/cpn_sound_direction.html#sound-direction-sensor) |
| [ultrasonic_pic](https://docs.sunfounder.com/projects/pidog/en/latest/_images/ultrasonic_pic.png) | PiDog | US | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_ultrasonic_module.html#ultrasonic-module) |
| [ultrasonic228](https://docs.sunfounder.com/projects/pidog/en/latest/_images/ultrasonic228.png) | PiDog | US | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/_shared/component/cpn_ultrasonic_module.html#ultrasonic-module) |
| [cali_ruler](https://docs.sunfounder.com/projects/pidog/en/latest/_images/cali_ruler.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [place-pidog](https://docs.sunfounder.com/projects/pidog/en/latest/_images/place-pidog.JPG) | PiDog | SYS STAND | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI.slt.1](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI.slt.1.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI.slt.2](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI.slt.2.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI.60.1](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI.60.1.JPG) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI.60.2](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI.60.2.JPG) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI-1.2](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI-1.2.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [CALI-2.2](https://docs.sunfounder.com/projects/pidog/en/latest/_images/CALI-2.2.png) | PiDog | SER | [Section](https://docs.sunfounder.com/projects/pidog/en/latest/python/py_0_calibrate.html#servo-calibration-motion-system-setup) |
| [D3](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | D3 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [D2](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | D2 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [D1](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | D1 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [D0](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | D0 | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [Digital-bank](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/digitalio_v5.png) | V5 | DIG D0 D1 D2 D3 3V3 GND US TOUCH | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#digital-io) |
| [Board-edge](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/_images/robohat_pinout_v5.png) | V5 | DIG SW ADC PWM MOT | [Section](https://docs.sunfounder.com/projects/robot-hat-v4/en/latest/robot_hat_v5/hardware_introduction.html#pinout) |
