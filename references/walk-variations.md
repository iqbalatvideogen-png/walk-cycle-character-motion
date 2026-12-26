# Walk variations: parameter table and notes

All lengths are in **leg lengths** (hip to ankle = 1.0), so the same numbers work for any character size. Multiply by the on-screen leg length in pixels to get pixel values. `scripts/gait_sheet.py` and `templates/walk-lab.html` use these values.

## Parameter definitions

| Parameter | Unit | Meaning |
|---|---|---|
| stride | leg lengths | distance between successive footfalls of opposite feet (one step) |
| cadence | steps/s | steps per second; a cycle is 2 steps; frames/step = fps / cadence |
| speed | leg/s | stride x cadence (derived; drives the ground scroll) |
| duty | fraction | share of the cycle each foot is planted; > 0.5 walk (double support), < 0.5 run (flight) |
| bounce | % leg | peak-to-centre vertical travel of the hip |
| lean | deg | torso pitch; + forward |
| arm swing | deg | shoulder swing each side of vertical |
| elbow | deg | resting elbow bend (0 straight, 90 right angle) |
| head bob | % leg | vertical head travel (usually 0.8-0.95 x hip bounce, delayed) |
| lift | % leg | swing-foot clearance at its highest |
| foot roll | deg | heel-strike toe-up angle / push-off heel-up angle |
| hold | -0.5..0.5 | spacing accent: + lingers at contact (heavy, strut), - snaps through (march, comedy) |
| head tilt | deg | + looks down |

## Master table

| Gait | Stride | Cadence | Speed | Duty | Bounce | Lean | Arm swing / elbow | Head bob | Lift | Foot roll heel/push | Hold | Head tilt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Natural walk | 0.70 | 1.90 | 1.33 | 0.62 | 3.5 % | 3 | 22 / 18 | 3.0 % | 12 % | 18 / 28 | 0 | 0 |
| Brisk walk | 0.80 | 2.25 | 1.80 | 0.62 | 4.0 % | 6 | 30 / 75 | 3.5 % | 14 % | 18 / 28 | 0 | 0 |
| Slow cinematic | 0.66 | 1.30 | 0.86 | 0.64 | 2.2 % | 1 | 14 / 10 | 1.8 % | 10 % | 18 / 28 | 0.25 | 0 |
| Cartoon bouncy | 0.66 | 2.00 | 1.32 | 0.62 | 12 % | 0 | 42 / 35 | 11 % | 24 % | 26 / 40 | 0 | 0 |
| Exaggerated strut | 0.74 | 1.80 | 1.33 | 0.62 | 6 % | -7 | 36 / 28 | 5.5 % | 16 % | 18 / 28 | 0.45 | -8 |
| Sneaky tiptoe | 0.55 | 1.15 | 0.63 | 0.66 | 5 % | 20 | hands at chest | 4 % | 30 % | 0 / 10 (toes) | 0.35 | -6 |
| Heavy, tired trudge | 0.56 | 1.20 | 0.67 | 0.65 | 6 % | 12 | 8 / 8 | 6 % | 5.5 % | 8 / 16 | 0.30 | 18 |
| Sad shuffle | 0.30 | 1.40 | 0.42 | 0.70 | 1.2 % | 8 | 4 / 6 | 1 % | 2.2 % | 3 / 6 | 0 | 28 |
| Happy skip | 0.72 | 2.50 | 1.80 | 0.56 | 16 % | 2 | 58 / 50 | 15 % | 36 % | 14 / 36 | 0 | 0 |
| Confident stride | 0.86 | 1.80 | 1.55 | 0.62 | 3 % | -2 | 28 / 14 | 2.5 % | 13 % | 18 / 28 | 0 | -3 |
| Elderly walk | 0.38 | 1.50 | 0.57 | 0.68 | 1.4 % | 14 | 8 / 28 | 1.2 % | 5 % | 6 / 10 | 0 | -4 (chin out) |
| Child run | 0.80 | 3.40 | 2.72 | 0.40 | 9 % | 8 | 50 / 75 | 8 % | 34 % | 10 / 34 | 0 | 0 |
| Jog | 0.86 | 2.70 | 2.32 | 0.42 | 6 % | 7 | 34 / 88 | 5 % | 30 % | 10 / 32 | 0 | 0 |
| Sprint | 1.45 | 3.60 | 5.22 | 0.30 | 5 % | 17 | 70 / 92 | 4 % | 50 % | 4 / 44 | 0 | -4 |
| March (period soldier) | 0.72 | 2.00 | 1.44 | 0.62 | 2 % | 0 | 40 / 0 | 1.5 % | 20 % | 20 / 22 | -0.35 | -2 |
| Robe / long dress | 0.45 | 1.60 | 0.72 | 0.66 | 2 % | 2 | 12 / 30 | 1.5 % | 7 % | 10 / 16 | 0.1 | 0 |
| Armour (plate) | 0.55 | 1.50 | 0.83 | 0.66 | 4.5 % | 4 | 14 / 25 | 4 % | 9 % | 10 / 18 | 0.3 | 0 |

The comedic double-take walk uses natural values, then the stop described below.

Real-world anchors (rounded, for sanity checks only): adult natural walking cadence is roughly 1.7-2.0 steps/s; a march at 120 steps per minute is 2.0 steps/s; sprinters exceed 4 steps/s. Treat stylised values as performance choices, not measurements.

## Per-gait notes

