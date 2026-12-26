---
name: walk-cycle-character-motion
description: "Animates believable character locomotion and acting for code-drawn and AI-generated video: walk cycles (contact, down, passing, up), weight shift, arcs, overlap and follow-through, timing in frames at 24/30 fps, and a parameter library of named gaits (natural, brisk, slow cinematic, cartoon bouncy, strut, sneaky tiptoe, tired trudge, sad shuffle, happy skip, confident stride, elderly, child run, jog, sprint, march, robe and armour gaits, quadruped basics). Also covers gestures and acting beats: anticipation, pointing, shrug, thinking, double takes, emotion-driven movement. Ships a procedural 2-bone IK stick-figure walk lab and a gait timing calculator. Use when the user says \"walk cycle\", \"make the stickman walk\", \"running animation\", \"the character slides / looks floaty\", \"sneaky walk\", \"sad walk\", \"double take\", \"gesture\", \"character acting\", \"IK legs\", or needs locomotion timing for any 2D/3D or AI-video character."
---

# Walk Cycle and Character Motion

Make characters move with weight. This skill turns a story beat ("she storms out", "he sneaks past the guard") into gait parameters, key poses with frame numbers, and procedural code or AI-video action text that keeps feet planted, bodies on arcs and emotion readable in silhouette.

## When to use

- A code-drawn character (stick figure, flat vector, puppet rig, Three.js mannequin) must walk, run, sneak, skip or stop.
- A walk looks wrong: feet slide, body floats, legs stretch, arms swing with the same-side leg, movement feels robotic.
- A shot needs acting: anticipation, a point, a shrug, a thinking pose, a reaction or double take.
- An AI video prompt needs locomotion described precisely enough that the model keeps steps planted.

## When not to use

- Designing the character's look, proportions and colour locks: use `character-design-consistency` first, then return here.
- Camera moves that follow the walker: `camera-direction-cinematics`.
- Writing the full shot list: `storyboard-shot-planning`.
- Style-specific stickman productions: `stickman-minimal-style`, `stickman-meme-shorts-style`, `stickman-survival-thriller-style`, `stickman-desktop-action-style`, `stickman-talking-host-style` (they call this skill for motion).
- Rendering mechanics (frame capture, FFmpeg): `deterministic-canvas-engine`.

## Inputs

Ask once, in one message, for what is missing:

1. The beat: who moves, from where to where, why, and in what mood (one sentence per action).
2. The rig: code-drawn (which engine) or AI video model. For code: limb lengths or the character spec from `character-design-consistency`.
3. Frame rate (24 or 30, default 30 for web video, 24 for film feel) and aspect(s).
4. On-screen size: leg length in pixels (hip to ankle) at the hero framing.
5. Duration available for the action, from `storyboard/shots.json` if it exists.

## Workflow

1. **Read the beat for intent.** Write one line: "<character> <gait> because <motivation>; feels <emotion>". Choose a gait from the library below. Mood drives the choice, not distance.
2. **Fit the gait to the shot.** Run `python3 scripts/gait_sheet.py <gait> --fps 30 --leg-px <px> --distance-px <px>`. It returns frames per step, key-pose frame numbers, ground scroll per frame, and how long a crossing takes. If the crossing does not fit the shot length, change cadence or stride by at most 15 %, or re-stage (shorter path, cut on action). Never speed-ramp a walk to fit.
3. **Block key poses.** Draw or code contact, down, passing and up for one step, then mirror for the other foot. Check silhouette at each key: the gait must read with the figure filled solid black.
   **Approval gate:** show a still strip of the 4 key poses (or `walk-lab.html?only=<gait>` frames) and ask: "Does this gait read as <emotion>?" Record the answer in `brief.md` under `## Decisions`.
4. **Animate procedurally or in-between.** For code rigs, drive phase from time (`phase = integral of cadence/2 dt`), place feet in world space, solve legs and arms with 2-bone IK, and lower the hip rather than stretch a leg. Template: `templates/walk-lab.html` (query `?only=<gait>`, `?seconds=<n>`); how it works and how to port it: `references/procedural-rig.md`.
5. **Layer secondary motion.** Head lags the hip bob by 0.03-0.05 cycle, arms lag legs by about 0.03 cycle, hair, scarf, tail or coat tails lag a further 0.05-0.08 cycle per segment.
6. **Add acting beats.** Insert anticipation, holds and takes from `references/acting-and-gestures.md`. Spot a footstep sound on every contact frame (`window.__scene.events`).
7. **Render a 3-5 s motion test** at final fps and the real on-screen size, in both aspects if both ship.
   **Approval gate:** the user approves the motion test before the move is used across the film.
8. **QA** with the checklist below, then hand the scene to the assembling style skill.

## Method

### The four key poses (one step = half a cycle)

