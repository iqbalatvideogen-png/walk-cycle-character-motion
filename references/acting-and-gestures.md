# Acting, gestures and emotion-driven movement

Frame counts are at 24 fps; multiply by 1.25 for 30 fps. "Hold" means the pose stays but is never fully frozen: keep 1-2 % drift (a moving hold) so the character stays alive.

## The action pattern

Every readable action has three parts:

1. **Anticipation**: a small move in the opposite direction. 15-30 % of the action time. Bigger anticipation = bigger or more surprising action.
2. **Action**: the fastest part. Fast actions need 2-4 frames; the eye fills the gap if anticipation and follow-through are clear.
3. **Follow-through and settle**: overshoot by 5-15 %, then settle over 4-10 frames. Loose parts (hair, hands, scarf) settle 2-4 frames later than the body.

Lead with the eyes. The order of motion for any intention: eyes, head, shoulders, hips, hands, feet. The hand arrives last.

## Gesture library

| Gesture | Keys (frames @24) | Notes |
|---|---|---|
| Point | eyes to target (0), anticipation pull back of hand (3-5), arm extends (+3), overshoot (+2), settle and hold (12-24) | the elbow straightens last; body leans 3-5 deg toward the target; never point and speak the target name at once: point 3-4 frames before the word |
| Shrug | anticipation dip (3), shoulders up + palms out + head tilt 10 deg (4-6), hold (8-12), drop (6) | add eyebrows up; a stick figure shrug: elbows out and hands rotate up |
| Thinking | look up and away 20-30 deg (6), hand to chin (8), hold with small head tilt drift (24-48), eyes return when idea lands | tap the chin or a finger on 12-frame beats for a "processing" read |
| Idea | freeze (2), small up-stretch (3), index finger up (3), hold (12) | pair with a short bright SFX on the finger-up frame |
| Wave | raise arm (6), 2-3 waves of 6-8 frames each, wrist lags elbow by 1-2 frames | a farewell wave slows down; a greeting wave speeds up |
| Nod / head shake | 3 small beats of 6-8 frames, decreasing amplitude | the first beat is the biggest |
| Arms crossed | 8-10 frames, chin up, weight onto back foot | reads as defensive or unconvinced |
| Facepalm | anticipation look up (4), hand to face (4), head drops into hand (3), hold (18) | drop the shoulders on the impact |
| Look at camera | 6-frame head turn, eyes arrive 2 frames before the head stops, hold 18+ | breaking the fourth wall needs a held pause |

## Reaction takes

| Take | Timing @24 | Use |
|---|---|---|
| Small take | anticipation squash 3, up 2, hold 8 | mild surprise |
| Big take | anticipation squash 6, extreme stretch 2-3 (body leaves the ground, eyes wide), hold 12, settle 6 | cartoon shock |
| Double take | glance and look away (8-14 frames of normal action), freeze 4-6, squash 3, snap back 2-3, hold 12-18 | realisation |
| Slow burn | hold neutral 24-48, then a slow tightening over 24 | building anger, comedy |
| Freeze take | everything stops for 12-24 frames, then one small blink | dead-pan comedy |

Sound: a take lands with its SFX on the extreme frame, not the anticipation.

## Emotion to motion

| Emotion | Posture | Tempo | Spacing | Arcs and size |
|---|---|---|---|---|
| Joy | up, open chest, arms away from body | fast | bouncy, overshoots | big round arcs, high bounce |
| Sadness | down, closed, head low | slow | even, no accents | small, drooping arcs |
| Anger | forward, shoulders high, fists | fast attacks, sudden stops | sharp: snap in, hard holds | straight lines, short |
| Fear | pulled back, small, hands near face | jittery, then frozen | uneven, startled | contracted |
| Confidence | upright, slightly back, still head | moderate | smooth, unhurried | wide, deliberate |
| Curiosity | lean in, head tilt 10-15 deg | slow then quick | pauses before moves | small probing moves |
| Exhaustion | sagging, heavy contacts | slow | lingers at the bottom | low, dragging |
| Embarrassment | shrinking, looks away, hand to neck | hesitant | stop-start | small, inward |

Apply emotion to the walk with the gait table (lean, head tilt, bounce, hold) and to gestures with the spacing column.

## Staging rules for acting

- One clear action at a time. If two things must happen, offset them by at least 6 frames.
- Profile and three-quarter views read gestures best; pure front views flatten arm motion.
- Keep hands away from the body silhouette when the gesture matters.
- Holds are part of acting: give the audience 12-24 frames to read each key expression.
- Lip sync (if any): mouth shapes lead the audio by 1-2 frames.
- For stick figures, an emotion must read from the posture alone; the face is a small bonus.
