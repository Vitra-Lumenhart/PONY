# R006R White Fang B display test
Run bash gram.sh from Gram with the tunnel on 18787, cc, Python 3.10+ with venv,
and Chrome or Chromium. Missing Pillow and Playwright install in a temporary
venv. No browser download. A private headless window reads the existing /rag
page (both views may load), makes no control clicks and saves only B imagery.
No service, SD or detector deployment. Close the tunnel only after collection.

The C test targets near-white cores with red surroundings. It intentionally
misses dim red emitters. Reference crops assume unchanged framing. Screen
overlays can affect measurements. Display samples are distinct rendered
images, not guaranteed camera frames. The ZIP includes room imagery and
local route names. Keep private. bash gram.sh --test runs a synthetic check.
