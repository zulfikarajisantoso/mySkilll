# Style bible — what is LOCKED (never changes between videos) vs what a THEME may change

Two finished videos define this style: `assets/style_reference/heat_island_style_sheet.jpg` (energetic explainer)
and `expectation_style_sheet.jpg` (emotional story). Look at both before designing anything.

## LOCKED
**Canvas** 1080×1920 (9:16), 30 fps. Safe area: headline/label band centred at y≈250; keep key content between y≈350 and y≈1700;
bottom ≈250 px stays free of text (platform UI). Ground line ≈ y1500–1560 for characters (feet at y≈1640–1730).

**Geometry grammar** (all via `lpkit.Cv`)
- Everything is a flat polygon (`poly`). Round things are n-gons: discs use `fcircle(n=8..14)` (triangle fan lit from upper-left), never smooth circles.
- Faceting = two-tone split: lit half `shade(col,+0.10..0.18)`, shadow half `shade(col,-0.12..-0.15)`. Trees, buildings, hearts, balloons, tags all follow this.
- No outlines/strokes on objects. Strokes (`polyline`) only for motion cues (heat waves, rain, steam, arrows, rings) with alpha 0.35–0.9.
- Soft drop shadow only under UI (tags/cards): black, alpha 0.22, offset (8,10).
- Backgrounds are `use_bg` low-poly gradients (cell 190, jitter 0.3, var 0.06); layer skylines/hills/trees in front for depth.
- No gradients inside objects, no textures, no blur, no 3D, no perspective.

**Characters** (`lpkit.person`): 300 px tall at s=1. Hero s≈2.0 (600 px), secondary 1.0–1.5, icon-size 0.5–1.0.
Faceless-simple faces: two dot eyes + mouth (`smile open flat sad big`). Three recurring cast members: `kita()` (teal shirt, navy hair — the viewer/protagonist),
`dia()` (rose shirt, brown hair — the other person), `stranger()` (violet shirt). Reuse them; don't invent new proportions.
Emotion = mouth + `flush` (red face) + `sweat` (blue drops/tears) + `cool` (blue tint) + props (raincloud, thought bubble, heart).

**Colour semantics** (theme may change the hues, never the meaning)
heat/warning/energy = coral·orange·sand · calm/nature/relief = teal·leaf·mint · labels/night = navy·plum · love/attachment = rose · danger/"no" = red X ·
cool/ice/air = sky·ice · text = cream on dark pill. Max 5–6 hues per scene.

**Typography** Poppins Bold only (`assets/fonts`). Labels are UPPERCASE chamfered pills (`Cv.tag`): navy/plum (or semantic colour) background, cream text, 38–62 px,
≤3 words (two lines max), words taken from the script. Numbered sections use `Cv.badge` + tag (`numbered_headline`). Poppins has no emoji/music-note glyphs — never use them.
Show numbers only if the script says them.

**Motion language** — everything is a pure function of time `t`.
- Things appear with `pop(t,t0)` (ease-out-back, 0.45 s). Moves use `e_io`, settles `e_out`, falls `e_in`.
- Every scene has (a) one *main* motion that carries the meaning and (b) ≥1 *ambient* motion (sway, sparkle, floating hearts, heat waves, clouds drifting, pulsing ±6%).
- Parallax speeds (px/s): far skyline 16, mid skyline 40, trees 85, ground tiles 190. Walk cycle phase `ph = t*6`.
- One idea per beat; change the visual when the idea changes (split a long sentence into 2–3 beats; never one static picture per sentence).
- Metaphors can be literal and funny when the script is (risol in a frying pan, air-fryer city) — keep them flat and simple.

**Transitions**: `shard` triangle wipe (informational / energetic), `fade` crossfade (emotional / reflective), `iris` octagon wipe *inside* a scene when zooming into a detail or switching context
(e.g. street → bedroom, hot street → frying pan). Window: 0.15 s before the boundary to 0.40 s after.

**Audio**: only the user's WAV. No music, no SFX, no re-recorded speech. A ≤0.3 s fade-out is allowed if the file ends abruptly; a ≤1 s silent visual tail is allowed.

## THEME DERIVATION (mandatory, from the NEW script only)
1. Subject & mood (informative/funny/emotional/urgent/calm). 2. Setting & light (where, time of day, season). 3. Cast roles from the script (not the example cast roles).
4. Palette: choose hues per semantic role for THIS topic (`define_theme`). 5. Metaphors from the script's own words/imagery. 6. Transition mode.
Presets and the two example videos are NOT a menu of topics. A script about farming must not inherit a heart/rain look or a heat/thermometer look unless the script itself asks for it.

## THEME may change
Palette overrides (`themes.apply_theme`), sky gradients (`themes.SKY`), setting (city/village/home/office), props, cast clothing colours, the *labels*, and the metaphors.
A new topic = new theme + new scene list. It is NOT a new style. If a request seems to need 3D, photo textures, outlines or smooth vector curves, keep the grammar and simplify the idea.

## Quick QA before rendering
Contact sheet shows: same face/proportions everywhere · faceted halves visible · no label colliding with a character · nothing important in the bottom 250 px ·
every scene differs from its neighbours · text readable at thumbnail size.
