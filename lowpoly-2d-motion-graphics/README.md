# lowpoly-2d-motion-graphics — extended skill package

Turns **script + WAV** into a finished **9:16 low-poly 2D motion-graphics MP4** with a locked visual style, so only the *theme* changes between videos.

```
SKILL.md                 instructions for the AI (original rules + style lock + workflow)
kit/                     Python engine (no web/AI services)
  lpkit.py               canvas, primitives, low-poly backgrounds, characters, vehicles, transitions
  components.py          hearts, balloon, gauge, clock, raincloud, cards, tank, headlines...
  patterns.py            scene factories (walk, pair, cards, gauge, stat, steps, bars, chain, split)
  themes.py              palettes + sky gradients (apply_theme)
  audio_tools.py         pauses, clause alignment, anchors, truncated-audio warning
  render.py              check / test / detached chunked build / status
  verify.py              ffprobe + decode checks + contact sheet
  selftest.py            smoke test of every pattern and theme
references/              style-bible, scene-patterns, audio-timing, pitfalls, API
templates/               scenes_template.py (neutral skeleton, refuses to render until theme is chosen), storyboard_template.md, run_commands.md
examples_reference_only/ two finished videos, for studying craft ONLY (never copy their content)
  kit/leak_check.py      blocks builds that reuse example labels/themes not found in the new script
assets/                  Poppins-Bold (OFL), style reference contact sheets
```

## Requirements
python3 + numpy + opencv-python + Pillow, ffmpeg/ffprobe (libx264, aac). scipy optional. Verify: `python3 kit/selftest.py`.

## 60-second start
```
cp templates/scenes_template.py myproject/src/scenes.py        # set THEME/TRANSITION/SCENES from YOUR script
python3 kit/audio_tools.py myproject/input/narration.wav --script myproject/input/script.txt
python3 kit/render.py test  --scenes myproject/src/scenes.py --work myproject/render 3 10 20
python3 kit/render.py build --scenes myproject/src/scenes.py --audio myproject/input/narration.wav --script myproject/input/script.txt --out myproject/output/final-video.mp4 --work myproject/render
python3 kit/render.py status --work myproject/render
```
Try the examples: `python3 kit/render.py test --scenes examples_reference_only/heat_island/scenes.py --work /tmp/t 2 20 60`.

## How to change only the theme
1. Read the new script; write its visual bible. 2. `define_theme('<topic>', ...)` + sky gradients for its light/mood. 3. Metaphors and labels come from the script (`references/scene-patterns.md` is a menu of devices, not a script). 4. Keep `references/style-bible.md` LOCKED parts untouched.

Font: Poppins Bold © The Poppins Project Authors, SIL Open Font License 1.1.
