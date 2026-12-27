#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
if [[ ${1:-} == undo ]];then
 ssh vitra@topgro 'python3 "$HOME/PONY-Foundation/perspectives/ATLATL-R001/deploy.py" undo'
 exit
fi
python3 build.py site
tar -cf - deploy.py mount.py site/{01..12}.html site/row.inc | ssh -T vitra@topgro 'set -eu
d=$(mktemp -d)
trap "rm -rf -- $d" EXIT
cd "$d"
tar -xf -
python3 deploy.py'
echo 'http://127.0.0.1:18787/atlatl/01.html'
