# Procedural walk rig: how walk-lab.html works

Use this when porting the gait generator to another engine (Canvas2D scene, SVG, Three.js, Manim, a game engine).

## Pipeline per frame (pure function of t)

1. **Parameters at t.** Each gait segment has a parameter set; at a segment boundary parameters blend with smoothstep over 0.7 s.
2. **Phase and distance.** Precompute at setup with a fixed step (1/240 s): `phase += cadence/2 * dt`, `dist += stride * cadence * scale * dt`. Sample by linear interpolation. Both come from the same integral, so feet never slide during blends of cadence, and the result is deterministic.
3. **Spacing accent.** Warp the step phase `s` (0..1 within a step): `s' = s - hold * sin(2 pi s) / (2 pi)`. Positive `hold` lingers near contact.
4. **Feet.** Each foot has its own phase `u` (left = phase, right = phase + 0.5).
   - Stance (`u < duty`): the planted point moves from `+stride*duty` to `-stride*duty` relative to the hip, which equals body speed exactly. Heel-strike pitch decays over the first 14 % of stance (pivot on the heel); push-off pitch grows over the last 38 % (pivot on the toe).
   - Swing: the ankle moves from the end-of-stance pose to the next contact pose with smoothstep in x and a lift curve that peaks at 50 % of swing (earlier for runs, plus a heel-kick term).
5. **Hip height.** `base = leg * knee + ankleH`, plus `bounce * cos(4 pi (phase - peak))` where `peak = duty/2` for walks (mid-stance) and `duty/2 + 0.25` for runs (mid-flight). Then lower the hip so every planted foot is within 99.5 % reach. This is what makes the down pose emerge naturally at double support.
6. **Legs.** 2-bone IK from hip to ankle, bend sign +1 (knee forward when facing +x).
7. **Torso, neck, head.** Torso pitch = lean plus a small counter-pitch from vertical velocity. Head sampled with a lagged bob (headLag 0.04 cycle) for overlap.
8. **Arms.** Shoulder swing `swing * cos(2 pi (phase + side*0.5 + 0.5 - armLag))`, opposite to the same-side leg. Forward FK from swing and elbow bend gives a hand target; special modes (sneak) blend to a fixed target; 2-bone IK with bend sign -1 (elbow back) solves the arm.
9. **Secondary.** The scarf samples the bob at increasing lags per segment.
10. **Events.** A footstep event is emitted each time a foot's phase crosses an integer (contact).

## IK in 12 lines

```js
function ik(root, target, l1, l2, bend) {
  const dx = target.x - root.x, dy = target.y - root.y;
  const d = Math.hypot(dx, dy) || 1e-6;
  const dc = Math.min(Math.max(d, Math.abs(l1 - l2) + 1e-4), (l1 + l2) * 0.9995);
  const ux = dx / d, uy = dy / d;
  const a = Math.acos(Math.min(1, Math.max(-1, (l1*l1 + dc*dc - l2*l2) / (2*l1*dc)))) * bend;
  const c = Math.cos(a), s = Math.sin(a);
  return {
    mid: { x: root.x + (ux*c - uy*s) * l1, y: root.y + (ux*s + uy*c) * l1 },
    end: { x: root.x + ux * dc, y: root.y + uy * dc }
  };
}
```

Coordinates are y-up (ground y = 0). Convert to screen at draw time.

## Porting notes

- **Three.js**: solve IK in the character's sagittal plane, then rotate bones with quaternions; keep the bend axis fixed per limb. Use the same phase table.
- **SVG / Lottie export**: sample the rig at every frame and write path keyframes; do not rely on tweening between contacts.
- **Manim**: wrap `pose(t)` in an `always_redraw` using `ValueTracker` time.
- **Walking across the frame instead of a tracking camera**: add `dist * U` to every x and leave the ground still. Feet stay locked either way.

## Self-checks to add in code

- Bone length error < 0.5 % every frame (assert).
- Planted foot world-x drift < 0.004 leg per frame.
- Knee x relative to hip-ankle line always on the forward side.
- Hip y never above the reach of any planted foot.
