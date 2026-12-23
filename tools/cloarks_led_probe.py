#!/usr/bin/env python3
"""R039: independent, seeded LED observations; never requires a triad."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import statistics
import sys
import time
import urllib.parse
import urllib.request

W,H=2304,1296

def seed(value):
    try:
        camera,label,color,x,y=value.split(":")
        x,y=int(x),int(y)
        if camera in ("A","B") and label and color in ("red","amber","green") and 0<=x<W and 0<=y<H:
            return camera,label,color,x,y
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("use A:label:red:2250:752 (native pixels)")

def fit(port,camera,x,y,radius):
    q=urllib.parse.urlencode(dict(x=x,y=y,r=radius))
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
    with opener.open(f"http://127.0.0.1:{port}/fit/{camera}?{q}",timeout=15) as f:
        return json.loads(f.read(524288))

def evaluate(samples,color,x,y,radius):
    found=[]
    last=-1
    for f in samples:
        try:
            seq=f["seq"]
            if not (f["native_width"]==W and f["native_height"]==H
                    and isinstance(seq,int) and seq>last and 0<=f["age_s"]<=2):
                continue
            last=seq
            p=next((p for p in f["peaks"] if p["color"]==color),None)
            if p is not None and math.hypot(p["x"]-x,p["y"]-y)<=radius:
                found.append((seq,p))
        except (KeyError,TypeError,ValueError):
            continue
    # Three separate decoded frames; max pairwise displacement, not just adjacent.
    xy=[(p["x"],p["y"]) for _,p in found]
    spread=max((math.dist(a,b) for a in xy for b in xy),default=0.)
    stable=len(found)>=3 and spread<=15
    return dict(status="repeatable_color_candidate" if stable else "unconfirmed",
                distinct_hits=len(found), sequences=[s for s,_ in found],
                peak_spread_px=round(spread,2) if found else None,
                centroid_px=[round(statistics.median(v),2) for v in zip(*xy)] if xy else None,
                observations=[{k:p.get(k) for k in ("x","y","snr","r2","leakage","clipped_channel_fraction")}
                              for _,p in found],
                identity_verified=False)

def survey(port,seeds,radius):
    out=[]
    for cam,label,color,x,y in seeds:
        rows=[]
        failures=[]
        for i in range(3):
            print(f"{cam} {label} ({color}) sample {i+1}/3",file=sys.stderr,flush=True)
            try:
                rows.append(fit(port,cam,x,y,radius))
            except (OSError,ValueError,TypeError) as e:
                failures.append(type(e).__name__)
            time.sleep(.25)
        result=evaluate(rows,color,x,y,radius)
        result.update(camera=cam,label=label,color=color,seed_px=[x,y],errors=failures)
        out.append(result)
    return out

def selftest():
    def row(i,x):
        return dict(seq=i,age_s=.2,native_width=W,native_height=H,
                    peaks=[dict(color="green",x=x,y=100)])
    assert evaluate([row(1,100),row(2,101),row(3,99)],"green",100,100,90)["status"]=="repeatable_color_candidate"
    assert evaluate([row(1,100)]*3,"green",100,100,90)["status"]=="unconfirmed"
    assert evaluate([row(1,100),row(2,120),row(3,125)],"green",100,100,90)["status"]=="unconfirmed"
    assert evaluate([row(1,100),row(2,101),row(3,99)],"red",100,100,90)["distinct_hits"]==0
    print("R039 INDEPENDENT LED SELFTEST PASS")

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port",type=int,default=8772)
    p.add_argument("--radius",type=int,default=90)
    p.add_argument("--seed",action="append",type=seed,default=[])
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        selftest()
        return
    if not a.seed or not 90<=a.radius<=380 or not 1<=a.port<=65535:
        p.error("provide seed(s), valid port and radius 90..380")
    with ThreadPoolExecutor(max_workers=2) as pool:
        tasks=[pool.submit(survey,a.port,[s for s in a.seed if s[0]==cam],a.radius) for cam in ("A","B")]
        result=[r for t in tasks for r in t.result()]
    print(json.dumps(dict(schema="pony.cloarks.led_probe.v1",native_size=[W,H],
                          frames_saved=False,camera_writes=False,motor_command_sent=False,
                          manual_motor_control="independent_backend",observations=result),
                     indent=2,allow_nan=False))

if __name__=="__main__":
    main()
