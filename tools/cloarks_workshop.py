#!/usr/bin/env python3
"""Opt-in R041 workshop stills, paired native LED maps and private ZIP."""
import argparse
import ast
import base64
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import hashlib
import json
import os
from pathlib import Path
import re
import urllib.request
import zipfile

# Local server only. Exactly one native still per request. This explicit
# endpoint is installed solely into a workshop copy on the operator host.
ENDPOINT='''
if u.path in ("/workshop/A","/workshop/B"):
    f=FEEDS[u.path[-1]]
    with f.fitlock:
        frame,_,seq,age=f.get()
        if frame is None or age>2:return self.send(503,"application/json",b'{"code":"stale_frame"}')
        arrival=time.monotonic()-age
        do_fit=urllib.parse.parse_qs(u.query).get("fit",["1"])[0]!="0"
        out=r040_map(frame,do_fit)
        png=io.BytesIO()
        Image.fromarray(frame).save(png,format="PNG")
    import base64
    out.update(camera=u.path[-1],source_run=R040_SOURCE_RUN,seq=seq,
               age_at_capture_s=age,arrival_monotonic_s=arrival,
               native_png_b64=base64.b64encode(png.getvalue()).decode("ascii"),
               capture_kind="explicit_workshop_still")
    return self.send(200,"application/json",json.dumps(out,allow_nan=False).encode())
'''

def patch(source):
    if "def r040_map(" not in source:
        from cloarks_led_map import patch as patch_r040
        source=patch_r040(source)
    anchor="        u=urllib.parse.urlparse(self.path)"
    if source.count(anchor)!=1 or '"/workshop/A"' in source:
        raise ValueError("expected R035 or R040 server without workshop endpoint")
    out=source.replace(anchor,anchor+"\n"+"\n".join("        "+l for l in ENDPOINT.strip().splitlines()),1)
    ast.parse(out)
    return out

def sha(b):return hashlib.sha256(b).hexdigest()
def dump(path,obj):
    with path.open("x") as f:json.dump(obj,f,indent=2,allow_nan=False);f.write("\n")
def fetch(port,cam,coarse):
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(f"http://127.0.0.1:{port}/workshop/{cam}?fit={int(not coarse)}",timeout=180) as r:
        raw=r.read(32_000_001)
    if len(raw)>32_000_000:raise ValueError("oversize workshop receipt")
    a=json.loads(raw)
    if a["schema"]!="pony.cloarks.ledmap.v1" or a["camera"]!=cam or a["capture_kind"]!="explicit_workshop_still":
        raise ValueError("wrong workshop response")
    png=base64.b64decode(a.pop("native_png_b64"),validate=True)
    if png[:8]!=b"\x89PNG\r\n\x1a\n" or png[12:16]!=b"IHDR":raise ValueError("invalid PNG")
    if (int.from_bytes(png[16:20],"big"),int.from_bytes(png[20:24],"big"))!=(a["native_width"],a["native_height"]):
        raise ValueError("image/LED map dimensions differ")
    return a,png

def capture(root,phase,port,cams,count,coarse):
    folder=root/phase
    folder.mkdir(mode=0o700,parents=False,exist_ok=False)
    def take(cam):
        entries=[];last=None
        for i in range(count):
            print(f"{phase}: camera {cam} still {i+1}/{count}",flush=True)
            try:
                a,png=fetch(port,cam,coarse)
                key=(a["source_run"],a["seq"])
                if key==last:raise ValueError("duplicate frame")
                last=key
                stem=f"{cam}_{i+1:02d}"
                a["workshop_png"]=stem+".png";a["workshop_png_sha256"]=sha(png)
                a["frames_saved"]=True # saved on Gram by this explicit command
                with (folder/(stem+".png")).open("xb") as f:f.write(png)
                dump(folder/(stem+".json"),a)
                entries.append(dict(camera=cam,seq=a["seq"],map=stem+".json",image=stem+".png",status="captured"))
            except (OSError,ValueError,KeyError) as e:
                entries.append(dict(camera=cam,status="capture_failed",code=type(e).__name__))
        return entries
    with ThreadPoolExecutor(max_workers=2) as pool:
        items=[x for e in pool.map(take,cams) for x in e]
    dump(folder/"receipt.json",dict(schema="pony.workshop.phase.v1",phase=phase,items=items,
         timestamp_utc=datetime.now(timezone.utc).isoformat(),camera_writes=False))
    print(json.dumps(items,indent=2))
    return all(i["status"]=="captured" for i in items)