| Key | Phase (walk) | Body | Legs | Arms |
|---|---|---|---|---|
| Contact | 0.00 | mid height, both feet touch | front heel strikes, toe up 15-25 deg; back toe pushing | widest swing, opposite to legs |
| Down | 0.06 | lowest point, weight lands | front knee bends to absorb; back foot leaves ground | arms start back past body |
| Passing | 0.25 | rising, over the planted foot | planted leg straight, swing foot passes it, lifted | arms pass the hips |
| Up | 0.37 | highest point | planted heel peels, push-off; swing leg reaches forward | arms near the other extreme |

Then contact again on the other foot at 0.50. In a run (duty < 0.5) the order changes: contact, down at mid-stance (lowest), push-off, flight (highest, both feet off).

### Core rules

- **Feet are locked to the ground.** A planted foot moves backward relative to the body at exactly body speed: `ground_scroll = stride x cadence x leg_px`. Sliding above 0.4 % of leg length per frame is visible.
- **Weight shift.** The hip is lowest just after contact (down) and highest after passing (walk). Bob amplitude: 2-4 % of leg length for a natural walk, 8-15 % for cartoon bounce, about 1 % for a shuffle.
- **Never stretch a leg.** If the planted foot is out of reach, lower the hip. 2-bone IK with a fixed bend side (knees forward, elbows back), clamped at 99.9 % reach.
- **Opposition.** The right arm swings forward with the left leg. Same-side swing reads as robotic or comedic; use it only on purpose.
- **Arcs.** Head, hands and the swing foot travel on arcs, never straight lines. Plot the head path (the lab draws it in blue) and look for a smooth wave.
- **Overlap and follow-through.** Parts attached loosely move later and settle later: head 1-2 frames after the hip, hands 1 frame after the shoulder, hair and cloth 2-4 frames.
- **Foot roll.** Heel strike (toe up), flat foot by 15 % of stance, heel peel after 60 % of stance, toe push-off. Tiptoe gaits skip the heel entirely.
- **Lean shows intent.** Forward lean = urgency, effort, sneaking, age. Back lean = confidence, swagger, reluctance. 0-3 deg reads neutral.
- **Spacing within a step sets emotion.** Linger near contact (accent hold) for heavy or strutting walks; snap through contact for marches and comedy.

### Timing in frames

| Gait | Steps/s | Frames/step @24 | Frames/step @30 |
|---|---|---|---|
| Slow cinematic | 1.3 | 18 | 23 |
| Natural walk | 1.9 | 12-13 | 16 |
| Brisk walk | 2.25 | 11 | 13 |
| March (120/min) | 2.0 | 12 | 15 |
| Jog | 2.7 | 9 | 11 |
| Run / sprint | 3.4-4.0 | 6-7 | 8-9 |

Classic animation shorthand: "on 12s" = 12 frames per step at 24 fps (natural walk), "on 8s" = brisk to jog, "on 16s" = slow, "on 6s" = run. For a looping cycle, round frames per cycle to a whole number; otherwise drive phase from time.

### Gait library (summary)

Full parameter table, per-gait notes and pose sketches in `references/walk-variations.md`.

| Gait | Read | Key settings |
|---|---|---|
| Natural walk | neutral | 1.9 steps/s, stride 0.70 leg, bob 3.5 %, lean 3 deg, arms +/-22 deg |
| Brisk walk | hurry | 2.25 steps/s, stride 0.80, elbows bent 75 deg |
| Slow cinematic | hero, dread, ceremony | 1.3 steps/s, long contact hold, arms +/-14 deg |
| Cartoon bouncy | carefree | bob 12 %, lift 0.24, arms +/-42 deg, loose elbows |
| Exaggerated strut | swagger | lean back 7 deg, chest out, accent hold on contact, head tilted up |
| Sneaky tiptoe | stealth | 1.15 steps/s, crouch to 80 % height, toes only, high knees, hands up |
| Tired trudge | exhaustion | 1.2 steps/s, heavy down, lift 5 %, head down 18 deg, arms hang |
| Sad shuffle | grief | stride 0.30, lift 2 %, head down 28 deg, arms still |
| Happy skip | joy | step-hop each foot, bob 16 %, arms +/-58 deg |
| Confident stride | authority | stride 0.86, low bob, upright, steady arms |
| Elderly walk | age, caution | stride 0.38, lean 14 deg, low clearance, hunched |
| Child run | play | 0.72 body scale, head 1.4x, 3.4 steps/s, flailing arms |
| Jog / sprint | effort | duty 0.42 / 0.30, flight phase, elbows 90 deg, lean 7 / 17 deg |
| March | discipline | 2.0 steps/s, straight arms, snap into contact |
| Robe / long dress, armour | period | see references: hidden legs, sway, heavy contacts |

### Stickman simplifications

