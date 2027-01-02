"""R035 read-only, numeric-only stream stability gate.

Measurements are supplied by the decoder, not a rendered preview. Never
opens a camera, writes a setting, saves frames or claims a cause of a light
change. Diagnostic thresholds are provisional, not sensor calibration.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from statistics import median

SCHEMA = "pony.cloarks.stream_stability.v1"
MAX_SAMPLES = 600


@dataclass(frozen=True)
class FrameStats:
    arrival_s: float       # host monotonic clock, same clock domain as now_s
    luma_median: float     # decoded 8-bit Y, 0–255
    dark_fraction: float   # fraction of pixels Y <= 5
    bright_fraction: float # fraction of pixels Y >= 250
    chroma_fraction: float # fraction max(R,G,B)-min(R,G,B) >= 20
    source_seq: int | None = None  # actual decoder frame sequence; not poll count

    @classmethod
    def from_mapping(cls, row):
        if not isinstance(row, dict):
            raise ValueError("expected a frame statistics object")
        required = {"arrival_s", "luma_median", "dark_fraction",
                    "bright_fraction", "chroma_fraction"}
        if not required <= row.keys() or not row.keys() <= required | {"source_seq"}:
            raise ValueError("unexpected or missing frame statistics fields")
        item = cls(**row)
        item.validate()
        return item

    def validate(self):
        for value, lo, hi in (
            (self.arrival_s, 0, math.inf), (self.luma_median, 0, 255),
            (self.dark_fraction, 0, 1), (self.bright_fraction, 0, 1),
            (self.chroma_fraction, 0, 1),
        ):
            if (type(value) not in (int, float) or not math.isfinite(value)
                    or not lo <= value <= hi):
                raise ValueError("invalid frame statistics value or units")
        if self.dark_fraction + self.bright_fraction > 1.000001:
            raise ValueError("disjoint clipping fractions exceed unity")
        if self.source_seq is not None and (type(self.source_seq) is not int
                or self.source_seq < 0):
            raise ValueError("invalid decoder sequence")


def _reversals(values, threshold):
    """Count significant reversals, ignoring small fluctuations."""
    if not values:
        return 0
    anchor, direction, reversals = values[0], 0, 0
    for value in values[1:]:
        if value >= anchor + threshold:
            if direction == -1:
                reversals += 1
            direction, anchor = 1, value
        elif value <= anchor - threshold:
            if direction == 1:
                reversals += 1
            direction, anchor = -1, value
        elif direction > 0:
            anchor = max(anchor, value)
        elif direction < 0:
            anchor = min(anchor, value)
    return reversals


def audit_stream(samples, *, now_s, stale_after_s=2.0):
    """Inspect one explicit stream window; return no raw frames or identities.

    A stale arrival is evidence about local delivery, not proof of a sensor
    fault. Frame sequence checks require actual decoder progress information.
    No source acquisition timestamp is inferred from arrival time.
    """
    if (type(now_s) not in (int, float) or not math.isfinite(now_s)
            or now_s < 0 or type(stale_after_s) not in (int, float)
            or not math.isfinite(stale_after_s) or stale_after_s <= 0):
        raise ValueError("invalid timing parameters")
    rows = []
    for sample in samples:
        if len(rows) >= MAX_SAMPLES:
            raise ValueError("sample window exceeds maximum")
        row = sample if isinstance(sample, FrameStats) else FrameStats.from_mapping(sample)
        row.validate()
        rows.append(row)
    flags = []
    actions = []
    def flag(code, action):
        flags.append(code)
        actions.append(action)

    if len(rows) < 5:
        flag("insufficient_samples", "Acquire a bounded, current sample window before calibration.")
    if rows and rows[-1].arrival_s - rows[0].arrival_s < 5:
        flag("short_observation_window", "Observe at least five seconds with scene and lamps held fixed; longer windows may be needed for slow oscillations.")
    if not rows:
        flag("no_frames", "Check the existing decoder and stream endpoint; do not blindly restart the camera.")
    if any(row.arrival_s > now_s for row in rows) or any(
            b.arrival_s < a.arrival_s for a, b in zip(rows, rows[1:])):
        flag("timestamp_invalid", "Use ordered arrivals and now from the same monotonic host clock.")
    age = max(0.0, now_s - rows[-1].arrival_s) if rows else None
    gaps = [b.arrival_s - a.arrival_s for a, b in zip(rows, rows[1:])]
    if age is not None and age > stale_after_s:
        flag("stale_delivery", "Check decoder delivery and bounded queue ages; acquire fresh frames.")
    if any(gap > stale_after_s for gap in gaps):
        flag("delivery_gap", "Check stream continuity; measure decoder production separately from preview refresh.")

    known_seq = bool(rows) and all(r.source_seq is not None for r in rows)
    if not known_seq:
        flag("decoder_progress_unverified", "Provide the actual decoder sequence when available; do not use poll sequence as proof.")
    elif any(b.source_seq <= a.source_seq for a, b in zip(rows, rows[1:])):
        flag("decoder_sequence_not_advancing", "Investigate repeat/reset in decoder epoch; do not treat stale images as current observations.")

    luma = [r.luma_median for r in rows]
    chroma = [r.chroma_fraction for r in rows]
    exp_reversals = _reversals(luma, 45)
    color_reversals = _reversals(chroma, .12)
    if exp_reversals >= 2:
        flag("exposure_like_oscillation", "Hold scene and lamps fixed; inspect native exposure, gain and day/night state. Image variation alone does not establish cause.")
    elif luma and max(luma) - min(luma) >= 45:
        flag("exposure_like_transition", "Allow settling and observe a fresh fixed-scene window before calibration.")
    if color_reversals >= 2:
        flag("color_like_oscillation", "Hold scene and lamps fixed; inspect native day/night, IR-cut, white balance and AWB readback without writing settings.")
    elif chroma and max(chroma) - min(chroma) >= .12:
        flag("color_like_transition", "Allow color or mode settling and observe a new fixed-scene window.")
    if rows and max(r.dark_fraction for r in rows) >= .20:
        flag("dark_clipping_observed", "Inspect decoded luma histogram; distinguish genuine dark scene from underexposure.")
    if rows and max(r.bright_fraction for r in rows) >= .20:
        flag("bright_clipping_observed", "Inspect decoded luma histogram; distinguish genuine bright regions from overexposure.")
    # Each flag bars qualification; no inference of physical mode or exposure.
    # This tool never has authority to change camera or lighting settings.
    return {
        "schema": SCHEMA,
        "status": "stable_candidate" if not flags else "hold_calibration",
        "diagnoses": flags,
        "next_actions": actions,
        "frame_count": len(rows),
        "window_s": round(rows[-1].arrival_s - rows[0].arrival_s, 6) if rows else None,
        "latest_arrival_age_s": round(age, 6) if age is not None else None,
        "max_delivery_gap_s": round(max(gaps), 6) if gaps else None,
        "median_luma": round(median(luma), 3) if rows else None,
        "median_chroma_fraction": round(median(chroma), 4) if rows else None,
        "max_dark_fraction": max((r.dark_fraction for r in rows), default=None),
        "max_bright_fraction": max((r.bright_fraction for r in rows), default=None),
        "exposure_reversals": exp_reversals,
        "color_reversals": color_reversals,
        "decoder_progress": "reported" if known_seq else "unverified",
        "acquisition_freshness": "unverified",
        "native_isp_state": "unverified",
        "calibration_authorized": False,
        "actuation_authorized": False,
        "automatic_retry": False,
        "camera_writes": False,
        "frames_saved": False,
    }
