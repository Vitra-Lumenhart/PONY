#!/usr/bin/env python3
"""Read one JSON object {now_s, samples} from stdin; output numeric audit only."""
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pony.cloarks_stream import SCHEMA, audit_stream

def main():
    try:
        text = sys.stdin.read(262145)
        if len(text) > 262144:
            raise ValueError("packet too large")
        packet = json.loads(text)
        if not isinstance(packet, dict) or set(packet) - {"now_s", "samples", "stale_after_s"}:
            raise ValueError("bad packet fields")
        if not isinstance(packet.get("samples"), list):
            raise ValueError("samples must be a list")
        receipt = audit_stream(packet["samples"], now_s=packet["now_s"],
                               stale_after_s=packet.get("stale_after_s", 2))
    except (KeyError, TypeError, ValueError, OverflowError, RecursionError):
        receipt = {
            "schema": SCHEMA, "status": "invalid_statistics",
            "diagnoses": ["invalid_statistics"],
            "next_actions": ["Provide only a bounded numeric frame-statistics packet."],
            "calibration_authorized": False, "actuation_authorized": False,
            "automatic_retry": False, "camera_writes": False, "frames_saved": False,
        }
    print(json.dumps(receipt, indent=2, sort_keys=True, allow_nan=False))
    return 0 if receipt["status"] == "stable_candidate" else 1

if __name__ == "__main__":
    raise SystemExit(main())
