#!/bin/bash
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
export WORK="$work"
py=python3
if ! python3 -c 'import PIL, playwright' 2>/dev/null; then
  python3 -m venv "$work/env"
  py="$work/env/bin/python"
  "$py" -m pip -q install Pillow playwright
fi
cc -std=c99 -O3 -Wall -Wextra -Werror peaks.c -o "$work/peaks"
"$py" analyze.py "$@"
