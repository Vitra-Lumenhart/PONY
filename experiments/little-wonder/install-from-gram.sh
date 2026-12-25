#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
ssh_opts=(-T -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=8)
tar -czf - yaw.py test_yaw.py install-local.sh | ssh "${ssh_opts[@]}" pony 'set -eu; test "$(hostname -s)" = pony; umask 077; d=$(mktemp -d); trap '\''rm -rf -- "$d"'\'' EXIT; tar -xzf - -C "$d"; cd "$d"; bash install-local.sh'