def bundle(root,output,motion_log=None):
    if output.exists() or root.resolve() in output.resolve().parents:raise ValueError("choose unused ZIP outside workshop directory")
    phases=[]
    for p in sorted(root.iterdir()):
        if not p.is_dir() or p.is_symlink() or not (p/"receipt.json").is_file():continue
        r=json.loads((p/"receipt.json").read_text())
        phases.append(r)
    if not phases:raise ValueError("no workshop captures")
    files=[]
    for r in phases:
        phase=r["phase"]
        if not re.fullmatch(r"[A-Za-z0-9_-]+",phase):raise ValueError("invalid phase name")
        folder=root/phase
        files.append((f"{phase}/receipt.json",(folder/"receipt.json").read_bytes()))
        for i in r["items"]:
            if i["status"]!="captured":continue
            for k in ("map","image"):
                name=i[k]
                if Path(name).name!=name:raise ValueError("invalid entry path")
                f=folder/name
                if f.is_symlink():raise ValueError("unexpected symlink")
                b=f.read_bytes()
                files.append((f"{phase}/{name}",b))
            m=json.loads((folder/i["map"]).read_text())
            if sha((folder/i["image"]).read_bytes())!=m["workshop_png_sha256"]:raise ValueError("still hash mismatch")
    if motion_log:
        files.append(("motion_receipt.txt",motion_log.read_bytes()))
    manifest=dict(schema="pony.cloarks.workshop.v1",created_utc=datetime.now(timezone.utc).isoformat(),
                  phases=[r["phase"] for r in phases],
                  captures=sum(i["status"]=="captured" for r in phases for i in r["items"]),
                  motion_evidence="operator_supplied_unverified" if motion_log else "absent",
                  world_registration="unqualified",private_workshop=True,
                  sha256={name:sha(b) for name,b in files})
    if not manifest["captures"]:raise ValueError("no successful stills")
    with zipfile.ZipFile(output,"x",compression=zipfile.ZIP_DEFLATED,compresslevel=4) as z:
        for name,b in files:z.writestr(name,b)
        z.writestr("manifest.json",json.dumps(manifest,indent=2))
    with zipfile.ZipFile(output) as z:
        if z.testzip() is not None:raise ValueError("ZIP CRC failed")
        for name,h in manifest["sha256"].items():
            if sha(z.read(name))!=h:raise ValueError("ZIP SHA256 check failed")
    print(json.dumps(manifest,indent=2));print(output)

def main():
    os.umask(0o077)
    p=argparse.ArgumentParser(description=__doc__);s=p.add_subparsers(dest="mode",required=True)
    a=s.add_parser("patch");a.add_argument("source",type=Path);a.add_argument("output",type=Path)
    c=s.add_parser("capture");c.add_argument("--root",type=Path,required=True);c.add_argument("--phase",required=True)
    c.add_argument("--port",type=int,default=8772);c.add_argument("--camera",choices=["A","B","both"],default="both")
    c.add_argument("--count",type=int,default=1);c.add_argument("--coarse",action="store_true")
    b=s.add_parser("bundle");b.add_argument("--root",type=Path,required=True);b.add_argument("--output",type=Path,required=True)
    b.add_argument("--motion-log",type=Path)
    q=p.parse_args()
    if q.mode=="patch":
        with q.output.open("x") as f:f.write(patch(q.source.read_text()))
        print(q.output)
    elif q.mode=="capture":
        if not re.fullmatch(r"[A-Za-z0-9_-]+",q.phase) or not 1<=q.count<=6 or not 1<=q.port<=65535:p.error("invalid phase, count or port")
        q.root.mkdir(mode=0o700,parents=True,exist_ok=True)
        if q.root.is_symlink() or q.root.stat().st_mode&0o077:p.error("workshop directory must be private (chmod 700)")
        if not capture(q.root,q.phase,q.port,("A","B") if q.camera=="both" else (q.camera,),q.count,q.coarse):raise SystemExit(1)
    else:
        bundle(q.root,q.output,q.motion_log)
if __name__=="__main__":main()
