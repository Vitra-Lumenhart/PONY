# COI · Proposed embedded contract, revision 0.1

The executable in this directory implements the replay subset described in the README. Everything below is the target contract. No manufacturer application, firmware, calibration blob or proprietary encoder library is included.

## Ownership and data flow

One acquisition owner opens the selected driver, snapshots configuration, negotiates channels, maps buffers and starts streaming. It services control even during a frame outage. Each dequeue validates sequence, pixel format, plane offsets, bytes used, stride and timestamp source. Measurements read the buffer in place. Release the buffer exactly once. Async encoders must own a separate buffer or hold a bounded reference until completion. A slow subscriber drops old measurements. Never block capture on a network write.

Use C11 with fixed-width integers and bounded memory. Separate acquisition, scheduling, measurement, serialization, transport and the board adapter. Keep histories, identity association, triangulation, pose, ultrasound fusion and experiment policy on the workstation. The SD distribution holds a versioned binary, manifest, optional source archive and recovery copy. Cross-compile off camera. Start from verified RAM under an authorized launcher with a tested watchdog handover and restoration path.

## Driver boundary

```c
typedef struct coi_device coi_device;
typedef struct coi_frame coi_frame;
typedef struct coi_caps coi_caps;
typedef struct coi_plan coi_plan;
typedef struct coi_readback coi_readback;
typedef struct coi_sink coi_sink;
typedef struct {
    int (*open)(coi_device **);
    int (*capabilities)(coi_device *, coi_caps *);
    int (*validate)(coi_device *, const coi_plan *);
    int (*apply)(coi_device *, const coi_plan *, coi_readback *);
    int (*start)(coi_device *);
    int (*acquire)(coi_device *, coi_frame *, unsigned timeout_ms);
    int (*release)(coi_device *, coi_frame *);
    int (*encode)(coi_device *, const coi_frame *, coi_sink *);
    int (*request_keyframe)(coi_device *);
    int (*stop)(coi_device *);
    int (*restore)(coi_device *);
    int (*close)(coi_device *);
} coi_driver;
```

Return zero or a negative errno. Unsupported operations return -ENOTSUP. Enumerate per-device ranges, step, units, combinations, restart requirements and readback quality. Check V4L2 capture channels, sensor subdevice, ISP parameters and statistics independently. Establish GPIO/PWM polarity, safe limits, actuator timings and ownership per board before enabling writes. Preserve the existing watchdog and recording policy. Use only authorized codec interfaces. A supported factory RTSP stream can be consumed separately.

## Instrument surface

| Group | Proposed fields and units |
|---|---|
| sensor | enable, width/height in pixels, fps numerator/denominator, format, flip, mirror, ROI x/y/w/h, binning |
| exposure | mode, native code, calibrated microseconds, minimum and maximum |
| gain | analog, digital and ISP native code plus calibrated multiplier when known |
| isp | gamma, saturation, contrast, brightness, sharpness, denoise, white balance, RGB gains, monochrome, color matrix, raw LUT |
| ir | enable, duty fraction, frequency Hz, auto policy |
| ircut / daynight | visible or extended-spectrum filter position, automatic switching policy |
| photo / video | enable, codec, dimensions, rational cadence, bitrate bits/s, quality, GOP frames, snapshot and keyframe requests |
| light | grid dimensions, channel mask, depth, period in microseconds, mean, variance and peak |
| rag | cadence, source plane, background window, channel excess thresholds, clipping margin, ROI, maximum observations |
| status | active generation, measured rates, buffer drops, temperature if available, clock quality, faults, ownership |

The control interpreter accepts get, set, capture, subscribe, unsubscribe, capabilities, status, restore, begin, commit and abort. Never execute shell text. Validate the whole plan before committing. Report transaction ID, requested and accepted values, readbacks, first affected sequence and settling state. Roll back on a failed readback and latch a fault on a failed rollback. Keep desired policy on the workstation. A disconnect must leave a defined safe state.

## Measurement records

