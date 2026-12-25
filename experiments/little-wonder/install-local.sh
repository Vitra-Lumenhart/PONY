#!/usr/bin/env bash
set -euo pipefail
umask 077
test "$(hostname -s)" = pony
py="$HOME/pony/.venv/bin/python"
"$py" -B test_yaw.py
"$py" -B - <<'PY'
import importlib.util, yaw
trim=yaw.calibration()
if not importlib.util.find_spec('robot_hat'):
    raise SystemExit('robot_hat missing')
print('PONY | environment and trim policy checked')
PY
unit=pony-little-wonder.service
folder="$HOME/pony/little-wonder-r072"
target="$HOME/.config/systemd/user/$unit"
if [[ -e "$target" ]] && ! grep -qx '# PONY R072' "$target";then echo 'Different unit present; unchanged';exit 1;fi
if systemctl --user is-active --quiet "$unit";then
  echo 'Already active. No second controller started.'
  journalctl --user -u "$unit" -n 4 --no-pager
  exit
fi
if pgrep -af '[a]rticulate.py|[p]ony-actuation.lock|[r]obot_hat import Servo|[p]idog/examples/|[l]ittle-wonder-r072/yaw.py' >/dev/null;then
 echo 'Existing motor process suspected. No changes.';exit 1
fi
mkdir -p "$folder" "$(dirname "$target")"
install -m 600 yaw.py "$folder/yaw.py"
cat > "$target" <<'UNIT'
# PONY R072
[Unit]
Description=Little Wonder | local P4 yaw
[Service]
Type=simple
WorkingDirectory=%h/pony/little-wonder-r072
ExecStart=%h/pony/.venv/bin/python -Bu %h/pony/little-wonder-r072/yaw.py
NoNewPrivileges=yes
Restart=on-abnormal
RestartSec=15
TimeoutStopSec=5
[Install]
WantedBy=default.target
UNIT
systemctl --user daemon-reload
if [[ $(loginctl show-user "$(id -un)" -p Linger --value) != yes ]];then
 loginctl --no-ask-password enable-linger "$(id -un)" || { echo 'STOP: login persistence unavailable'; exit 1; }
fi
test "$(loginctl show-user "$(id -un)" -p Linger --value)" = yes
systemctl --user enable --now "$unit"
systemctl --user is-enabled "$unit"
sleep 9
journalctl --user -u "$unit" -n 6 --no-pager || true
systemctl --user is-active "$unit"
loginctl show-user "$(id -un)" -p Linger
echo 'Commands only. Verify physical head motion directly.'
