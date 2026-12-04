---
name: lowpoly-2d-motion-graphics
description: Create complete low-poly 2D motion-graphics explainer/story videos (9:16 MP4) from a user-provided script and WAV, in ONE locked visual style with swappable themes. Ships a tested Python kit (drawing primitives, characters, scene patterns, themes, audio-timing tool, detached chunked renderer, verifier) so the style never drifts between videos; only the theme/topic changes. Everything is built and rendered locally with code, no external AI image/video/voice/music services.
---

# Low-Poly 2D Motion Graphics (extended, style-locked)

`SKILL_DIR` = the folder containing this file. Engine: `SKILL_DIR/kit`. Read `references/style-bible.md` before designing.

## 1. TASK
Act as visual director + 2D motion-graphics engineer. Turn the user's finished script and WAV narration into a complete low-poly 2D animated video.
Deliverables: rendered MP4 (with the user's WAV muxed) + editable source project (zip).

The user owns story and narration. You own visual direction, storyboard, artwork, animation, transitions, synchronisation, rendering, verification.
Never write, rewrite, extend, summarise or synthesise narration. Never generate music or sound effects. Do not change the script's meaning.
Never claim a video was rendered unless it was rendered and verified.

## 2. INPUTS
Required: script + WAV (if missing, ask). Optional: references, palette, characters, aspect ratio, platform. The script decides WHAT, the WAV decides WHEN.
If the user types "/lowpoly-2d-motion-graphics" with script and "gaya/latar sesuaikan saja", choose theme, style details and backgrounds yourself and proceed without a questionnaire.

## 3. STYLE LOCK (this is what keeps videos consistent)
The look is defined by code, not by taste. Always use the kit; never restyle.
- Flat polygons only, faceted two-tone shading, n-gon discs, low-poly gradient backgrounds, no outlines/gradients/3D/blur/textures.
- Recurring cast from `patterns.kita()/dia()/stranger()` built by `lpkit.person`; faceless-simple faces; emotion by mouth/flush/sweat/props.
- Poppins Bold uppercase chamfered label pills, ≤3 words, words from the script, safe area (labels y≈250, bottom 250 px free).
- Motion: `pop()` overshoot reveals, `e_io` moves, parallax strips, ambient motion in every scene, every beat changes the picture.
- Transitions: `shard` (energetic/informational), `fade` (emotional), `iris` inside a scene for context zoom.
- A **theme** (palette + sky gradients + setting + props + labels + metaphors) is the only thing that changes between videos, and it is ALWAYS derived from the NEW script.
  Build it with `themes.define_theme('<topic>', ...)`. Presets in `themes.py` are palette starting points, not topic mappings.
Full rules: `references/style-bible.md`. Visual targets: `assets/style_reference/*.jpg`. Pattern ideas: `references/scene-patterns.md`.

## 3b. EXAMPLES AND TEMPLATES ARE NOT CONTENT
`examples_reference_only/` (two finished videos) shows craft only. `templates/scenes_template.py` is a neutral skeleton with no topic, no theme and no labels; it refuses to render until THEME and TRANSITION are set.
Never copy an example's topic, scene order, metaphors, labels, cast roles, palette or sky choices. If the new script is about something else, the video must look and feel like THAT topic, in the same low-poly grammar.
Before building, write a **visual bible** from the new script only: subject & mood · setting & light · cast · palette (semantic colours for this topic) · recurring metaphors from the script's own imagery · transition mode.
If a visual idea came from an example rather than from the script, drop it. `render.py check/build --script input/script.txt` runs `leak_check.py` and blocks the build if example labels leaked.

## 4. SUCCESS BRIEF
One playable MP4 · user's WAV included, unchanged · timeline covers the whole narration · every meaningful beat visualised · consistent style ·
purposeful animation + smooth transitions · readable on a phone · editable source included.
Defaults: 1080×1920, 30 fps, H.264 yuv420p, AAC audio. Follow user-specified settings if given (the kit canvas is 1080×1920; other sizes need a code change in `lpkit.W,H`).

## 5. RULES
1. **Script fidelity:** preserve meaning and order; no added spoken content, no unsupported claims or numbers.
2. **No external AI services**, no API keys. Artwork is procedural code.
3. **Local rendering:** check `ffmpeg -version`, `ffprobe`, `python3 -c "import numpy, cv2, PIL"`; do not install silently. If missing → report, deliver source + run instructions, no false MP4 claim.
4. **Every scene moves** (main + ambient motion) and every scene differs from its neighbours.
5. **Consistency:** reuse kit components; do not invent new proportions, outlines, fonts or palettes outside a theme.
6. **Timing:** use the real WAV duration; label estimates as estimates; video ≥ audio; never trim/speed-change the WAV.
7. **Determinism:** animation is a pure function of elapsed time `t` (no wall-clock, no randomness without a fixed seed).
8. **Honest delivery:** verify file, streams, size, fps, duration, decoded frames; report measured values and limitations (estimated sync, truncated audio, added fade).
9. **Truncated/mismatched audio:** if the WAV lacks parts of the script, render what exists, never invent narration, tell the user exactly what is missing and offer to re-sync.

## 6. WORKFLOW (stage 1 direction → stage 2 build; skip approval if the user says "langsung buat")
1. **Inspect environment** (rule 3). Create `project/{input,src,render,output}` (explicit `mkdir -p` per folder). Copy WAV to `input/narration.wav`, script to `input/script.txt`.
2. **Analyse audio:** `python3 SKILL_DIR/kit/audio_tools.py input/narration.wav --script input/script.txt` → segments/pauses/clauses. Add `--anchor` for recognisable clauses (see `references/audio-timing.md`); watch for the TRUNCATED warning.
3. **Visual bible from THIS script only** (see 3b): theme via `define_theme`, setting/light, cast, metaphors, transition mode. One short paragraph; no long questionnaire. Do not open the examples to choose content.
4. **Storyboard:** `templates/storyboard_template.md` — split into beats (2.5–7 s), not one sentence = one scene. Choose a pattern/metaphor per beat (`references/scene-patterns.md`). Scene boundaries on the longest pauses.
5. **Build scenes:** copy `templates/scenes_template.py` → `src/scenes.py` and fill THEME/TRANSITION/SCENES from your visual bible. Use factories from `patterns.py` where they fit; write bespoke `draw(cv,t,d)` scenes with `lpkit/components` otherwise (`examples_reference_only/*/scenes.py` only to learn technique, never to copy content). Keep scene data separate from engine code.
6. **Check + preview:** `render.py check --scenes src/scenes.py --audio input/narration.wav --script input/script.txt` (timeline + leak check), then `render.py test --scenes src/scenes.py --work render <times...>` and **look at `test_sheet.png`**. Fix collisions, missing motion, off-style elements. Test 1–2 frames per scene, including mid-transition times.
7. **Render:** `render.py build ... --script input/script.txt --out output/final-video.mp4 --work render [--fade-out 0.3 if the audio ends abruptly]` (detached, chunked). Poll `render.py status --work render` with `sleep ≤120` per tool call until `state: done`.
8. **Verify:** the build runs `verify.py`; also inspect `render/verify_sheet.png`. Re-run `verify.py` manually if needed.
9. **Deliver:** copy MP4 + zip of `src/`, `input/script.txt`, `storyboard.md` (and `kit/` if the user needs a self-contained project) to the outputs folder. Report: duration, resolution, fps, audio included, limitations.

Scene spec (per scene): number/title · time range · script passage · visual purpose · composition/layers · characters/objects · main + secondary motion · camera-like movement · transition.

## 7. HOW TO BUILD A NEW SCENE IN STYLE (recipe)
```python
def scene(cv, t, d):                                   # t = local seconds, d = scene duration
    use_bg(cv, 'unique_key', SKY['dusk'], seed=3)      # background first (cached)
    skyline(cv, 1380, t*20, hexc('#8d9fc0'), 221, 260, 620, 120, 200)   # parallax layer
    ground(cv, 1500, hexc('#7d8798'))
    person(cv, x, 1650, 2.0, ph=t*6, mouth='sad', sweat=1, t=t, **kita())
    heart(cv, 540, 900, 1.2*pop(t, 0.5))               # metaphor object, revealed with overshoot
    headline(cv, t, 'LABEL DARI NASKAH', 0.3)          # label last
```
Draw order: background → far layers → ground → objects → characters → effects (waves/particles) → labels. Use `iris(cv, drawA, drawB, prog(t,a,b), center)` to switch context mid-scene.

## 8. ALIGNMENT CHECK (before delivery)
MP4 exists and was verified (not just storyboard) · style is 2D low-poly from the kit, theme-only differences · theme, metaphors and labels all derive from THIS script, nothing copied from examples (leak check passed) · no external AI service used · script unchanged, WAV included and uncut ·
timeline covers the WAV · every scene animated · labels only from script · source delivered · limitations stated.

## 9. FINAL DELIVERY
Success: MP4 path, measured duration/resolution/fps, WAV confirmed included, source zip, brief scene list, limitations.
Failure: what exists, which dependency/capability is missing, exact next command.

## FILES
`kit/*.py` engine · `references/` (style-bible, scene-patterns, audio-timing, pitfalls, API) · `templates/` · `examples_reference_only/` (craft reference, not content) · `assets/` (font, style sheets).
Smoke test the install: `python3 SKILL_DIR/kit/selftest.py /tmp/lp_selftest` (must print SELFTEST PASSED).
