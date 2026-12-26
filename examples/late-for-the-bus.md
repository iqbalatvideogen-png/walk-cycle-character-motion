# Example: "Make my stickman late for the bus"

## User request

> In my 9:16 stickman Short, shot S04 (3.0 s) the character realises he is late, sprints to the bus stop, and the bus has already left. Then he trudges home in S05 (2.5 s). Right now he just slides across the screen. 30 fps, the legs are about 260 px.

## Plan the skill produces

**Intent lines**
- S04a: "Sam does a double take at his watch because he is late; feels panic." (0.0-0.8 s)
- S04b: "Sam sprints because the bus is leaving; feels desperate effort." (0.8-3.0 s)
- S05: "Sam trudges because he missed it; feels defeated." (2.5 s)

**Gait fitting** (`gait_sheet.py`, 30 fps, leg 260 px)

| Shot | Gait | Frames/step | Scroll px/frame | Crossing |
|---|---|---|---|---|
| S04b | sprint (stride 1.45, 3.6 steps/s) | 8.3 | 45.2 | 2.2 s covers about 2990 px (almost 3 screen widths): camera must track, ground scrolls |
| S05 | trudge (stride 0.56, 1.2 steps/s) | 25 | 5.8 | 2.5 s = 3 steps, 146 px: he walks slowly from x 620 to x 766 |

S04b is a tracking shot (character stays at x = 540, ground and props scroll). S05 is a locked-off wide; the small distance covered is part of the joke: he barely gets anywhere.

**Key poses and timing (S04, frames at 30 fps)**

| Frame | Pose |
|---|---|
| 0-6 | idle, glances at wrist (head turns 25 deg down) |
| 7-14 | looks away, normal |
| 15-17 | freeze |
| 18-20 | squash (anticipation) |
| 21-23 | head snaps back to wrist, eyes wide, SFX "boing" on 22 |
| 24-27 | anticipation lean back 6 deg, then forward |
| 28 | first step at 70 % stride, lean 22 deg |
| 28-45 | gait blends sprint over one cycle (2 steps = 17 frames) |
| 46-90 | full sprint; footstep events every 8.3 frames, gain 0.75 |

**S05** starts on contact, trudge with hold 0.3, head tilt 18 deg, mood frown. Every 4th step 10 % shorter. A scuff SFX on each passing at gain 0.3.

**Approval gate 1** (key poses): a strip of the double take extreme, sprint contact, sprint flight and trudge down. Question: "Does the sprint read as desperate and the trudge as defeated?"

**Approval gate 2** (motion test): `walk-lab.html?only=sprint&aspect=9:16` and `?only=trudge`, then the S04/S05 motion test rendered at 30 fps.

**QA notes recorded**
- Planted-foot drift: 0 px (phase and distance from the same integral).
- Figure (about 300 px wide at full stride) stays inside x 72-1008 for all of S05.
- Footstep events exported to `audio/events.json` for `sound-design-mix`.
