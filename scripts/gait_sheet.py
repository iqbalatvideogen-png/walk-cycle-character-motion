#!/usr/bin/env python3
"""gait_sheet.py - turn a named gait into numbers an animator can key.

Prints an exposure sheet (frame numbers of contact / down / passing / up for both
feet), ground speed, background scroll per frame and a foot-slide budget, for a
chosen frame rate and character size. The gait table matches
references/walk-variations.md and templates/walk-lab.html.

Examples
  python3 gait_sheet.py --list
  python3 gait_sheet.py natural --fps 24 --leg-px 300
  python3 gait_sheet.py sneak --fps 30 --leg-px 220 --distance-px 1400
  python3 gait_sheet.py jog --fps 24 --json > jog.json
  python3 gait_sheet.py custom --cadence 1.6 --stride 0.5 --duty 0.6
"""
from __future__ import annotations

import argparse
import json
import math
import sys

# cadence steps/s, stride (leg lengths per step), bounce (leg lengths), duty (stance fraction),
# lean deg, arm swing deg, head bob (leg lengths), lift (leg lengths), foot roll (heel/push deg)
GAITS = {
    "natural":    dict(cadence=1.90, stride=0.70, bounce=0.035, duty=0.62, lean=3,  swing=22, head_bob=0.030, lift=0.12, heel=18, push=28),
    "brisk":      dict(cadence=2.25, stride=0.80, bounce=0.040, duty=0.62, lean=6,  swing=30, head_bob=0.035, lift=0.14, heel=18, push=28),
    "cinematic":  dict(cadence=1.30, stride=0.66, bounce=0.022, duty=0.64, lean=1,  swing=14, head_bob=0.018, lift=0.10, heel=18, push=28),
    "bouncy":     dict(cadence=2.00, stride=0.66, bounce=0.120, duty=0.62, lean=0,  swing=42, head_bob=0.110, lift=0.24, heel=26, push=40),
    "strut":      dict(cadence=1.80, stride=0.74, bounce=0.060, duty=0.62, lean=-7, swing=36, head_bob=0.055, lift=0.16, heel=18, push=28),
    "sneak":      dict(cadence=1.15, stride=0.55, bounce=0.050, duty=0.66, lean=20, swing=0,  head_bob=0.040, lift=0.30, heel=0,  push=10),
    "trudge":     dict(cadence=1.20, stride=0.56, bounce=0.060, duty=0.65, lean=12, swing=8,  head_bob=0.060, lift=0.055, heel=8, push=16),
    "shuffle":    dict(cadence=1.40, stride=0.30, bounce=0.012, duty=0.70, lean=8,  swing=4,  head_bob=0.010, lift=0.022, heel=3, push=6),
    "skip":       dict(cadence=2.50, stride=0.72, bounce=0.160, duty=0.56, lean=2,  swing=58, head_bob=0.150, lift=0.36, heel=14, push=36),
    "confident":  dict(cadence=1.80, stride=0.86, bounce=0.030, duty=0.62, lean=-2, swing=28, head_bob=0.025, lift=0.13, heel=18, push=28),
    "elderly":    dict(cadence=1.50, stride=0.38, bounce=0.014, duty=0.68, lean=14, swing=8,  head_bob=0.012, lift=0.05, heel=6,  push=10),
    "childrun":   dict(cadence=3.40, stride=0.80, bounce=0.090, duty=0.40, lean=8,  swing=50, head_bob=0.080, lift=0.34, heel=10, push=34),
    "jog":        dict(cadence=2.70, stride=0.86, bounce=0.060, duty=0.42, lean=7,  swing=34, head_bob=0.050, lift=0.30, heel=10, push=32),
    "sprint":     dict(cadence=3.60, stride=1.45, bounce=0.050, duty=0.30, lean=17, swing=70, head_bob=0.040, lift=0.50, heel=4,  push=44),
    "march":      dict(cadence=2.00, stride=0.72, bounce=0.020, duty=0.62, lean=0,  swing=40, head_bob=0.015, lift=0.20, heel=20, push=22),
    "robe":       dict(cadence=1.60, stride=0.45, bounce=0.020, duty=0.66, lean=2,  swing=12, head_bob=0.015, lift=0.07, heel=10, push=16),
    "armour":     dict(cadence=1.50, stride=0.55, bounce=0.045, duty=0.66, lean=4,  swing=14, head_bob=0.040, lift=0.09, heel=10, push=18),
}


