# Pitfalls & hard-won rules (from two shipped videos)

**Execution**
- A background process started with `&`/`nohup` inside a tool call can be killed when the call returns (a 3 454-frame render died at frame ≈1 260). `render.py build` launches a *detached session* and renders in chunks (default 800 frames); poll `render.py status` with `sleep ≤120` per call. Tool calls are capped near 300 s.
- 1 CPU: ≈0.03–0.1 s/frame at 1080×1920 → 3 000 frames ≈ 3–4 min. Don't over-engineer; don't render twice.
- Shell brace expansion (`mkdir -p a/{b,c}`) may not work (`sh`): create folders explicitly.
- Install nothing silently. Required: python3, numpy, opencv-python (cv2), Pillow, ffmpeg/ffprobe (libx264, aac). scipy only for optional analysis.

**Drawing**
- Text sizes must be ints (`ImageFont.truetype`); sprite sizes int. No emoji / `♪` glyphs in Poppins.
- `Cv.poly(a<1)` blends only the bbox → cheap; full-frame `fill(a<1)` is the expensive one, use sparingly.
- Cache backgrounds (`use_bg` does). Give each scene a unique `key`; the cache key includes the gradient, so theme changes are safe.
- Person hands are given in *person-local units* (x forward, y negative up, before scale/flip), e.g. `hand=(70,-190)`.
- Persons facing left: `d=-1`. Don't mirror whole scenes.
- Keep alpha-blended elements to the minimum per frame; avoid per-frame `np.copy` of the whole canvas except for iris/split/transition.

**Story**
- Labels = script words. Don't add numbers, statistics, causes or claims the script doesn't make (e.g. no "°C" values).
- A beat per idea; hold the strongest visual on the pause that follows the sentence.
- Humour in the script → literal flat visual joke (frying pan, air-fryer, sauna, martabak match-cut). Emotion in the script → quiet, slower motion, crossfades.
- Don't end with text the audio never says. Don't invent a conclusion for truncated audio.

**Delivery**
- Verify with `verify.py` (streams, size, fps, pix_fmt, duration ≥ audio, decodable frames) and *look* at the sheet.
- Report measured numbers only; state limitations (estimated timing, truncated audio, any audio fade added).
- Zip the editable source (src, input script, kit if self-contained) next to the MP4.
