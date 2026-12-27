# Part index

[Troubleshooting](diagnostics.md) · [Full table](catalog/parts.csv) · [Blender](catalog/README.md)

Direct means a relevant symptom. Context means background only. Neither identifies a failed part.

## SYS

**PiDog V2** · Reference build with the Raspberry Pi 4 between the sound board and Robot HAT.  

[Q1](diagnostics.md#q1) · [Q2](diagnostics.md#q2) · [Q4](diagnostics.md#q4) · [Drawing pi4](atlas/README.md#r-pi4) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## PI4

**Raspberry Pi 4** · Middle layer. Time-stamps observations before transport. CSI GPIO SPI I2C

[Q1](diagnostics.md#q1) · [Q2](diagnostics.md#q2) · [Q3](diagnostics.md#q3) · [Q7](diagnostics.md#q7) · [Q10](diagnostics.md#q10) · [Q11](diagnostics.md#q11) · [Q12](diagnostics.md#q12) · [Q13](diagnostics.md#q13) · [Q21](diagnostics.md#q21) · [Drawing 02](atlas/README.md#r-02) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## HAT

**Robot HAT 5** · Top controller board routes actuator power and digital signals. 40-pin GPIO

[Q1](diagnostics.md#q1) · [Q2](diagnostics.md#q2) · [Q10](diagnostics.md#q10) · [Q12](diagnostics.md#q12) · [Q13](diagnostics.md#q13) · [Q19](diagnostics.md#q19) · [Drawing 05](atlas/README.md#r-05) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## BAT

**Battery** · Pack under the controller stack. Separate supply readings from servo load transients. Battery socket

[Q9](diagnostics.md#q9) · [Q19](diagnostics.md#q19) · [Drawing 08](atlas/README.md#r-08) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## SND

**Sound Direction Sensor** · Lower bearing board. Its direction belongs in the chassis frame. SPI0 CE0 GPIO6

[Q6](diagnostics.md#q6) · [Q7](diagnostics.md#q7) · [Q14](diagnostics.md#q14) · [Drawing 01](atlas/README.md#r-01) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## MIC

**Array Microphone** · Array elements on the sound board. Direction output alone does not supply three audio streams. Sound processor

[Q14](diagnostics.md#q14) · [Drawing skin-sound](atlas/README.md#r-skin-sound) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md)

## IMU

**6-DOF IMU** · Body acceleration and angular rate. Compare against the horizon at rest. I2C 0x36

[Q6](diagnostics.md#q6) · [Q18](diagnostics.md#q18) · [Drawing 37](atlas/README.md#r-37) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## RGB

**RGB Board** · Eleven-channel chest bar. WS2812 in mesh names is a model label only. Confirm the controller marking before selecting a driver. I²C 0x74 · four-pin

[Q17](diagnostics.md#q17) · [Q18](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## PIX

**RGB Pixel** · One chest marker per optical slot. Validate the order by lighting one at a time. I²C via RGB board

[Q17](diagnostics.md#q17) · [Q18](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## CAM

**Camera Module** · Register the lens center at exposure. Model identity requires camera enumeration. CSI

[Q6](diagnostics.md#q6) · [Q7](diagnostics.md#q7) · [Q11](diagnostics.md#q11) · [Drawing 04](atlas/README.md#r-04) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT05](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/05-memory/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## US

**Ultrasonic Module** · Two apertures form one range instrument. An invalid return is missing range. D0 D1

[Q6](diagnostics.md#q6) · [Q16](diagnostics.md#q16) · [Drawing 69](atlas/README.md#r-69) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## TOUCH

**Touch Switch Module** · Two contact channels support ordered strokes. Idle high alone cannot confirm wiring. D2 D3

[Q6](diagnostics.md#q6) · [Q15](diagnostics.md#q15) · [Drawing 71](atlas/README.md#r-71) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## FFC

**FFC Cable** · Pink ribbon between Pi 4 and the lens board. Inspect both latch orientations. CSI

[Q11](diagnostics.md#q11) · [Drawing 04](atlas/README.md#r-04) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## FPC

**FPC Cable** · Pi 5 alternative to the Pi 4 ribbon. Pi 5

[Q11](diagnostics.md#q11) · [Drawing 03](atlas/README.md#r-03) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## SEVEN

**Seven-pin Wire** · Sound module harness routed beneath the computer. Sound

[Q14](diagnostics.md#q14) · [Drawing 01](atlas/README.md#r-01) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## FOUR

**Four-pin Wire** · Four routes shown for RGB, IMU, ultrasound and touch. Pinouts differ. Module-specific

[Q15](diagnostics.md#q15) · [Q16](diagnostics.md#q16) · [Q17](diagnostics.md#q17) · [Q18](diagnostics.md#q18) · [Drawing 36](atlas/README.md#r-36) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## SER

**Servo** · Eight leg drives, three neck drives and one tail drive. Occurrences below split this total. PWM

[Q4](diagnostics.md#q4) · [Q5](diagnostics.md#q5) · [Q8](diagnostics.md#q8) · [Q9](diagnostics.md#q9) · [Q10](diagnostics.md#q10) · [Drawing 11](atlas/README.md#r-11) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## ARM

**Servo Arm** · Indexes an output spline against the attached plate. Spline

[Q8](diagnostics.md#q8) · [Q9](diagnostics.md#q9) · [Drawing 12](atlas/README.md#r-12) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## STAND

**Assembly Stand** · Supports the chassis during assembly. Use as a repeatable bench reference.  

[Q4](diagnostics.md#q4) · [Q8](diagnostics.md#q8) · [Q9](diagnostics.md#q9) · [Drawing 41](atlas/README.md#r-41) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md)

## BODY

**Chassis** · Body reference for comparing motion and sensor extrinsics. base_link

[Q9](diagnostics.md#q9) · [Drawing 30](atlas/README.md#r-30) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md)

## HEAD

**Head** · Rigid carrier for the optical, range and contact modules. Neck

[Q5](diagnostics.md#q5) · [Drawing face](atlas/README.md#r-face) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## TAIL

**Tail** · Rear appendage driven independently of the eight leg joints. P9

[Q5](diagnostics.md#q5) · [Drawing 12](atlas/README.md#r-12) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## D0

**Echo** · Ultrasonic harness, white lead. Identify the bundle before connecting. D0 · GPIO17

[Q16](diagnostics.md#q16) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## D1

**Trigger** · Ultrasonic harness, yellow lead. Identify the bundle before connecting. D1 · GPIO4

[Q16](diagnostics.md#q16) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## D2

**Touch L** · Touch harness, green lead. Identify the bundle before connecting. D2 · GPIO27

[Q15](diagnostics.md#q15) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## D3

**Touch R** · Touch harness, yellow lead. Identify the bundle before connecting. D3 · GPIO22

[Q15](diagnostics.md#q15) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## 3V3

**3V3** · Red supply on each head sensor harness. Disconnect power before rewiring. 3V3

[Q15](diagnostics.md#q15) · [Q16](diagnostics.md#q16) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## GND

**GND** · Black return for each head sensor harness. GND

[Q15](diagnostics.md#q15) · [Q16](diagnostics.md#q16) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## A0

**Analog 0** · Raw ADC input. No optical assignment has been verified. A0

[Q6 context](diagnostics.md#q6) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## A1

**Analog 1** · Raw ADC input. No optical assignment has been verified. A1

[Q6 context](diagnostics.md#q6) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## A2

**Analog 2** · Raw ADC input. No optical assignment has been verified. A2

[Q6 context](diagnostics.md#q6) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## A3

**Analog 3** · Raw ADC input. No optical assignment has been verified. A3

[Q6 context](diagnostics.md#q6) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## A4

**Analog 4** · Battery monitor on the reference configuration. A4

[Q6 context](diagnostics.md#q6) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## P0

**Leg servo P0** · Driver assigns the back left pair. Confirm individual joint signs before binding. PWM P0

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 33](atlas/README.md#r-33) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P1

**Leg servo P1** · Driver assigns the back left pair. Confirm individual joint signs before binding. PWM P1

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 33](atlas/README.md#r-33) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P2

**Leg servo P2** · Driver assigns the front left pair. Confirm individual joint signs before binding. PWM P2

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 33](atlas/README.md#r-33) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P3

**Leg servo P3** · Driver assigns the front left pair. Confirm individual joint signs before binding. PWM P3

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 33](atlas/README.md#r-33) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P4

**Yaw servo P4** · Yaw drive from the twelve-servo allocation. Verify axis and sign independently of model numbering. PWM P4

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Drawing 63](atlas/README.md#r-63) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## P5

**Pitch servo P5** · Pitch drive from the twelve-servo allocation. Verify axis and sign independently of model numbering. PWM P5

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Drawing 63](atlas/README.md#r-63) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## P6

**Roll servo P6** · Roll drive from the twelve-servo allocation. Verify axis and sign independently of model numbering. PWM P6

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Drawing 63](atlas/README.md#r-63) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## P7

**Leg servo P7** · Driver assigns the front right pair. Confirm individual joint signs before binding. PWM P7

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 34](atlas/README.md#r-34) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P8

**Leg servo P8** · Driver assigns the front right pair. Confirm individual joint signs before binding. PWM P8

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 34](atlas/README.md#r-34) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P9

**Tail servo P9** · Tail drive from the twelve-servo allocation. Verify axis and sign independently of model numbering. PWM P9

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Drawing 32](atlas/README.md#r-32) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P10

**Leg servo P10** · Driver assigns the back right pair. Confirm individual joint signs before binding. PWM P10

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 34](atlas/README.md#r-34) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## P11

**Leg servo P11** · Driver assigns the back right pair. Confirm individual joint signs before binding. PWM P11

[Q8 context](diagnostics.md#q8) · [Q10 context](diagnostics.md#q10) · [Q9 context](diagnostics.md#q9) · [Drawing 34](atlas/README.md#r-34) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## N1

**Neck 1** · Serial neck link in the Blender reference. Link index is independent of PWM number. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing neck](atlas/README.md#r-neck) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## N2

**Neck 2** · Serial neck link in the Blender reference. Link index is independent of PWM number. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing neck](atlas/README.md#r-neck) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## N3

**Neck 3** · Serial neck link in the Blender reference. Link index is independent of PWM number. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing neck](atlas/README.md#r-neck) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## front_left_leg_a

**Front Left A** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## front_left_leg_b

**Front Left B** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## front_left_acrylic

**Front Left Foot** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## front_right_leg_a

**Front Right A** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## front_right_leg_b

**Front Right B** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## front_right_acrylic

**Front Right Foot** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_left_leg_a

**Back Left A** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_left_leg_b

**Back Left B** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_left_acrylic

**Back Left Foot** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_right_leg_a

**Back Right A** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_right_leg_b

**Back Right B** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## back_right_acrylic

**Back Right Foot** · Rig segment for checking the mirrored leg chain. Confirm physical instance before binding a channel. 

[Q8 context](diagnostics.md#q8) · [Q9 context](diagnostics.md#q9) · [Drawing 14](atlas/README.md#r-14) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT03](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/03-gait/DIRECTIVE.md)

## ST-A

**Plate A** · Electronics carrier. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-B

**Plate B** · Tail bracket. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-C

**Plate C** · Leg link. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-D

**Plate D** · Leg link. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-E

**Plate E** · Chassis side. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-F

**Plate F** · Cross brace. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-G

**Plate G** · Chest carrier. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-H

**Plate H** · Rear panel. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md)

## ST-I

**Plate I** · Neck base. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-J

**Plate J** · Servo mount. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-K

**Plate K** · Neck link. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-L

**Plate L** · Neck link. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-M

**Plate M** · Motor plate. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-N

**Plate N** · Upper bracket. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-O

**Plate O** · Head mount. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-P

**Plate P** · Camera shell. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## ST-Q

**Plate Q** · Face support. Structural family, keyed by the inventory letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing plates](atlas/README.md#r-plates) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## AC-A

**Acrylic Plate A** · Stand upright. Keep separate from the structural plate with this letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing acrylic](atlas/README.md#r-acrylic) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## AC-B

**Acrylic Plate B** · Stand cross member. Keep separate from the structural plate with this letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing acrylic](atlas/README.md#r-acrylic) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## AC-D

**Acrylic Plate D** · Foot pad. Keep separate from the structural plate with this letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing acrylic](atlas/README.md#r-acrylic) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## AC-E

**Acrylic Plate E** · Range sensor retainer. Keep separate from the structural plate with this letter. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing acrylic](atlas/README.md#r-acrylic) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M1.5x3

**M1.5x3 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M2x6

**M2x6 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M2x10

**M2x10 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M2.5x6

**M2.5x6 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M3x6

**M3x6 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screw-M3x12

**M3x12 Screw** · Threaded fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Nut-M2

**M2 Nut** · Mating thread. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Nut-M3

**M3 Nut** · Mating thread. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Washer-Spring

**Spring Washer** · Joint hardware. Match the washer symbol to the pivot. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Washer-Metal

**Metal Washer** · Joint hardware. Match the washer symbol to the pivot. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Rivet-R2048

**R2048 Rivet** · Plate fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Rivet-R2056

**R2056 Rivet** · Plate fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Rivet-R2655

**R2655 Rivet** · Plate fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Rivet-R3055

**R3055 Rivet** · Plate fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Rivet-R3090

**R3090 Rivet** · Plate fastener. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Standoff-M2.5x8+6

**M2.5x8+6 Standoff** · Sets a mounting separation. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Standoff-M2.5x20

**M2.5x20 Standoff** · Sets a mounting separation. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Standoff-M2.5x30

**M2.5x30 Standoff** · Sets a mounting separation. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Standoff-M3x11

**M3x11 Standoff** · Sets a mounting separation. Inventory count includes supplied hardware. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing hardware](atlas/README.md#r-hardware) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## LoopTape

**Loop Tape** · Retains battery. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## CableTie

**Cable Tie** · Secures the tail assembly. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## CableWrap

**Cable Wrap** · Protects routed leads. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## RedDotSticker

**Red Dot Sticker** · Labels mirrored leg parts. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Screwdriver

**Screwdriver** · Seats threaded fasteners. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## Wrench

**Wrench** · Holds mating nuts. 

[Q1 context](diagnostics.md#q1) · [Q4 context](diagnostics.md#q4) · [Drawing inventory](atlas/README.md#r-inventory) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## GPIO

**GPIO Header** · Computer to controller stack connection. 

[Q10](diagnostics.md#q10) · [Drawing 05](atlas/README.md#r-05) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## DIG

**Digital Header** · Head signal and power rows. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing 72](atlas/README.md#r-72) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## PWM

**PWM Header** · Servo pulse outputs grouped by bank. 

[Q10](diagnostics.md#q10) · [Drawing 63](atlas/README.md#r-63) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## ADC

**ADC Header** · Analog conversion inputs. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## SPI

**SPI Header** · Serial link to the sound processor. 

[Q14](diagnostics.md#q14) · [Drawing 01](atlas/README.md#r-01) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## I2C

**I2C Socket** · Shared serial bus for instrumentation. 

[Q17](diagnostics.md#q17) · [Q18](diagnostics.md#q18) · [Drawing 37](atlas/README.md#r-37) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## UART

**UART Header** · Modeled serial header group, confirm pinout before use. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## USB

**USB-C** · Activation and charging connector. 

[Q19](diagnostics.md#q19) · [Drawing 11](atlas/README.md#r-11) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## SW

**Power Switch** · Physical power control. 

[Q19](diagnostics.md#q19) · [Drawing 29](atlas/README.md#r-29) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## ZERO

**ZERO Button** · Assembly servo reference control. 

[Q8](diagnostics.md#q8) · [Q10](diagnostics.md#q10) · [Drawing 44](atlas/README.md#r-44) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## RST

**Reset Button** · Reset control in board model. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## USR

**User Button** · User input cap in board model. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## SPK

**Speaker** · Audio output assembly. 

[Q3](diagnostics.md#q3) · [Q5](diagnostics.md#q5) · [Q7](diagnostics.md#q7) · [Q12](diagnostics.md#q12) · [Q20](diagnostics.md#q20) · [Q21](diagnostics.md#q21) · [Drawing 05](atlas/README.md#r-05) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## MOT

**Motor Socket** · Separate motor connector family, allocation unknown. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## MCU

**Microcontroller** · Modeled controller package. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## DRV

**Motor Driver** · Modeled drive electronics. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT02](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/02-reality/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md)

## IND

**Inductor** · Power circuit component in board model. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## PWR

**Status LED** · Indicator candidates on host and modules, confirm each optically. 

[Q17](diagnostics.md#q17) · [Q19](diagnostics.md#q19) · [Drawing skin-hat](atlas/README.md#r-skin-hat) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## TR

**Sound Processor** · Direction processor envelope on lower board. 

[Q14](diagnostics.md#q14) · [Drawing 01](atlas/README.md#r-01) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md)

## SP

**Board Spacer** · Modeled separation between electronics layers. 

[Q1 context](diagnostics.md#q1) · [Q2 context](diagnostics.md#q2) · [Drawing 02](atlas/README.md#r-02) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md)

## CSI

**CSI Connector** · Ribbon latch on the camera path. 

[Q11](diagnostics.md#q11) · [Drawing 66](atlas/README.md#r-66) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT10](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/10-eye/DIRECTIVE.md)

## JST

**IMU Connector** · Provisional socket on the inertial board. 

[Q18](diagnostics.md#q18) · [Drawing 37](atlas/README.md#r-37) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md) · [AT08](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/08-gravity/DIRECTIVE.md)

## LED00

**Chest LED 0** · Model marker index. Hardware order remains to be verified. RGB 00

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED01

**Chest LED 1** · Model marker index. Hardware order remains to be verified. RGB 01

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED02

**Chest LED 2** · Model marker index. Hardware order remains to be verified. RGB 02

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED03

**Chest LED 3** · Model marker index. Hardware order remains to be verified. RGB 03

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED04

**Chest LED 4** · Model marker index. Hardware order remains to be verified. RGB 04

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED05

**Chest LED 5** · Model marker index. Hardware order remains to be verified. RGB 05

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED06

**Chest LED 6** · Model marker index. Hardware order remains to be verified. RGB 06

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED07

**Chest LED 7** · Model marker index. Hardware order remains to be verified. RGB 07

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED08

**Chest LED 8** · Model marker index. Hardware order remains to be verified. RGB 08

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED09

**Chest LED 9** · Model marker index. Hardware order remains to be verified. RGB 09

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## LED10

**Chest LED 10** · Model marker index. Hardware order remains to be verified. RGB 10

[Q17 context](diagnostics.md#q17) · [Q18 context](diagnostics.md#q18) · [Drawing 35](atlas/README.md#r-35) · [AT01](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/01-body/DIRECTIVE.md) · [AT09](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/09-stars/DIRECTIVE.md) · [AT11](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/11-silicon/DIRECTIVE.md)

## ZERO2

**Zero 2 W** · Alternative host configuration. Excluded from the Pi 4 build. 

[Q1](diagnostics.md#q1) · [Q3](diagnostics.md#q3) · [Q20](diagnostics.md#q20) · [Q21](diagnostics.md#q21) · [Drawing 01-zero](atlas/README.md#r-01-zero) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## PI3

**Pi 3** · Alternative host configuration. Excluded from the Pi 4 build. 

[Q1](diagnostics.md#q1) · [Q3](diagnostics.md#q3) · [Drawing stack](atlas/README.md#r-stack) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## PI5

**Pi 5** · Alternative host configuration. Excluded from the Pi 4 build. 

[Q1](diagnostics.md#q1) · [Q3](diagnostics.md#q3) · [Q11](diagnostics.md#q11) · [Drawing stack](atlas/README.md#r-stack) · [AT07](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/07-first-hour/DIRECTIVE.md) · [AT12](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/12-compute/DIRECTIVE.md)

## AUDIO

**HAT Microphone** · Recording input on the V2 controller. Direction sensing uses the separate array. HAT audio

[Q13](diagnostics.md#q13) · [Drawing 05](atlas/README.md#r-05) · [AT04](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/04-curiosity/DIRECTIVE.md) · [AT06](https://github.com/Vitra-Lumenhart/PONY/blob/1ac698fd926e45a8817880429149b9ee4f797c066d680cae71c9f29b95a08dfa/white-fang/atlatl/directives/06-nerves/DIRECTIVE.md)
