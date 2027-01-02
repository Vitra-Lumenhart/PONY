#!/usr/bin/env python3
"""Reversible, brightness-only optical baseline using an existing local Hue helper."""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import runpy
import signal
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pony.cloarks_hue_hold import execute_hold, plan_hold
from cloarks_r007j_bridge import sample_camera


def measure(port, seconds, phase):
    print(f"=== {phase}: {seconds}s ===", flush=True)
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = {k: pool.submit(sample_camera, k, port, seconds) for k in ("A", "B")}
        result = {k: f.result() for k, f in futures.items()}
    print(json.dumps(result, indent=2, allow_nan=False), flush=True)
    return result


def valid_delivery(result):
    blocked = {"timestamp_invalid", "stale_delivery", "delivery_gap", "decoder_sequence_not_advancing",
               "decoder_progress_unverified", "insufficient_samples", "short_observation_window"}
    return all(r["frame_count"] >= 5 and r["poll_failures"] == 0
               and not blocked.intersection(r["diagnoses"]) for r in result.values())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--hue-source", type=Path, required=True, help="Trusted local lamp-census source")
    p.add_argument("--group", required=True)
    p.add_argument("--port", type=int, default=8772)
    p.add_argument("--seconds", type=int, default=30)
    a = p.parse_args()
    if not 10 <= a.seconds <= 120 or not 1 <= a.port <= 65535:
        p.error("Use a valid port and hold window of 10 to 120 seconds.")
    os.umask(0o077)
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    h = None
    try:
        local = runpy.run_path(str(a.hue_source))
        h = local["Hue"]()
        _, groups = local["group_inventory"](h)
        ids = local["select_group"](groups, a.group)
        if not ids:
            raise RuntimeError("group_unresolved")
        eligible = local["safe_light"]
        brightness = local["brightness"]
        plan = plan_hold(h, ids, eligible, brightness)
        print(json.dumps({"status":"planned", "eligible_brightening_count":len(plan),
                          "changes":[{k:v for k,v in r.items() if k!="id"} for r in plan],
                          "group":a.group, "frames_saved":False}, indent=2), flush=True)
        if not plan:
            print(json.dumps({"status":"no_brightness_headroom", "hue_writes":False,
                              "next_action":"Check fixed visible room illumination and native day/night diagnostics."}))
            return 1
        before = measure(a.port, 12, "BASELINE")
        if not valid_delivery(before):
            print(json.dumps({"status":"baseline_delivery_unverified","hue_writes":False}))
            return 1
        root = Path.home() / ".local/state/vitra/cloarks"
        root.mkdir(parents=True, exist_ok=True, mode=0o700)
        directory = Path(tempfile.mkdtemp(prefix="R036-hue-hold-", dir=root))
        path = directory / "brightness-restore.json"
        def journal(items):
            tmp = directory / "brightness-restore.tmp"
            tmp.write_text(json.dumps({"schema":"pony.cloarks.hue_hold.v1","lights":items}, indent=2))
            os.replace(tmp, path)
        print("NUMERIC_RESTORE_JOURNAL:", path, flush=True)
        result = execute_hold(h, plan, eligible, brightness,
                              lambda: measure(a.port, a.seconds, "BRIGHT_HOLD"),
                              journal)
        print(json.dumps({k:v for k,v in result.items() if k!="observation"}, indent=2), flush=True)
        if not result["restoration_verified"]:
            print("STOP: inspect local restoration journal; do not repeat the experiment.", flush=True)
            return 1
        if result["status"] != "hold_restored":
            return 1
        after = measure(a.port, 12, "RESTORED_BASELINE")
        summary = {}
        for key in ("A", "B"):
            summary[key] = {"before": before[key]["diagnoses"],
                            "bright_hold": result["observation"][key]["diagnoses"],
                            "restored": after[key]["diagnoses"]}
        print(json.dumps({"status":"hold_restored","summary":summary,
                          "calibration_authorized":False,"frames_saved":False}, indent=2))
        return 0
    except (Exception, KeyboardInterrupt) as exc:
        print(json.dumps({"status":"experiment_blocked","failure_class":type(exc).__name__,
                          "automatic_retry":False,"next_action":"Check the local journal and current Hue state before any repeat.",
                          "frames_saved":False}))
        return 1
    finally:
        if h is not None:
            h.close()

if __name__ == "__main__":
    raise SystemExit(main())
