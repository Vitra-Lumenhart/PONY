# R035: stable live optics before lighting calibration

R007J is an earlier locally held optical lab application. This repository ships a
small source adapter, not that application or its private camera configuration.
The adapter adds /stream/A and /stream/B to the existing native RGB frame cache
and refuses unknown layouts or overwriting an output file. It opens no camera
connections and writes no camera settings. Its metrics sample native decoded
pixels before JPEG compression (excluding the upper timestamp band); they are
encoded-luma proxies, not measured radiance or ISP registers.

Stop only the existing R007I acquisition server before starting the locally
patched R007J on the same port. The DSR R004B reader may remain on its cached
HTTP frame path.

```sh
python3 tools/cloarks_r007j_bridge.py patch LOCAL_R007J.py LOCAL_R035.py
python3 LOCAL_R035.py --self-test
python3 LOCAL_R035.py --port 8772 --no-browser
# separate terminal:
python3 tools/cloarks_r007j_bridge.py audit --port 8772 --seconds 30
PYTHONPATH=src python3 -m unittest discover -s tests -p 'test_cloarks_stream.py'
```

Hold lamps, scene and gaze fixed. A stable candidate is not a photometric
calibration authorization: native exposure, gain, white balance and day/night
state remain unverified. If a telemetry poll fails, an exposure-like or chroma
transition occurs, or clipping exceeds the provisional threshold, obtain a new
baseline only after resolving the observation. Do not use software gain to
conceal clipping.

Keep motor control separately authorized. Native application handoff interrupts
the development camera's RTSP stream; no same-camera concurrent media and motor
ownership is established. A reference instrument or independent physical
witness must verify movement before any rehome. Future media-only worker
qualification must establish resource ownership, continuity during movement
and native ISP readback. No automatic native setting or motor writes are added.

No recordings or images are saved by the telemetry adapter or audit.
