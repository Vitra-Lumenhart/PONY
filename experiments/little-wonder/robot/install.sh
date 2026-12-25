#!/usr/bin/env bash
# Install on the robot with its Robot HAT Python environment activated.
set -euo pipefail
cd "$(dirname "$0")"
umask 077
py=$(command -v python3)
[[ "$py" =~ ^/[a-zA-Z0-9._/-]+$ ]] || { echo 'Use a Python path without spaces or special characters.'; exit 1; }
grep -aq 'Raspberry Pi' /proc/device-tree/model || { echo 'Run this on the robot.'; exit 1; }
"$py" -B - <<'PY'
import importlib.util
if not importlib.util.find_spec("robot_hat"):
    raise SystemExit("Activate the Python environment containing robot_hat.")
PY
unit=pony-little-wonder.service
target="$HOME/.config/systemd/user/$unit"
dest="$HOME/.local/share/little-wonder"
if [[ -e "$target" ]] && ! grep -Fxq '# Little Wonder' "$target"; then
    echo 'A different controller owns this service name. No changes made.'
    exit 1
fi
if [[ $(loginctl show-user "$(id -un)" -p Linger --value) != yes ]]; then
    loginctl --no-ask-password enable-linger "$(id -un)"
fi
test "$(loginctl show-user "$(id -un)" -p Linger --value)" = yes
mkdir -p "$dest" "$(dirname "$target")"
install -m 600 yaw.py "$dest/yaw.py"
cat > "$target" <<UNIT
# Little Wonder
[Unit]
Description=Little Wonder head movement
[Service]
ExecStart=$py -Bu %h/.local/share/little-wonder/yaw.py
NoNewPrivileges=yes
TimeoutStopSec=5
[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
systemctl --user enable "$unit"
systemctl --user restart "$unit"
sleep 2
systemctl --user is-active "$unit"
journalctl --user -u "$unit" -n 5 --no-pager || true
