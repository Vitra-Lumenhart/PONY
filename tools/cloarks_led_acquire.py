#!/usr/bin/env python3
"""R038: read-only native-frame LED reacquisition through R007J/R035."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import math
import time
import urllib.parse
import urllib.request

W, H = 2304, 1296
COLORS = ("red", "amber", "green")
R = 380


def grid():
    return [(x, y) for y in (216, 648, 1080)
            for x in (288, 864, 1440, 2016)]


def peaks(sample):
    out = {}
    for p in sample.get("peaks", []):
        try:
            c, x, y = p["color"], float(p["x"]), float(p["y"])
            if c in COLORS and 0 <= x < W and 0 <= y < H:
                out[c] = p
        except (KeyError, TypeError, ValueError):
            continue
    return out


def valid(s):
    return (s.get("native_width") == W and s.get("native_height") == H
            and isinstance(s.get("seq"), int)
            and isinstance(s.get("age_s"), (int, float))
            and 0 <= s["age_s"] <= 2)


def repeatable(a, b, tol=15):
    if not valid(a) or not valid(b) or b["seq"] <= a["seq"]:
        return False
    pa, pb = peaks(a), peaks(b)
    return tuple(sorted(pa)) == tuple(sorted(pb)) and bool(pa) and all(
        math.hypot(pa[c]["x"]-pb[c]["x"], pa[c]["y"]-pb[c]["y"]) <= tol
        for c in pa)


def complete(s):
    return (valid(s) and s.get("state") == "TRIAD CANDIDATE"
            and s.get("noncollinear") is True and set(peaks(s)) == set(COLORS))


def brief(s):
    return {c: {k: p.get(k) for k in ("x", "y", "snr", "r2",
            "fwhm_major_px", "leakage", "clipped_channel_fraction", "quality")}
            for c, p in peaks(s).items()}


def acquire(fetch, seed, full_scan=True, budget=100):
    deadline = time.monotonic()+budget
    rois = [seed] if seed else []
    if full_scan:
        rois += sorted(grid(), key=lambda p: math.dist(seed, p)) if seed else grid()
    candidates, errors = [], []
    attempts = 0
    samples = 0
    stable = []
    for roi in dict.fromkeys(rois):
        if time.monotonic() >= deadline:
            break
        attempts += 1
        try:
            s = fetch(*roi)
            if not valid(s):
                errors.append({"roi": roi, "code": "stale_or_incompatible_frame"})
                continue
            samples += 1
            if peaks(s):
                candidates.append((roi, s))
            if not complete(s):
                continue
            seqs = [s["seq"]]
            prev = s
            for _ in range(2):
                if time.monotonic() >= deadline:
                    break
                time.sleep(.25)
                q = fetch(*roi)
                if not complete(q) or not repeatable(prev, q):
                    break
                seqs.append(q["seq"])
                prev = q
            if len(seqs) == 3 and repeatable(s, prev):
                stable.append((roi, prev, seqs))
                # A seed is a search prior only. A repeatable candidate does
                # not prove physical identity or rule out other hypotheses.
                break
        except (OSError, ValueError, TypeError, KeyError) as exc:
            errors.append({"roi": roi, "code": type(exc).__name__})
    out = dict(schema="pony.cloarks.led_acquire.v1", native_size=[W,H],
               frames_saved=False, camera_writes=False, automatic_tracking_authorized=False,
               motor_command_sent=False, manual_motor_control="independent_backend",
               identity_verified=False, blender_registration="unqualified",
               attempted_rois=attempts, valid_samples=samples, errors=errors,
               stable_sequences=[], observations={}, optical_error_px=None,
               automatic_retry=False)
    if stable:
        roi, s, seqs = stable[0]
        p = peaks(s)
        cx = sum(p[c]["x"] for c in COLORS)/3
        cy = sum(p[c]["y"] for c in COLORS)/3
        out.update(status="repeatable_triad_candidate", roi=roi,
                   sequence=s["seq"], stable_sequences=seqs,
                   observations=brief(s), centroid_px=[round(cx,2),round(cy,2)],
                   optical_error_px=[round(cx-W/2,2),round(cy-H/2,2)],
                   shape=s.get("shape"), distances_px=s.get("distances_px"),
                   next_action="Match LED identities against the PiDog model; measure the signed motor-to-image response before any closed-loop correction.")
    elif candidates:
        # Prefer the operator's prior if it contains any peaks. Other tiles
        # may contain unrelated lamps; never combine peaks from different frames.
        roi,s = max(candidates, key=lambda t: (len(peaks(t[1])),
                       t[0]==seed, float(t[1].get("score") or 0)))
        out.update(status="partial_or_unstable", roi=roi, sequence=s["seq"],
                   observations=brief(s),
                   candidate_rois=[{"roi": r, "seq": f["seq"], "colors": list(peaks(f))}
                                   for r,f in candidates],
                   next_action="Keep scene fixed; inspect reported ROI in /triad. Check visibility/occlusion and color response; do not derive autonomous steering from a partial fit; manual motor commands remain independent.")
    else:
        out.update(status="no_candidate" if samples else "source_unavailable",
                   next_action="Check /triad and /stream/A or B for fresh native frames; use visible fixed illumination and inspect field of view.")
    return out


def fetcher(port, camera):
    # Proxy bypass prevents sending camera requests outside localhost.
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    def fetch(x,y):
        query = urllib.parse.urlencode(dict(x=x,y=y,r=R))
        with opener.open(f"http://127.0.0.1:{port}/fit/{camera}?{query}",timeout=15) as f:
            return json.loads(f.read(512*1024))
    return fetch


def selftest():
    def sample(seq, shift=0, n=3):
        return dict(native_width=W,native_height=H,seq=seq,age_s=.1,
                    state="TRIAD CANDIDATE",noncollinear=True,
                    peaks=[dict(color=c,x=100+i*30+shift,y=200+(i==1)*20)
                           for i,c in enumerate(COLORS[:n])])
    a,b=sample(1),sample(2,2)
    assert complete(a) and repeatable(a,b)
    assert not repeatable(a,sample(1)) and not repeatable(a,sample(3,40))
    assert not complete(sample(1,n=2))
    seq=iter([a,b,sample(3,3)])
    out=acquire(lambda *_:next(seq),(100,200),False)
    assert out["status"]=="repeatable_triad_candidate"
    assert not out["identity_verified"] and not out["automatic_tracking_authorized"]
    assert out["optical_error_px"] is not None
    out=acquire(lambda *_:sample(1,n=1),(100,200),False)
    assert out["status"]=="partial_or_unstable" and out["optical_error_px"] is None
    out=acquire(lambda *_:{"state":"STALE"},(100,200),False)
    assert out["status"]=="source_unavailable"
    assert all(any(abs(x-i)<=R and abs(y-j)<=R for i,j in grid())
               for x in range(0,W,31) for y in range(0,H,31))
    print("R038 LED ACQUISITION SELFTEST PASS")


def xy(s):
    try:
        x,y=map(int,s.split(","))
        if 0<=x<W and 0<=y<H:
            return x,y
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("expected native x,y within 2304x1296")


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--port",type=int,default=8772)
    p.add_argument("--a",type=xy,help="optional camera A native pixel search prior")
    p.add_argument("--b",type=xy,help="optional camera B native pixel search prior")
    p.add_argument("--seed-only",action="store_true")
    p.add_argument("--budget",type=int,default=100)
    p.add_argument("--self-test",action="store_true")
    args=p.parse_args()
    if args.self_test:
        selftest()
        return
    if not (1<=args.port<=65535 and 5<=args.budget<=300):
        p.error("invalid port or budget (5–300 seconds)")
    if args.seed_only and not (args.a and args.b):
        p.error("--seed-only requires both priors")
    with ThreadPoolExecutor(max_workers=2) as pool:
        tasks={k:pool.submit(acquire,fetcher(args.port,k),s,
                             not args.seed_only,args.budget)
               for k,s in (("A",args.a),("B",args.b))}
        print(json.dumps({k:t.result() for k,t in tasks.items()},indent=2,allow_nan=False))


if __name__=="__main__":
    main()
