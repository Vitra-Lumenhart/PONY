#!/usr/bin/env python3
"""R043: retire addx_app on the dedicated B chassis; no automatic flash erase."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess as sp
import tempfile
import time

CAM = "cloarks-728ba0"
APP = "/system/bin/addx_app"
APP_SHA = "8a3b1dfb37bdd458dc2d090ee8ea0947386d79585fbf21eaa2402326a858b09a"
MOD_MD5 = "134e9dcdf7ac6fc1a67938a06aec0199"
SSH = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
       "-o", "ConnectTimeout=5", "-o", "ServerAliveInterval=3",
       "-o", "ServerAliveCountMax=3", CAM]
IDENTITY = 'test "$(hostname)" = ' + CAM + ' && test "$(id -u)" = 0'

def remote(cmd, timeout=25, data=None):
    return sp.run(SSH+[IDENTITY+" || exit 91\n"+cmd], input=data, capture_output=True,
                  timeout=timeout, check=True).stdout

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def save_remote(cmd, path, expected=None):
    with path.open("xb") as f:
        os.chmod(path, 0o600)
        sp.run(SSH+[IDENTITY+" || exit 91\n"+cmd], stdout=f, timeout=180, check=True)
        f.flush()
        os.fsync(f.fileno())
    size=path.stat().st_size
    if expected is not None and size!=expected:
        raise RuntimeError(f"{path.name}: expected {expected} bytes, received {size}")
    return {"bytes":size,"sha256":digest(path)}

def mtd_parts(table):
    parts=[]
    for line in table.splitlines():
        m=re.fullmatch(r'mtd(\d+):\s+([0-9a-fA-F]+)\s+[0-9a-fA-F]+\s+"[^"]+"',line.strip())
        if m:
            idx,size=int(m[1]),int(m[2],16)
            if size<=0 or size>256*1024*1024:
                raise ValueError("unexpected flash partition size")
            parts.append((idx,size))
    if not parts or len({i for i,_ in parts})!=len(parts):
        raise ValueError("no unique MTD layout")
    return parts

def backing_mount(table,path):
    candidates=[]
    for line in table.splitlines():
        fields=line.split()
        if len(fields)<4:continue
        dev,mp,fs,options=fields[:4]
        if mp=="/" or path==mp or path.startswith(mp.rstrip("/")+"/"):
            candidates.append((mp,dev,fs,options.split(",")))
    if not candidates:raise ValueError("no backing mount")
    return max(candidates,key=lambda x:len(x[0]))

INVENTORY = r'''set -eu
echo "=== IDENTITY ==="; hostname; uname -a; cat /proc/uptime
echo "=== FLASH ==="; cat /proc/mtd; cat /proc/mounts
echo "=== PLATFORM ==="; cat /proc/cmdline; cat /proc/modules
echo "=== DEVICES ==="; ls -l /dev/mtd* /dev/video* /dev/venc* /dev/isp* /dev/motor /dev/ms32006_dc /dev/i2c* 2>/dev/null || :
echo "=== PROCESSES ==="; ps
echo "=== BOOT SCRIPTS ==="
for F in /etc/inittab /etc/init.d/rcS /system/bin/system.sh /tmp/sdcard/debug.sh; do
  if [ -f "$F" ]; then echo "--- $F ---"; cat "$F"; fi
done
echo "=== LIBRARIES ==="
for D in /lib /system/lib /system/usr/lib /usr/lib /system/bin; do
  if [ -d "$D" ]; then echo "--- $D ---"; ls -l "$D"; fi
done
echo "=== VIDEO CLASS ==="
ls -l /sys/class/video4linux 2>/dev/null || :
echo "=== MEMORY ==="; cat /proc/meminfo
'''

RETIRE = r'''set -eu
test ! -e /run/vitra-ptz.lock
grep -q ' /run tmpfs ' /proc/mounts
A=/system/bin/addx_app
M=$(md5sum "$A"); test "${M%% *}" = 0b273b8416bd3382937aa2a974cd62c1
M=$(md5sum /lib/ak_modules/ms32006.ko); test "${M%% *}" = 134e9dcdf7ac6fc1a67938a06aec0199
# Keep the existing SD card boot path; prevent DCIM writes.
D=/tmp/sdcard/DCIM
if [ -d "$D" ]; then
  if ! grep -q " $D " /proc/mounts; then mount -o bind "$D" "$D"; fi
  mount -o remount,bind,ro "$D" "$D"
  OK=0
  while read -r SRC MP FS OPT REST; do
    [ "$MP" = "$D" ] || continue
    case ",$OPT," in *,ro,*) OK=1;; *) OK=0;; esac
  done < /proc/mounts
  test "$OK" = 1
  echo DCIM_READ_ONLY_PASS
fi
# No executable remains reachable through the native launch path.
# Unlink only on a verified writable filesystem; immutable images need rebuilding.
if [ "$RETIRE_MODE" = unlink ]; then
  rm "$A"
  test ! -e "$A"
  echo NATIVE_EXEC_PATH_UNLINKED
else
  S=/run/pony-r043
  mkdir -m 700 "$S"
  : > "$S/forbidden"
  chmod 000 "$S/forbidden"
  mount -o bind "$S/forbidden" "$A"
  test ! -x "$A"
  echo NATIVE_EXEC_PATH_MASKED
fi
pids() {
  for P in /proc/[0-9]*; do
    [ -r "$P/comm" ] || continue
    N=$(cat "$P/comm" 2>/dev/null) || continue
    [ "$N" = addx_app ] || continue
    echo "${P##*/}"
  done
}
for P in $(pids); do kill -TERM "$P" 2>/dev/null || :; done
sleep 2
for P in $(pids); do kill -KILL "$P" 2>/dev/null || :; done
sleep 1
test -z "$(pids)"
echo NATIVE_PROCESS_ABSENT
# Do not touch supervisor/watchdog, bootloader, or SD SSH launcher.
ps
'''

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--retire",action="store_true",help="after private full backup, block the vendor launch path and stop its process")
    p.add_argument("--backup-root",type=Path,default=Path.home()/"vitra/optics/R043_PRIVATE")
    a=p.parse_args()
    os.umask(0o077)
    a.backup_root.mkdir(parents=True,exist_ok=True)
    dest=Path(tempfile.mkdtemp(prefix="chassis-B-",dir=a.backup_root))
    print("PRIVATE_RECOVERY_DIRECTORY",dest,flush=True)
    status={"schema":"pony.cloarks.retire.v1","camera":"B","native_process":"unverified",
            "persistent_removal":"not_attempted","replacement_video":"unqualified",
            "automatic_retry":False}
    try:
        # Fresh identity check for every SSH invocation, including backup reads.
        inventory=remote(INVENTORY)
        (dest/"inventory.txt").write_bytes(inventory)
        mounts=remote("cat /proc/mounts").decode()
        mtd=remote("cat /proc/mtd").decode()
        mp,dev,fs,opts=backing_mount(mounts,APP)
        status["app_backing"]={"mount":mp,"device":dev,"filesystem":fs,"options":opts}
        print("APP_BACKING",json.dumps(status["app_backing"]),flush=True)
        manifest={"native_app":save_remote("cat "+APP,dest/"addx_app")}
        if manifest["native_app"]["sha256"]!=APP_SHA:
            raise RuntimeError("firmware hash differs; no mutation")
        if a.retire:
            for idx,size in mtd_parts(mtd):
                print(f"BACKUP mtd{idx} ({size} bytes)",flush=True)
                manifest[f"mtd{idx}"]=save_remote(
                    f'if [ -c /dev/mtd{idx} ]; then cat /dev/mtd{idx}; else cat /dev/mtdblock{idx}; fi',
                    dest/f"mtd{idx}.bin",size)
        (dest/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n")
        status["backup_verified"]="full_mtd_and_app" if a.retire else "app_only"
        if a.retire:
            print("RETIRING B ONLY; reference A remains untouched",flush=True)
            status["native_process"]="retirement_attempted_unverified"
            # Avoid confusing an overlay whiteout with erasure of the underlying image.
            mode="unlink" if "rw" in opts and fs in {"jffs2","ubifs","ext2","ext3","ext4"} else "mask"
            if remote("cat /proc/mounts").decode()!=mounts:
                raise RuntimeError("mount table changed during backup; inspect before retirement")
            rho=remote("RETIRE_MODE="+mode+"\n"+RETIRE,timeout=35)
            (dest/"retire.txt").write_bytes(rho)
            print(rho.decode(errors="replace"),flush=True)
            # Independent login and fresh check; watchdog may reboot later.
            time.sleep(4)
            receipt=remote(r'''set -eu
test ! -x /system/bin/addx_app
for P in /proc/[0-9]*; do
  [ -r "$P/comm" ] || continue
  N=$(cat "$P/comm" 2>/dev/null) || continue
  test "$N" != addx_app
done
cat /proc/uptime
echo RUNTIME_RETIREMENT_VERIFIED
ls -l /dev/video* /dev/venc* /dev/motor 2>/dev/null || :
''')
            print(receipt.decode(errors="replace"),flush=True)
            status["native_process"]="absent_at_verification"
            status["persistent_removal"]="filesystem_unlink_verified_not_secure_erasure" if mode=="unlink" else "pending_firmware_rebuild"
            status["camera_video"]="native_stream_expected_offline"
            status["next_action"]="Qualify independent sensor/ISP/encoder program; rebuild boot image without vendor binary if still present. Do not reboot into stock."
        else:
            status["next_action"]="Run with --retire to back up flash and stop vendor program."
    except (OSError, ValueError, RuntimeError, sp.SubprocessError) as e:
        status["error_type"]=type(e).__name__
        status["error"]=str(e)
        if isinstance(e,sp.CalledProcessError):
            # Preserve remote diagnostics locally, without uploading device details.
            (dest/"failed_stdout.txt").write_bytes(e.stdout or b"")
            (dest/"failed_stderr.txt").write_bytes(e.stderr or b"")
        status["next_action"]="Inspect local private receipt and SSH liveness; do not retry automatically."
    finally:
        (dest/"status.json").write_text(json.dumps(status,indent=2)+"\n")
        print(json.dumps(status,indent=2),flush=True)
    return 1 if "error" in status else 0

if __name__=="__main__":
    raise SystemExit(main())
