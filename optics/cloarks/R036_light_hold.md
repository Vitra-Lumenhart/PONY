# R036 — reversible visible-light hold

Use the existing trusted local R003A Hue helper for certificate-pinned calls and
an exact group inventory. The hold raises already-on, eligible, non-dynamic
lamps only; the helper excludes safety-path lights. It does not alter hue,
color temperature, on/off, effects, or camera settings. This is a diagnostic,
not a calibrated lamp response measurement.

```sh
python3 tools/cloarks_hue_hold.py --hue-source LOCAL_R003A.py \
  --group 'YOUR_EXACT_GROUP' --port 8772 --seconds 30
```

A 12-second baseline is followed by the bounded brighter hold and a restored
baseline. Numeric frame telemetry is acquired from the existing cache on two
threads. No additional RTSP clients or image/video files are created. The
brightness restoration journal is kept in a private local state directory and
contains resource IDs and numeric settings, not credentials or media. If the
process is forcibly terminated or restoration is unverified, inspect that
journal and the live Hue state before any subsequent write. Ambiguous external
changes are never overwritten. A held stable candidate does not qualify native
ISP readback or calibration.

Native day/night, IR-cut, exposure and white-balance operations remain
unqualified. No firmware or camera actuator operations are included.
