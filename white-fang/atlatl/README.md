# White Fang / ATLATL R001

Run `bash install-from-gram.sh` on Gram. Requires Python 3.9+, tar, existing SSH
access to vitra@topgro and the existing White Fang gateway on Topgro port
8787. Keep the usual Gram tunnel to port 18787. Refresh an open page.
The installer builds twelve standalone documents, appends a small handler
extension to the imported original gateway and restarts only the perspectives
user service. It does not edit the camera, relay, Blender or sensor programs.
A gateway restart briefly interrupts HTTP access. Install between motion trials.

The original gateway is backed up in ~/PONY-Foundation/perspectives/ATLATL-R001.
Run `bash install-from-gram.sh undo` from Gram to undo. Restoration refuses to
overwrite later changes. No gateway restart is needed for a local preview.
Use `python3 build.py preview/atlatl && python3 -m http.server 8090 --bind 127.0.0.1 --directory preview`
and visit /atlatl/01.html. The top row needs the real gateway.
Static canvas diagrams draw once. No measurements, collaboration claims,
live state or telemetry requests are embedded. All scenarios are illustrative.

## R002 · Vitra’s question

Start with [the twelve firing arcs](directives/VITRA.md). Each VITRA.md sits
beside its original DIRECTIVE.md. The first question and opening answer feed
the static poster. Keep their Markdown line structure when editing. Run
`python3 build.py` after changes. The canvas source stays unchanged.

For an existing R001 installation run `bash refresh-from-gram.sh` on Gram.
It checks the twelve original pages against their known digests, backs them
up on Topgro, replaces only those pages and verifies the resulting bytes.
It refuses unknown local edits. Use `bash refresh-from-gram.sh undo` to
restore that backup. Refresh the browser. No service restart or hardware
access is part of the refresh. For first installation use the original
install command above with the full updated directory.
