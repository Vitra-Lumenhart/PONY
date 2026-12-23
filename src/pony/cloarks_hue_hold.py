"""Reversible brightness hold; no frame data and no camera commands."""
from __future__ import annotations

import math
import time


def near(a, b):
    return abs(float(a) - float(b)) <= 1


def plan_hold(hue, ids, eligible, brightness, *, target=100):
    if type(target) not in (int, float) or not math.isfinite(target) or not 1 <= target <= 100:
        raise ValueError("invalid target")
    plan = []
    for rid in sorted(ids):
        original = hue.light(rid)
        reason = eligible(original)
        if reason:
            continue
        base = brightness(original)
        if not math.isfinite(base) or not 0 <= base <= 100:
            raise ValueError("invalid baseline")
        if target - base <= 1:
            continue
        plan.append({"id": rid, "name": original.get("metadata", {}).get("name", "unnamed"),
                     "baseline": base, "target": target, "state": "planned"})
    return plan


def execute_hold(hue, plan, eligible, brightness, observe, journal, *, sleep=time.sleep):
    """Journal before dispatch. Never repeat a failed PUT blindly.

    Restoration is attempted for every dispatched light, even if a write's
    acknowledgement failed. If its state differs from baseline and our
    requested target, do not overwrite an ambiguous/intervening change.
    """
    attempted = []
    failure = None
    journal_failed = False
    observation = None
    try:
        journal(plan)
        for item in plan:
            current = hue.light(item["id"])
            if eligible(current) or not near(brightness(current), item["baseline"]):
                raise RuntimeError("baseline_changed")
            item["state"] = "attempted"
            attempted.append(item)
            journal(plan)
            hue.dim(item["id"], item["target"])
            sleep(1)
            current = hue.light(item["id"])
            if eligible(current) or not near(brightness(current), item["target"]):
                raise RuntimeError("target_unverified")
            item["state"] = "target_verified"
            journal(plan)
        sleep(3)
        observation = observe()
    except BaseException as exc:
        failure = type(exc).__name__
    finally:
        for item in reversed(attempted):
            try:
                current = hue.light(item["id"])
                if eligible(current):
                    item["state"] = "restore_ambiguous"
                elif near(brightness(current), item["baseline"]):
                    item["state"] = "restored"
                elif near(brightness(current), item["target"]):
                    hue.dim(item["id"], item["baseline"])
                    sleep(1)
                    current = hue.light(item["id"])
                    item["state"] = ("restored" if not eligible(current) and
                                     near(brightness(current), item["baseline"])
                                     else "restore_unverified")
                else:
                    item["state"] = "restore_ambiguous"
            except BaseException:
                item["state"] = "restore_unverified"
            try:
                journal(plan)
            except OSError:
                journal_failed = True
    restored = all(item["state"] == "restored" for item in attempted)
    return {"status": "restoration_unverified" if not restored else
            ("hold_interrupted" if failure or journal_failed else "hold_restored"),
            "failure_class": failure, "journal_update_failed": journal_failed,
            "attempted_count": len(attempted), "restoration_verified": restored,
            "observation": observation, "automatic_retry": False,
            "frames_saved": False, "camera_writes": False}
