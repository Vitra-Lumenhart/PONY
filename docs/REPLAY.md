# Replaying inertial and optical observations

## Body-frame motion

Build with `make`. The offline C program accepts this exact CSV header, followed by calibrated samples. Here are two illustrative rows from a longer stationary interval.

```csv
t_s,ax_g,ay_g,az_g,gx_dps,gy_dps,gz_dps,stationary
0.00,0,0,1,0.10,-0.15,0.30,1
0.05,0,0,1,0.10,-0.15,0.30,1
```

Use increasing timestamps in seconds, acceleration in g and angular rate in degrees per second. The body frame has X forward, Y left and Z up. A level, stationary sensor should read approximately +1 g on Z after mapping. Use the [axis conversion helpers](../src/pony/imu_contract.py) only with confirmed range settings and mounting orientation.

```sh
build/pony_imu_replay 20 < body.csv > attitude.csv
```

Replace 20 with the nominal sampling frequency in Hz (5–500). The program expects a confirmed rest window of three seconds' worth of samples at that rate, then additional samples for attitude. Mark externally confirmed rest with 1 and motion or uncertain rest with 0. The first window estimates residual gyro bias. The filter has a further startup period, flagged in the output. Keep the unit stationary through startup for a controlled turn experiment.

The replay rejects nonfinite values and adjacent intervals outside 0.5 to 1.5 nominal periods. Check the program exit code before accepting output because a rejected recording can leave a partial CSV. The quaternion order is w, x, y, z. The six-axis estimate gives relative yaw and can drift. It cannot supply absolute heading. See [the demo](../tools/demo.py) for a complete input generator.

## Light pulses

The [offline decoder](../src/pony/timecode.py) consumes pairs of monotonic integer nanoseconds and scalar brightness. Use `plan(42)` to generate levels and hold durations for an example byte. The signal uses two 2.2 s markers around eight payload bits and four check bits. A 0.65 s pulse encodes zero, a 1.25 s pulse encodes one. The four-bit cyclic redundancy check detects some errors and provides no authentication.

The decoder estimates transition intervals from adjacent samples. A frame receipt timestamp includes camera and buffering delays. It cannot establish the true exposure time or one-way device latency. The [tests](../tests/test_timecode.py) synthesize all 256 byte values with timing jitter and brightness noise. Real cameras and LEDs still need qualification.
