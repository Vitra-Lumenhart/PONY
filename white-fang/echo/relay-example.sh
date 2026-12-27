#!/bin/bash
# Workstation bridge. Set environment to the two SSH aliases and absolute paths.
set -euo pipefail
: "${ROBOT_HOST:?}" "${OBSERVATORY_HOST:?}" "${HEAD_DIR:?}" "${RECEIVER_DIR:?}"
[[ $HEAD_DIR =~ ^/[a-zA-Z0-9._/-]+$ && $RECEIVER_DIR =~ ^/[a-zA-Z0-9._/-]+$ ]]
remote(){ ssh -T -oBatchMode=yes -oStrictHostKeyChecking=yes -oConnectTimeout=8 -oServerAliveInterval=5 -oServerAliveCountMax=2 "$@"; }
remote "$ROBOT_HOST" "exec python3 -Bu $HEAD_DIR/head.py forward" | remote "$OBSERVATORY_HOST" "exec python3 -Bu $RECEIVER_DIR/observe.py receive"
