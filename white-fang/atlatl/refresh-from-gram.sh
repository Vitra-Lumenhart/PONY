#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
case "${1:-}" in ''|undo) ;; *) exit 2;; esac
python3 build.py site
tar -cf - refresh.py site/{01..12}.html | ssh -T vitra@topgro 'set -eu
d=$(mktemp -d)
trap "rm -rf -- $d" EXIT
cd "$d"
tar -xf -
python3 refresh.py '"${1:-}"