Frame metadata includes device and boot session IDs, driver sequence, geometry, format, exposure and gain codes, acquisition, dequeue, processing and dispatch times. Use uint64 monotonic nanoseconds with source, missing-value flags and uncertainty. Record reception separately. Estimate offsets and drift with repeated exchanges. Preserve rolling-shutter row timing when known. Never treat repeated observations or interpolations as new acquisitions.

Grid cells span the calibrated field of view. Begin with 8×4 Y, then test 16×9, 32×18 RGB, 64×36, 96×54 and 192×108. Mean is the sum divided by sample count. Variance is the second moment minus the squared mean. Mask and aggregate before any public release. Coarse grids can disclose occupancy. Public demos default to synthetic inputs.

For RAG, estimate local background, select channel excess maxima, group connected pixels and compute sum(weight × coordinate) / sum(weight) on eligible pixels. Mark near clipping, clipping, color validity, low signal, edge contact and verified pre-curve provenance separately. A processed plane cannot establish pre-ISP behavior. Keep up to 32 observations per frame. Each proposed 24-byte point has uint32 frame-local ID, signed Q16.16 x/y, uint16 peak/background/area/confidence, uint8 color and flags, and two reserved zero bytes. Track identities on the workstation.

## Proposed transport v1

Use an authenticated private network. Prefer IPv4 on constrained cameras and dual stack at the workstation. Do not expose control or telemetry publicly. Candidate ports are TCP 18952 for authenticated control, UDP 18953 for measurements, loopback TCP 18954 for the terminal and UDP 18955 for timing. Use reliable photo transfers and negotiated RTSP/RTP for optional continuous video. Keep clocks and measurement traffic separate from large transfers.

Logical IDs are 0 control, 1 status, 2 photo, 3 video, 4 light, 5 RAG, 6 clock, 7 calibration, 8 diagnostics, 9 PTZ, 10 ultrasound, 11 audio, 12 IMU and 13 touch. PTZ is a separate owner and requires explicit authorization.

Proposed datagrams use big-endian fields, no C padding, maximum 1200 bytes including the 36-byte header.

| Offset | Type | Field |
|---:|---|---|
| 0 | 4 bytes | ASCII COI1 |
| 4 | u8 | version 1 |
| 5 | u8 | channel |
| 6 | u16 | flags, bit 0 means valid acquisition time |
| 8 | u32 | device |
| 12 | u32 | boot session |
| 16 | u32 | sequence |
| 20 | u64 | acquisition ns or zero |
| 28 | u16 | fragment payload bytes |
| 30 | u16 | zero-based fragment index |
| 32 | u16 | fragment count, 1–256 |
| 34 | u16 | reserved zero |

Reject malformed lengths, unknown versions, inconsistent metadata and out-of-range fragments before allocation. Reassemble by device, session, channel and sequence with a bounded deadline and memory budget. Discard incomplete records and report drops. The header provides no authentication. Specify and test payload schemas before interoperability claims.

## Acceptance ladder

| Release | Evidence required |
|---|---|
| R007Q | Device capabilities and real authenticated command replies |
| R007R-COI | Ten minutes of acquisition and verified recovery |
| R007S | Five exposure settings with readback and measured optical response |
| R007T | Independent emitter and filter state evidence |
| R007U | Two cameras × two resolutions × color/mono × emitter on/off × two filter positions. Record unsupported cells and preserve native dimensions |
| R008 | Concurrent 1 Hz photos, 15 Hz grids and per-acquisition RAG at measured throughput |
| R009 | Establish sampling plane and quantify clipping with controlled light |
| R010 | Pair clocks and characterize synchronization uncertainty |
| R011 | Calibrated rays and illumination in Blender |
| R012 | Compare tracked physical motion with an independent reference |

Initial targets are 25–30 acquisitions/s if supported, under 10 ms RAG processing and under 2 ms clock uncertainty. Report distributions and missed deadlines. To save Wi-Fi capacity reduce data on camera before transmission. Measure bytes at the interface. At 30 Hz, 16 points × 24 bytes cost 92.16 kbit/s before headers. A 32×18 RGB8 grid at 15 Hz adds 207.36 kbit/s. A 150 kB photograph each second adds 1.2 Mbit/s.