- Lines only: hip, knee, ankle and a short foot stroke. Keep the foot stroke (0.2 leg); without feet, contacts do not read.
- Draw the far limbs in a lighter value (for example `#8E887C` against ink `#161616`) or behind the body; never let both legs swap colour.
- Bob 30-50 % more than a realistic figure would need; thin figures hide weight.
- A face dot that tilts with the head carries mood: down 20-30 deg = sad or tired; up 5-10 deg = proud.
- Hands as dots. A scarf, tie or hair tuft is the cheapest overlap you can add.

### Acting (summary)

Every action has anticipation (opposite direction, 15-30 % of the action time), the action, and follow-through with a settle. A take: anticipation down 4-6 frames, extreme up 2-3 frames, hold 8-12 frames. A double take: glance, look away for 8-14 frames, snap back in 3-4 frames, hold. Pointing: lead with the eyes, then the shoulder, the hand arrives last, hold 12+ frames. Details and emotion-to-motion mapping in `references/acting-and-gestures.md`.

### AI video models

Describe locomotion as countable, physical events: "takes four planted steps from frame left to the counter, heels striking, arms swinging opposite to the legs, then stops with feet together". Name the gait in plain words, the direction of travel, the number of steps and the end pose. Ask for one action per clip. Reject clips with foot sliding, extra legs at passing, or moonwalking; regenerate rather than fix. Use `ai-video-model-prompting` for model-specific syntax.

## Quality checklist

- [ ] Planted feet stay within 0.4 % of leg length per frame of their ground point (step through frames with a ground marker).
- [ ] No leg or arm exceeds its bone lengths; knees bend forward, elbows back, in every frame.
- [ ] Arms oppose legs (unless a deliberate gag).
- [ ] Hip is lowest at down (walk) or mid-stance (run); head path is a smooth wave.
- [ ] Frames per step match the gait sheet within 1 frame; cycle loops without a pop.
- [ ] Gait emotion reads with the figure in solid silhouette and with sound off.
- [ ] Footstep SFX events land on contact frames (within 1 frame), gain matched to weight.
- [ ] Gait changes blend over at least one full cycle; stops end with both feet planted.
- [ ] Both aspects: the figure stays inside the safe area for the whole move (16:9 x 96-1824, y 72-988; 9:16 x 72-1008, y 140-1700).
- [ ] With burned-in captions, the ground line and the feet sit above the caption band (16:9 y 860; 9:16 y 1500), so captions never cover the contacts that sell the walk.

## Common mistakes

- Moving the character across the frame at a speed unrelated to stride x cadence (ice skating).
- Bobbing the body on a sine at the cycle rate instead of twice per cycle.
- Using the same walk for every emotion; changing only speed for "sad" or "happy".
- Interpolating joint angles from contact to contact with no passing pose: the swing foot scrapes the ground.
- Perfect symmetry and mechanical sine motion everywhere: add holds, lags and accents.
- Starting or stopping instantly: a start needs an anticipation lean, a stop needs one shorter settling step.
- Putting the ground line at the bottom of the frame: burned-in captions then cover the feet. Raise the ground or frame the walk higher.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| Feet slide | scroll speed != stride x cadence | compute scroll from the gait sheet; drive phase and distance from the same integral |
| Leg snaps straight / pops | IK target beyond reach | lower hip to fit; clamp at 99.9 % reach |
| Knee flips backward | IK bend sign changes or target crosses root | fix bend sign per limb; keep foot target below hip |
| Floaty | bob too small, no down, even spacing | lower hip at down, add accent hold at contact, raise bob |
| Robotic | arms locked to legs with zero lag, pure sines | add 0.03-cycle arm lag, head lag, asymmetric spacing |
| Run looks like fast walk | no flight phase | set duty below 0.5; highest point in flight |
| Cycle pops at loop | non-integer frames per cycle | round cadence (gait sheet prints the value) or time-drive |
| AI model moonwalks | vague prompt, long clip | count steps, state direction, shorter clip, one action |

## Works with

- `character-design-consistency`: supplies proportions and the parametric rig this skill animates.
- `storyboard-shot-planning`: supplies shot durations and action beats; receives timing back.
- `camera-direction-cinematics`: tracking and dolly moves for walkers, motivated by the gait.
- `deterministic-canvas-engine`: renders `walk-lab.html` and scene files to MP4.
- `sound-design-mix`: footstep, cloth and impact layers from the contact events.
- `ai-video-model-prompting`: model syntax for locomotion and acting prompts.
- `stickman-minimal-style`, `stickman-meme-shorts-style`, `stickman-survival-thriller-style`, `stickman-desktop-action-style`, `stickman-talking-host-style`, `oversimplified-style`, `silent-slice-of-life-style`, `history-3d-reconstruction-style`: style skills that use these gaits.
