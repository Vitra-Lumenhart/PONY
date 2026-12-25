"""Manage Little Wonder from a laptop using an existing trusted SSH login."""
import argparse
from pathlib import Path
import re
import shlex
import subprocess
import tarfile
import tempfile

UNIT = "pony-little-wonder.service"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", help="SSH alias or user@host")
    parser.add_argument("action", choices=["install", "status", "stop", "start"])
    parser.add_argument("--python", default="python3", help="Python path on the Pi")
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.@-]*", args.host):
        parser.error("Use an SSH alias or user@host")
    ssh = ["ssh", "-T", "-oBatchMode=yes", "-oStrictHostKeyChecking=yes",
           "-oForwardAgent=no", "-oConnectTimeout=8", args.host]
    commands = {
        "status": f"systemctl --user status {UNIT} --no-pager",
        "stop": f"systemctl --user disable --now {UNIT}",
        "start": f"systemctl --user enable --now {UNIT}",
    }
    if args.action != "install":
        return subprocess.call(ssh + [commands[args.action]], stdin=subprocess.DEVNULL)
    if not re.fullmatch(r"python3|/[A-Za-z0-9_./-]+/python3", args.python):
        parser.error("Use the absolute path to the Pi's python3")
    setup = ""
    if args.python != "python3":
        setup = "export PATH=" + shlex.quote(args.python.rsplit("/", 1)[0]) + ':$PATH; '
        setup = "test -x " + args.python + "; " + setup
    remote = ("set -eu; umask 077; d=$(mktemp -d); "
              "trap 'rm -rf -- \"$d\"' EXIT; tar -xzf - -C \"$d\"; "
              'cd "$d"; ' + setup + "bash install.sh")
    with tempfile.TemporaryFile() as payload:
        with tarfile.open(fileobj=payload, mode="w:gz") as archive:
            for name in ("install.sh", "yaw.py"):
                archive.add(Path(__file__).parent / "robot" / name, arcname=name)
        payload.seek(0)
        return subprocess.call(ssh + [remote], stdin=payload)


if __name__ == "__main__":
    raise SystemExit(main())
