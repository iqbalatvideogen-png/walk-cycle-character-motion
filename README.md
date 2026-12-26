# Walk Cycles & Character Motion

> Procedural walk/run cycles with variations (natural, cartoon, sneaky, heavy, cinematic slow, comedic, period, emotional) plus gestures and acting.

Part of the **[AI Video Production Skills](https://github.com/iqbalatvideogen-png/AI-Video-Production-Skills)** library (Visual craft). Version 1.3.1.

Animates believable character locomotion and acting for code-drawn and AI-generated video: walk cycles (contact, down, passing, up), weight shift, arcs, overlap and follow-through, timing in frames at 24/30 fps, and a parameter library of named gaits (natural, brisk, slow cinematic, cartoon bouncy, strut, sneaky tiptoe, tired trudge, sad shuffle, happy skip, confident stride, elderly, child run, jog, sprint, march, robe and armour gaits, quadruped basics). Also covers gestures and acting beats: anticipation, pointing, shrug, thinking, double takes, emotion-driven movement. Ships a procedural 2-bone IK stick-figure walk lab and a gait timing calculator. Use when the user says "walk cycle", "make the stickman walk", "running animation", "the character slides / looks floaty", "sneaky walk", "sad walk", "double take", "gesture", "character acting", "IK legs", or needs locomotion timing for any 2D/3D or AI-video character.

## Install

Claude Code (personal skills folder):

```bash
git clone https://github.com/iqbalatvideogen-png/walk-cycle-character-motion.git ~/.claude/skills/walk-cycle-character-motion
```

Project-only install: clone into `<your-project>/.claude/skills/walk-cycle-character-motion` instead.

Claude.ai / Claude Desktop: download this repo as a ZIP and upload it under Settings → Capabilities → Skills.

Check: start Claude Code and ask *"What skills do you have for video?"*. `walk-cycle-character-motion` should be listed.

## Use

Just describe what you want; Claude loads the skill when the request matches. You can also name it:

```text
Use the walk-cycle-character-motion skill to ...
```

For the full idea-to-video pipeline, also install `video-explainer`, which routes between all skills in the library.

## What's inside

```text
SKILL.md
VERSION
examples/
  late-for-the-bus.md
references/
  acting-and-gestures.md
  procedural-rig.md
  walk-variations.md
scripts/
  gait_sheet.py
templates/
  walk-lab.html
```

## Requirements

See the *Inputs* and *Workflow* sections of [SKILL.md](SKILL.md). Typical tools: Python 3.10+, Node 18+, FFmpeg, Playwright (Chromium) for code-rendered styles. Narration uses your own recorded voice or ElevenLabs (API key in the `ELEVENLABS_API_KEY` environment variable, never in chat).

## Credits

Original skill. Technique research drew on the MIT-licensed [DoorlessAI explainer-video](https://github.com/doorlessai/explainer-video) and [stickman-video-director](https://github.com/doorlessai/stickman-video-director) projects; no code or text was copied from them.

## License

MIT. See [LICENSE](LICENSE).
