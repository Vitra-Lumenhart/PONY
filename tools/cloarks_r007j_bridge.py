#!/usr/bin/env python3
"""Add numeric native-frame telemetry to a local R007J copy, or audit it.

No camera sessions are opened by this tool. Patch refuses unknown source
layout and existing output files; raw source remains on the development host.
"""
from __future__ import annotations

import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import sys
import time
import urllib.request
import urllib.error

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pony.cloarks_stream import FrameStats, audit_stream

ANCHOR = re.compile(r"(?m)^([ \t]*)u=urllib\.parse\.urlparse\(self\.path\)[ \t]*$")
ENDPOINT = '''if u.path in ("/stream/A","/stream/B"):
    frame,_,seq,age=FEEDS[u.path[-1]].get()
    if frame is None or age>=2:
        return self.send(503,"application/json",b'{"code":"stale_or_missing_frame"}')
    arrival=time.monotonic()-age
    rgb=frame[64::8,::8,:].astype(np.float32)
    if not rgb.size:
        return self.send(503,"application/json",b'{"code":"invalid_frame_shape"}')
    y=rgb[:,:,0]*.2126+rgb[:,:,1]*.7152+rgb[:,:,2]*.0722
    result={"arrival_s":arrival,"source_seq":int(seq),
            "luma_median":float(np.median(y)),
            "dark_fraction":float(np.mean(y<=5)),
            "bright_fraction":float(np.mean(y>=250)),
            "chroma_fraction":float(np.mean(np.ptp(rgb,axis=2)>=20))}
    return self.send(200,"application/json",json.dumps(result,allow_nan=False).encode())
'''


def patch_source(source: str) -> str:
    tree = ast.parse(source)
    handlers = [n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Handler"]
    if (len(handlers) != 1 or '"/stream/A"' in source or '"/light/A"' not in source
            or "np.frombuffer" not in source or "time.monotonic()-self.when" not in source):
        raise ValueError("unsupported_source_layout")
    matches = list(ANCHOR.finditer(source))
    if len(matches) != 1:
        raise ValueError("unsupported_source_layout")
    m = matches[0]
    indent = m.group(1)
    if not any(isinstance(n, ast.FunctionDef) and n.name == "do_GET"
               and n.lineno < source.count("\n", 0, m.start()) + 1 <= n.end_lineno
               for n in handlers[0].body):
        raise ValueError("unsupported_source_layout")
    result = source[:m.end()] + "\n" + "\n".join(indent + line for line in ENDPOINT.splitlines()) + source[m.end():]
    ast.parse(result)
    return result


def sample_camera(key: str, port: int, duration: float) -> dict:
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    url = f"http://127.0.0.1:{port}/stream/{key}"
    rows = []
    failures = duplicates = 0
    until = time.monotonic() + duration
    while time.monotonic() < until:
        started = time.monotonic()
        try:
            with opener.open(url, timeout=1.5) as response:
                raw = response.read(8193)
            if len(raw) > 8192:
                raise ValueError("oversized receipt")
            row = FrameStats.from_mapping(json.loads(raw))
            if rows and row.source_seq == rows[-1].source_seq:
                duplicates += 1
            else:
                rows.append(row)
        except (OSError, urllib.error.URLError, ValueError, TypeError, KeyError, RecursionError):
            failures += 1
        time.sleep(max(0, min(until - time.monotonic(), .5 - (time.monotonic() - started))))
    result = audit_stream(rows, now_s=time.monotonic())
    result["poll_failures"] = failures
    result["duplicate_polls"] = duplicates
    if failures:
        result["status"] = "hold_calibration"
        result["diagnoses"].append("telemetry_poll_failed")
        result["next_actions"].append("Check the local reader and stale-frame rejection before a fresh baseline.")
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    subs = p.add_subparsers(dest="mode", required=True)
    patch = subs.add_parser("patch")
    patch.add_argument("source", type=Path)
    patch.add_argument("output", type=Path)
    audit = subs.add_parser("audit")
    audit.add_argument("--port", type=int, default=8772)
    audit.add_argument("--seconds", type=float, default=30)
    a = p.parse_args()
    if a.mode == "patch":
        try:
            result = patch_source(a.source.read_text())
            with a.output.open("x") as f:
                f.write(result)
        except (OSError, ValueError, SyntaxError):
            print(json.dumps({"status":"patch_blocked","code":"source_missing_unsupported_or_output_exists",
                              "next_action":"Verify the unmodified R007J source and choose an unused output file.",
                              "camera_writes":False}))
            return 1
        print(json.dumps({"status":"patch_ready","camera_writes":False,"frames_saved":False}))
        return 0
    if not 1 <= a.port <= 65535 or not 5 <= a.seconds <= 120:
        p.error("Use a valid port and an observation window from 5 to 120 seconds")
    with ThreadPoolExecutor(max_workers=2) as workers:
        tasks = {key: workers.submit(sample_camera, key, a.port, a.seconds) for key in ("A","B")}
        result = {key: task.result() for key, task in tasks.items()}
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    return 0 if all(r["status"] == "stable_candidate" for r in result.values()) else 1

if __name__ == "__main__":
    raise SystemExit(main())