def key_frames(cadence: float, duty: float, fps: float) -> list[tuple[str, float]]:
    """Return (label, frame) pairs for one full cycle (two steps)."""
    cycle = 2.0 / cadence  # seconds
    run = duty < 0.5
    keys = []
    for foot, off in (("L", 0.0), ("R", 0.5)):
        if run:
            names = [("contact", 0.0), ("down (mid-stance)", duty / 2), ("push-off", duty), ("flight / up", duty + (0.5 - duty) / 2)]
        else:
            names = [("contact", 0.0), ("down", 0.06), ("passing", 0.25), ("up", 0.37)]
        for n, ph in names:
            keys.append((f"{foot} {n}", (off + ph) * cycle * fps))
    keys.sort(key=lambda k: k[1])
    return keys


def sheet(name: str, g: dict, fps: float, leg_px: float, distance_px: float | None) -> dict:
    cadence, stride = g["cadence"], g["stride"]
    speed_leg = stride * cadence                 # leg lengths per second
    speed_px = speed_leg * leg_px
    step_frames = fps / cadence
    out = {
        "gait": name, "fps": fps, "leg_px": leg_px, **g,
        "frames_per_step": round(step_frames, 2),
        "frames_per_cycle": round(2 * step_frames, 2),
        "speed_leg_per_s": round(speed_leg, 3),
        "speed_m_per_s_if_leg_0.9m": round(speed_leg * 0.9, 2),
        "ground_scroll_px_per_frame": round(speed_px / fps, 2),
        "step_length_px": round(stride * leg_px, 1),
        "hip_bob_px": round(g["bounce"] * leg_px, 1),
        "foot_lift_px": round(g["lift"] * leg_px, 1),
        "foot_slide_budget_px": round(max(1.0, 0.004 * leg_px), 1),
        "phase": "run (flight phase)" if g["duty"] < 0.5 else "walk (double support)",
        "keys": [{"pose": k, "frame": round(f, 1)} for k, f in key_frames(cadence, g["duty"], fps)],
    }
    if distance_px:
        secs = distance_px / speed_px if speed_px > 0 else float("inf")
        out["crossing"] = {"distance_px": distance_px, "seconds": round(secs, 2), "steps": round(secs * cadence, 1)}
    whole = 2 * step_frames
    if abs(whole - round(whole)) > 0.15:
        out["note"] = (f"cycle = {whole:.2f} frames, not a whole number: drive the cycle from time "
                       f"(phase = t * cadence / 2) or round cadence to {2 * fps / round(whole):.3f} steps/s for a looping cycle")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("gait", nargs="?", help="gait id (see --list) or 'custom'")
    ap.add_argument("--list", action="store_true", help="list gait ids and exit")
    ap.add_argument("--fps", type=float, default=24.0)
    ap.add_argument("--leg-px", type=float, default=300.0, help="hip-to-ankle length on screen in pixels")
    ap.add_argument("--distance-px", type=float, default=None, help="how far the character must travel on screen")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    for k in ("cadence", "stride", "bounce", "duty", "lean", "swing", "lift"):
        ap.add_argument(f"--{k}", type=float, default=None, help=f"override {k}")
    a = ap.parse_args()
    if a.list or not a.gait:
        for k, g in GAITS.items():
            print(f"{k:11s} cadence {g['cadence']:.2f}/s  stride {g['stride']:.2f}  duty {g['duty']:.2f}")
        return 0
    if a.gait == "custom":
        g = dict(GAITS["natural"])
    elif a.gait in GAITS:
        g = dict(GAITS[a.gait])
    else:
        print(f"unknown gait '{a.gait}'. Use --list.", file=sys.stderr)
        return 1
    for k in ("cadence", "stride", "bounce", "duty", "lean", "swing", "lift"):
        v = getattr(a, k)
        if v is not None:
            g[k] = v
    if g["cadence"] <= 0:
        print("cadence must be > 0", file=sys.stderr)
        return 1
    s = sheet(a.gait, g, a.fps, a.leg_px, a.distance_px)
    if a.json:
        print(json.dumps(s, indent=2))
        return 0
    print(f"Gait: {a.gait}  ({s['phase']})  at {a.fps:g} fps, leg = {a.leg_px:g} px")
    print(f"  cadence {g['cadence']:.2f} steps/s -> {s['frames_per_step']} frames/step, {s['frames_per_cycle']} frames/cycle")
    print(f"  step length {s['step_length_px']} px, ground scroll {s['ground_scroll_px_per_frame']} px/frame")
    print(f"  hip bob {s['hip_bob_px']} px, foot lift {s['foot_lift_px']} px, lean {g['lean']} deg, arms +/-{g['swing']} deg")
    print(f"  foot-slide budget: planted foot may drift <= {s['foot_slide_budget_px']} px/frame")
    if "crossing" in s:
        c = s["crossing"]
        print(f"  crossing {c['distance_px']:g} px takes {c['seconds']} s ({c['steps']} steps)")
    print("  key poses (frame numbers within one cycle):")
    for k in s["keys"]:
        print(f"    {k['frame']:7.1f}  {k['pose']}")
    if "note" in s:
        print("  note:", s["note"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
