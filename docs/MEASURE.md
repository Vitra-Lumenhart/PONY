# A first measurement on your PiDog V2

We are trying to distinguish two possible hip spacings. A single reproducible observation is useful, even from a partly assembled kit.

With power disconnected and the chassis supported, identify the centers of the two **front upper-leg rotation axes**. Use matching features on the left and right, such as the centers of the corresponding servo horn screws. Keep the limbs where they are. If the pivots are hidden, describe the feature you can see and record any unknown offset.

```text
                    front / head
                       +X
                        ↑
       front left   o ←───────→ o   front right
                    ↕    width
         rear left  o           o   rear right

       top view     +Y points toward the dog's left
```

Measure across the body in millimeters. A measurement from outside face to outside face includes the hardware thickness. Label it as such if that is all you can measure. A screw head can sit several millimeters away from the modeled joint origin along the shaft. Record the side of each hub you used. Without a shared reference plane we cannot treat the reading as an exact URDF offset.

Repeat the reading with the tool repositioned. Report the readings, tool resolution and estimated alignment uncertainty separately. If you know the chassis revision, include it. Do not include serial numbers, home addresses or identifying photographs.

**Example report format** (placeholder values)

```text
Kit and revision:
Axis pair: front left ↔ front right
Reference features and offsets:
Instrument and resolution:
Repeated readings (mm):
Estimated uncertainty (mm) and why:
```

[Submit a measurement](https://github.com/Vitra-Lumenhart/PONY/issues/new?template=measurement.md) or attach a copy of the [worksheet](MEASUREMENTS.csv) to a pull request. Leave unmeasured values blank.