**Natural walk.** The control. Every other gait is a deviation from it; compare side by side in the lab.

**Brisk walk.** Raise cadence before stride (people hurry by stepping faster). Bent elbows (60-90 deg) shorten the arm pendulum so the arms pump. Forward lean 5-8 deg.

**Slow cinematic walk.** For hero entrances and dread. Low cadence but nearly natural stride, so it reads deliberate rather than weak. Accent hold on contact; small arm swing; level head (the camera often tracks it). Pair with a slow dolly or a low-angle hold.

**Cartoon bouncy walk.** The body rises well above passing and drops hard into down. Squash the torso 5-8 % at down and stretch 5 % at up if the rig allows. Loose wrists lag 2 frames.

**Exaggerated strut.** Lean back, chest out, chin up. Hold every contact 2-3 frames, then a quick passing. The shoulder on the planted-foot side rises. Head nods down slightly on each contact.

**Sneaky tiptoe.** Crouch (hip at 80 % of standing), heels never touch, knees lift high, toes placed carefully then weight rolls on. Long holds at the top of each step. Hands raised in front of the chest. Cartoon variant: pause on each up pose with the foot hovering.

**Heavy, tired trudge.** Weight falls into each contact (big down, short up). Feet barely clear the ground; add a scuff sound on passing. Arms hang and swing only from momentum. Head down, shoulders forward. Make every 4th step about 10 % shorter.

**Sad shuffle.** Very short steps, feet slide close to the ground, minimal bob, arms almost still, head hung. The emotion comes from missing energy; keep spacing even and slow.

**Happy skip.** A step-hop on each foot: step L, hop L, step R, hop R. The supporting foot leaves the ground on the hop while the free knee rises high. Arms pump high in opposition. Put the top of each hop on a musical beat.

**Confident stride.** Long stride at normal cadence, upright with a slight back lean, low bob (energy goes forward, not up), steady head, arms swing from the shoulder with a small elbow bend.

**Elderly walk.** Short steps, wider base, low foot clearance, forward lean with a curved upper back, chin pushed forward to keep the eyes level, small arm swing with bent elbows, long double support (duty 0.68+). Optional cane: it lands with the opposite foot, about 0.15 cycle before that foot's contact.

**Child run.** Big head (1.3-1.5x), short legs (body scale about 0.7), high cadence, arms flail wide and not strictly opposite, an occasional stumble step.

**Jog.** Short flight phase, elbows near 90 deg, hands loose, moderate heel recovery. Keep the rhythm even; a jog is a sustainable gait.

**Sprint.** Strong forward lean (15-20 deg, more at the start), high knee drive, heel toward the hip in recovery, arms drive hard. Contact lands under or slightly ahead of the hip, never far in front.

**March (period soldier).** 120 steps per minute, straight arms, legs straight at contact, firm strikes, snap into contact and hold. Arm height and leg style differ between armies and periods; for historical pieces check the specific drill and record the source in `research/ledger.md`. Groups step in sync; vary height and spacing slightly so it does not look copy-pasted.

**Robe / long dress.** Legs are hidden; animate the hem. The hem front kicks forward 2-3 frames after each contact, side folds swing with the hips, the hem drags behind on stops. Shorter stride, upright, hands clasped or holding the skirt. In code, drive the hem from the knee positions with a 0.05-0.08 cycle lag.

**Armour (plate).** Heavier contacts (bigger down, louder sound), wider stance, limited arm swing, slightly bent knees, delayed overlap on loose plates and plumes. Clank on every contact, lighter jingle on passing.

**Comedic double-take walk.** Walk past the thing (2-3 steps), glance at it without reacting (head turns 30 deg for 8 frames), continue 1-2 steps, freeze mid-stride (6-10 frames), anticipation squash (3-4 frames), snap the head back (2-3 frames, eyes wide), hold 12-18 frames. Optional: backpedal with a reversed walk at 1.5x cadence.

**Settle / stop.** Shorten the last step to about 60 % of stride, bring the trailing foot beside the leading foot, overshoot the hip forward 2-3 % of leg, then settle back over 6-10 frames. The lab's last segment blends stride to zero.

## Quadruped basics

| Gait | Footfall order | Duty | Notes |
|---|---|---|---|
| Walk | LH, LF, RH, RF | 0.6-0.75 | usually 3 feet down; head nods as each front foot lands |
| Trot | diagonal pairs together (LF+RH, then RF+LH) | about 0.5 | 2-beat, body level, little head nod |
| Canter | 3-beat: one hind, the diagonal pair, the leading front | about 0.4 | rocking-horse motion |
| Gallop | 4-beat with a flight phase | about 0.3 | spine flexes and extends strongly in dogs and cats |

The hind legs drive, the front legs catch, and the back is a spring between them. Offset front and hind pairs (about 0.25 cycle for a walk), let spine and tail overlap, and lock paw contacts exactly as for bipeds. For a stick-style animal, draw the spine as one line with two leg pairs, each pair two 2-bone IK legs, with the hind joint (hock) bending the opposite way to the front knee.

## Blending and transitions

- Change gait over at least one full cycle; blend parameters, never phase.
- Drive phase as the integral of cadence over time so a cadence change never jumps the pose.
- Start from rest: lean forward 2-4 deg for 4-6 frames, then a first step at 70 % stride.
- Turning: head first, shoulders 2-3 frames later, hips and feet on the next contact.
