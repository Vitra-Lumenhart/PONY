# Cloarks B amber trial R003

From Gram use bash gram.sh with an existing noninteractive SSH alias topgro.
Requires cc, Python 3.8+ and Pillow (temporary venv and pip install if absent).
bash gram.sh --test runs a synthetic check without contacting Topgro.
Topgro needs Python 3 and the existing loopback optics gateway on 8772.
No service changes, SD writes, camera controls or A requests.

One result ZIP in ~/Downloads includes measurements and, on successful sampling,
a marked indoor photo and three sampled point lists, oldest first. Keep it private.
Preview circles require two of three same-color observations within six pixels.
History includes single-frame candidates. Coordinates normalized from top left.
Measurements use pixel indices, processed RGB sums above local background and
a count of contributing samples. U means unresolved. Peaks are provisional.
Thresholds assume a stationary view. Clipped cores may be unresolved.
Samples can skip source frames. No raw Bayer, emission proof, or camera hosting
is claimed. Confirm the gateway's B mapping and label real emitters before tuning.
