#!/usr/bin/env python3
"""Classify local diagnostic text without executing its contents."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pony.cloarks_recovery import diagnose_failure, recovery

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--phase", required=True, choices=("build", "recording_guard", "motion", "preflight"))
    p.add_argument("--code", help="Known status code; otherwise read a diagnostic on stdin")
    a = p.parse_args()
    if a.code is not None:
        result = recovery(a.code, phase=a.phase)
    else:
        diagnostic = sys.stdin.read(65537)
        result = (diagnose_failure(a.phase, diagnostic) if len(diagnostic) <= 65536
                  else recovery("unknown_failure", phase=a.phase))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if result["code"] == "unknown_failure" else 0

if __name__ == "__main__":
    raise SystemExit(main())
