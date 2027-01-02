#!/usr/bin/env python3
"""R042: use owner-supplied reviewed R028J lease + proven R033K4 ARM binary.
Exactly one positive 192-step slow pan; independent of LEDs.
"""
import argparse
import ast
import hashlib
from pathlib import Path
import queue
import re
import subprocess as sp
import threading
import time
import uuid

LEASE_SHA="7c57ba210e25743a564eeaca874a8fdd34a5cfce3ad3d210d1be75bbf47f0a79"
BIN_SHA="cd416b879352baf68d2eec84c581503df7471878fcd8beddb83a96d7ff63d099"
APP_MD5="0b273b8416bd3382937aa2a974cd62c1"
MOD_MD5="134e9dcdf7ac6fc1a67938a06aec0199"

def sha(b):return hashlib.sha256(b).hexdigest()

def extract(path):
    found=[ast.literal_eval(n.value) for n in ast.parse(path.read_text()).body
           if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="LEASE" for t in n.targets)]
    if len(found)!=1 or not isinstance(found[0],str) or sha(found[0].strip().encode())!=LEASE_SHA:
        raise ValueError("reviewed lease hash differs; do not improvise a hardware handoff")
    return found[0]

def render(lease,stage,tag):
    vals={"LAB":stage,"TAG":tag,"ALLOW":"1","BIN":"drive","APP_MD5":APP_MD5,"MOD_MD5":MOD_MD5}
    if set(re.findall(r"@([A-Z_0-9]+)@",lease))!=set(vals):raise ValueError("lease placeholders differ")
    for k,v in vals.items():lease=lease.replace("@"+k+"@",v)
    return lease.encode()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--camera",required=True,choices=["cloarks-72508e","cloarks-728ba0"])
    p.add_argument("--lease-source",type=Path,required=True)
    p.add_argument("--backend",type=Path,required=True)
    a=p.parse_args()
    lease=extract(a.lease_source);binary=a.backend.read_bytes()
    if sha(binary)!=BIN_SHA:raise ValueError("unexpected ARM backend hash")
    ssh=["ssh","-T","-o","BatchMode=yes","-o","StrictHostKeyChecking=yes","-o","ConnectTimeout=5",
         "-o","ServerAliveInterval=3","-o","ServerAliveCountMax=3",a.camera]
    def remote(code,data=None,timeout=20):
        return sp.run(ssh+[code],input=data,stdout=sp.PIPE,stderr=sp.STDOUT,timeout=timeout,check=True).stdout
    identity=remote("hostname").decode().strip()
    if identity!=a.camera:raise ValueError("camera hostname mismatch")
    # Ensure original firmware hashes before any storage/lease action.
    expected=f"{APP_MD5} {MOD_MD5}"
    identity=remote("set -eu; A=$(md5sum /system/bin/addx_app); M=$(md5sum /lib/ak_modules/ms32006.ko); echo \"${A%% *} ${M%% *}\"").decode().strip()
    if identity!=expected:raise ValueError("camera firmware differs from verified R033K4")
    tag=uuid.uuid4().hex[:16];stage="/run/vitra-r042-stage-"+tag
    payload=render(lease,stage,tag)
    md5=hashlib.md5(binary).hexdigest()
    print("R042 CAMERA",a.camera,"COMMAND +192 slow native axis B",flush=True)
    # Protect only DCIM, preserve existing files and the parent SD mount.
    # An existing unrelated lease is never removed.
    prep=f'''set -eu
test ! -e /run/vitra-ptz.lock
grep -q ' /run tmpfs ' /proc/mounts
D=/tmp/sdcard/DCIM
test -d "$D"
if ! grep -q " $D " /proc/mounts; then mount -o bind "$D" "$D"; fi
mount -o remount,bind,ro "$D" "$D"
OK=0
while read -r SRC MP FS OPT REST; do
  [ "$MP" = "$D" ] || continue
  case ",$OPT," in *,ro,*) OK=1;; *) OK=0;; esac
done < /proc/mounts
test "$OK" = 1
echo DCIM_READ_ONLY_PASS
mkdir -m 700 {stage}
'''
    staged=False
    proc=None;sent=complete=restored=False;lines=[]
    try:
        print(remote(prep).decode(),end="",flush=True);staged=True
        remote(f"umask 077; cat > {stage}/drive",binary)
        remote(f"umask 077; cat > {stage}/lease.sh",payload)
        remote(f"set -eu; D=$(md5sum {stage}/drive); test \"${{D%% *}}\" = {md5}; sh -n {stage}/lease.sh")
        proc=sp.Popen(ssh+[f"sh {stage}/lease.sh"],stdin=sp.PIPE,stdout=sp.PIPE,stderr=sp.STDOUT,
                      text=True,bufsize=1)
        q=queue.Queue()
        def read():
            for ln in proc.stdout:q.put(ln)
            q.put(None)
        threading.Thread(target=read,daemon=True).start()
        deadline=time.monotonic()+60
        while time.monotonic()<deadline:
            try:ln=q.get(timeout=1)
            except queue.Empty:continue
            if ln is None:break
            print(ln,end="",flush=True);lines.append(ln)
            if "READY MANUAL MOTOR CONTROL" in ln and not sent:
                print("=== PAN IN 3 SECONDS; WATCH CAMERA ===",flush=True)
                time.sleep(3);proc.stdin.write("W\n");proc.stdin.flush();sent=True
            if "TEST_COMPLETE" in ln and sent and not complete:
                complete=True;print("=== 5 SECOND OBSERVATION HOLD ===",flush=True);time.sleep(5)
                proc.stdin.write("q\n");proc.stdin.flush()
                proc.stdin.close()
            if "HANDOFF RELEASED; native device paths restored" in ln:restored=True
        if proc.poll() is None:
            if not proc.stdin.closed:proc.stdin.close()
            try:proc.wait(timeout=20)
            except sp.TimeoutExpired:raise RuntimeError("lease completion unverified; inspect device before any new command")
        rc=proc.wait()
        print("COMMAND_SENT",sent,"COUNTER_COMPLETE",complete,"PATHS_RESTORED",restored,"SSH_EXIT",rc,flush=True)
        if not (sent and complete and restored and rc==0):raise RuntimeError("motion or restoration incomplete; no retry")
    finally:
        if proc and proc.poll() is None and not proc.stdin.closed:proc.stdin.close()
        if staged:
            try:
                print(remote(f"if [ ! -e /run/vitra-ptz.lock ]; then rm -f {stage}/drive {stage}/lease.sh; rmdir {stage}; else echo STAGE_RETAINED_LEASE_PRESENT; fi").decode(),end="")
            except Exception:print("STAGE_CLEANUP_UNVERIFIED")
if __name__=="__main__":main()
