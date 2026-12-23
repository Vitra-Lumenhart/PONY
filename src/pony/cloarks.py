"""Read-only CLOARKS commissioning contract; no actuator writes."""
from __future__ import annotations

import re
import subprocess

from pony.cloarks_recovery import recovery

SCHEMA = "pony.cloarks.preflight.v1"
# Only categorical inventory leaves the remote shell; no serials, logs,
# configuration values, network addresses, media or raw descriptors.
SURVEY = r'''
printf 'protocol=cloarks-preflight-v1\n'
if [ "$(hostname)" != "$1" ]; then
    printf 'identity=mismatch\n'
    exit 0
fi
printf 'identity=match\n'
flag() { if [ "$2" = 1 ]; then printf '%s=present\n' "$1"; else printf '%s=absent\n' "$1"; fi; }
node() { if [ -c "$2" ]; then flag "$1" 1; else flag "$1" 0; fi; }
node motor /dev/motor
node companion /dev/ms32006_dc
node i2c /dev/i2c-1
node video /dev/video-0-0
node encoder /dev/venc
node isp /dev/isp-param-0
node microphone /dev/pcmC0D0c
node speaker /dev/pcmC0D0p
if [ -d /sys/class/gpio/gpio10 ]; then flag motor_gpio_export 1; else flag motor_gpio_export 0; fi
if [ -d /run/vitra-ptz.lock ]; then flag lease 1; else flag lease 0; fi
a=0; m=0
for p in /proc/[0-9]*; do
    [ -r "$p/comm" ] || continue
    read -r c < "$p/comm" || continue
    case "$c" in addx_app) a=$((a+1));; monitor) m=$((m+1));; esac
done
printf 'native_app=%s\n' "$a"
printf 'supervisor=%s\n' "$m"
printf 'complete=yes\n'
'''
FLAGS = ("motor", "companion", "i2c", "video", "encoder", "isp",
         "microphone", "speaker", "motor_gpio_export", "lease")
CAPABILITIES = (
    "pan", "tilt", "exposure", "gain", "white_balance", "sensor_rate",
    "encoder_rate", "microphone_rate", "speaker_rate", "voice",
    "buttons", "ir_illumination", "white_illumination", "ir_cut",
    "auxiliary_sensors", "clock", "storage", "health",
)
SAFE_HOST = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,252}\Z")


def receipt(status, *, inventory=None):
    return {
        "schema": SCHEMA,
        "source": "local_validation" if status == "invalid_arguments" else "live_read_only",
        "status": status,
        "recovery": recovery(status),
        "inventory": inventory or {},
        "recording_state": "unverified",
        "physical_movement": "unattested",
        "actuation_enabled": False,
        "capabilities": {name: "unqualified" for name in CAPABILITIES},
    }


def parse_survey(output: str):
    parsed = {}
    for line in output.splitlines():
        key, sep, value = line.partition("=")
        if not sep or key in parsed:
            return receipt("invalid_receipt")
        parsed[key] = value
    if parsed.get("protocol") != "cloarks-preflight-v1":
        return receipt("invalid_receipt")
    if parsed == {"protocol": "cloarks-preflight-v1", "identity": "mismatch"}:
        return receipt("identity_mismatch")
    expected = {"protocol", "identity", "native_app", "supervisor",
                "complete", *FLAGS}
    if set(parsed) != expected or parsed["identity"] != "match" or parsed["complete"] != "yes":
        return receipt("invalid_receipt")
    if any(parsed[k] not in ("present", "absent") for k in FLAGS):
        return receipt("invalid_receipt")
    if any(not re.fullmatch(r"[0-9]{1,6}", parsed[k]) for k in ("native_app", "supervisor")):
        return receipt("invalid_receipt")
    inventory = {key: parsed[key] for key in FLAGS}
    inventory.update({key: int(parsed[key]) for key in ("native_app", "supervisor")})
    if parsed["lease"] == "present":
        return receipt("existing_lease", inventory=inventory)
    if any(parsed[k] != "present" for k in ("motor", "companion", "i2c", "video")):
        return receipt("incomplete_inventory", inventory=inventory)
    if inventory["native_app"] != 1 or inventory["supervisor"] != 1:
        return receipt("native_lifecycle_unverified", inventory=inventory)
    return receipt("ready_for_review", inventory=inventory)


def classify_ssh_error(stderr: str) -> str:
    value = stderr.lower()
    if "host key" in value or "remote host identification" in value:
        return "host_key_failure"
    if "no route to host" in value or "network is unreachable" in value:
        return "network_unreachable"
    if "could not resolve hostname" in value:
        return "name_resolution_failure"
    if "connection refused" in value:
        return "ssh_refused"
    if "permission denied" in value:
        return "authentication_failure"
    if "timed out" in value:
        return "timeout"
    return "ssh_failure"


def probe(alias: str, expected_identity: str, *, runner=subprocess.run):
    """Probe one explicitly supplied SSH alias using already trusted keys.

    Never scans a subnet, changes trust, restarts an app, or commands a motor.
    Results are categorical and omit stderr, identity and SSH configuration.
    """
    if not SAFE_HOST.fullmatch(alias) or not SAFE_HOST.fullmatch(expected_identity):
        raise ValueError("Use a plain SSH alias and expected hostname")
    args = ["ssh", "-T", "-o", "BatchMode=yes", "-o",
            "StrictHostKeyChecking=yes", "-o", "ConnectTimeout=5",
            "-o", "ServerAliveInterval=3", "-o", "ServerAliveCountMax=2",
            alias, "sh -s -- " + expected_identity]
    try:
        result = runner(args, input=SURVEY, text=True, capture_output=True, timeout=20)
    except subprocess.TimeoutExpired:
        return receipt("timeout")
    except FileNotFoundError:
        return receipt("ssh_missing")
    except OSError:
        return receipt("local_transport_failure")
    if result.returncode:
        return receipt(classify_ssh_error(result.stderr))
    return parse_survey(result.stdout)


def qualify_pan(*, counter_completed: bool, optical_witness: bool,
                before_restart: bool, restored: bool) -> str:
    """Evidence gate, not a motion command or automated image detector.

    optical_witness means independently validated physical displacement,
    not merely a changed frame. Capture must precede any possible rehome.
    """
    if not restored:
        return "restoration_unverified"
    if not counter_completed:
        return "counter_unverified"
    if not optical_witness or not before_restart:
        return "physical_movement_unattested"
    return "physical_movement_attested"
