#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
host=${1:-topgro}
addr=$(ssh "$host" 'echo "$SSH_CONNECTION"' | awk 'END{print $3}')
python3 - "$addr" <<'PY'
import ipaddress,sys
a=ipaddress.IPv4Address(sys.argv[1])
if not a.is_private or a.is_loopback or a.is_unspecified: sys.exit("Need a private Topgro IPv4 address")
PY
ssh "$host" 'mkdir -p "$HOME/.local/share/pony-rag-a"'
scp rag.py "$host:.local/share/pony-rag-a/rag.py"
ssh "$host" bash -s -- "$addr" <<'REMOTE'
set -eu
cd "$HOME/.local/share/pony-rag-a"
py=/usr/bin/python3
if ! "$py" -c 'import PIL,numpy' 2>/dev/null; then
    "$py" -m venv env
    py="$PWD/env/bin/python"
    "$py" -m pip install numpy Pillow
fi
"$py" - <<'PY'
import rag,time
for i in range(40):
    rag.sample()
    if len(rag.history)==3:
        print('Topgro observed three A frames')
        break
    time.sleep(.13)
else:
    print(rag.read('/stream/A')[:400])
    raise SystemExit('A preflight failed: check source_seq, monotonic arrival_s and JPEG freshness')
PY
systemctl --user stop pony-rag-a.service 2>/dev/null || true
systemd-run --user --collect --unit=pony-rag-a "$py" "$PWD/rag.py" "$1"
REMOTE
url="http://$addr:8793/rag/A.json"
echo "$url"
python3 - "$url" <<'PY'
import json,time,sys,urllib.request
get=urllib.request.build_opener(urllib.request.ProxyHandler({})).open
prev=None
for i in range(20):
    time.sleep(.65)
    try:
        with get(sys.argv[1],timeout=2) as r:
            frames=json.load(r)['frames']
    except OSError as e:
        print(e)
        continue
    seq=[f['seq'] for f in frames]
    print(seq, [ {k:len(v) if v is not None else 'overflow' for k,v in f['candidates'].items()} for f in frames])
    if len(seq)==3 and seq==sorted(set(seq)):
        if prev is not None and seq[0]>prev:
            print('PASS: two disjoint A histories retrieved on Gram')
            break
        if prev is None: prev=seq[-1]
else:
    sys.exit('FAIL: no advancing history from Gram')
PY
