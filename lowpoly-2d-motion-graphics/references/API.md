# API index (auto-generated from kit/*.py — read the source for details)


## lpkit.py

- class `Cv`: `badge`, `circle`, `fcircle`, `fill`, `limb`, `poly`, `polyline`, `rect`, `tag`, `text`
- `ac_unit(cv, x, y, w, h, t, col=None, blow=True, d=1)`
- `building(cv, x, y, w, h, col, win=None, lit=0.4, roof=0, t=0.0, seed=0)` — y = ground line, building grows up
- `car(cv, x, y, s=1.0, d=1, col=None, t=0.0)`
- `clamp(x, a=0.0, b=1.0)`
- `cloud(cv, x, y, s, col=None, a=1.0)`
- `e_back(u)`
- `e_in(u)`
- `e_io(u)`
- `e_out(u)`
- `fan(cv, x, y, s, t, col=None, flip=1)`
- `globe(cv, cx, cy, r, t, heat)`
- `harrow(cv, x0, y0, x1, y1, w, col, a=1.0)`
- `hexc(h)`
- `house(cv, x, y, w, h, wall, roof, glow=None, door=True, t=0.0)`
- `iris(cv, drawA, drawB, p, center, color=None)` — octagonal iris wipe from A to B
- `lerp(a, b, u)`
- `lowpoly_bg(key, stops, seed=1, w=1080, h=1920, cell=190, jit=0.3, var=0.06, horizontal=False)`
- `mix(a, b, u)`
- `moto(cv, x, y, s=1.0, d=1, col=None, t=0.0, speed=1.0)`
- `ngon(cx, cy, r, n=8, rot=0.0)`
- `person(cv, x, y, s=1.0, ph=0.0, flush=0.0, shirt=None, pants=None, hair=None, skin=None, d=1, mouth='smile', sweat=0.0, hand=None, t=0.0, cool=0.0, hand_b=None)`
- `pop(t, t0, dur=0.45)`
- `prog(t, a, b)`
- `puffs(cv, x, y, t, dx=-1, n=5, col=None, up=140, sz=1.0, a=0.8, speed=0.9)`
- `shade(c, k)`
- `shard_wipe(out, A, B, p)` — low-poly triangle shard transition between two frames (numpy)
- `skyline(cv, base_y, scroll, col, seed, hmin, hmax, wmin, wmax, span=2400, windows=False, lit=0.35, t=0.0, side=0.14)`
- `sprite(txt, size)`
- `sun(cv, x, y, r, t, col=None, rays=14, glow=1.0, a=1.0)`
- `thermo(cv, cx, cy, h, level, t=0.0, sc=1.0)` — cy = bulb centre. level 0..1
- `tree(cv, x, y, h, col=None, sway=0.0, sc=1.0, trunk=None)`
- `use_bg(cv, key, stops, seed=1)` — Fill the whole frame with a cached low-poly gradient background.
- `vgrad(stops, u)`
- `waves(cv, x, y, w, h, t, col, n=4, a=0.5, lw=8, up=True)`

## components.py

- `balloon(cv, x, y, r, col, t, label=None, str_to=None)` — Inflatable metaphor (expectation, hype, pressure...). label is scaled with r.
- `broken_heart(cv, x, y, s, gap, col=None, fall=0.0)` — Two jagged halves; animate gap 6->50 then fall 0->400.
- `checkmark(cv, x, y, r, w=22, a=1.0, col=None)`
- `clock(cv, cx, cy, r, ang)` — Analog clock; ang = minute-hand angle in radians (0 = 12 o'clock).
- `cross(cv, x, y, r, w=22, a=1.0, col=None)` — Red X: 'does not work / forbidden'.
- `gauge(cv, cx, cy, r, level, t=0)` — Semicircle meter, level 0..1 (green -> red). Great for 'amount', 'speed', 'expectation', 'risk'.
- `ground(cv, y, col)`
- `headline(cv, t, text, t0=0.25, y=250, size=50, bg=None, fg=None, x=540)` — Standard top label (safe area: y~250). Pops with overshoot. ALWAYS short, words taken from the script.
- `heart(cv, x, y, s, col=None, a=1.0)`
- `hearts_up(cv, x, y, t, n=6, spread=120, col=None, rise=300, sz=0.3)`
- `hill_bg(cv, key, stops, seed, sun_y=None, hills=(((154, 125, 199), 1260), ((142, 106, 154), 1360), ((125, 79, 109), 1450)))` — Sunset/sunrise backdrop: gradient + optional sun halo + 3 layered low-poly hills.
- `info_card(cv, cx, cy, w, h, sc, col, label)` — Chamfered card with header label (pop with sc). Put persons/icons inside afterwards.
- `numbered_headline(cv, t, n, text, t0=0.2, size=48)` — Badge + tag, used for 'Tersangka 1/2/3' style numbered sections.
- `raincloud(cv, x, y, s, t, col=None, rain=1.0)`
- `scroll_items(span, spacing, scroll, fn)` — Call fn(x, i) for repeating items that wrap around while `scroll` increases (parallax strips).
- `sparkle(cv, x, y, r, col, a=1.0, rot=0.0)`
- `street_bg(cv, key, stops, t, spd=0.0, far=(192, 159, 141), near=(159, 135, 118), road=(117, 98, 90))` — City street: 2 skyline layers + pavement + dashed lane. spd>0 scrolls (use with a walking person).
- `tank(cv, x, y, level, sc=1.0)` — Storage tank filling with a hot colour (heat, money, energy, data...). level 0..1.
- `tree_icon(cv, x, y, h, col=None, sc=1.0)`

## patterns.py

- `bar_chart(title, labels, values, sky, key, colors=None, t0=0.8, show_values=False, seed=23)` — values are relative (0..1 recommended). Bars grow upward with overshoot. show_values prints value text.
- `big_stat(big, small, sky, key, col=None, seed=21)` — One huge word or number with a small caption. Only use figures that appear in the script.
- `bystander()`
- `cause_chain(title, nodes, sky, key, t0=0.9, dt=1.2, seed=19)` — nodes = [(label, icon_fn)] stacked top-to-bottom with arrows between (2-4 nodes).
- `dia()`
- `gauge_scene(title, sky, key, level_fn, label=None, seed=9, subject=None)` — Big meter whose needle follows level_fn(t) in 0..1. subject(cv,t) draws something below (person, city...).
- `hero()`
- `icon_balloon(cv, cx, cy, sc, t)`
- `icon_bolt(cv, cx, cy, sc, t)`
- `icon_clock(cv, cx, cy, sc, t)`
- `icon_cloud(cv, cx, cy, sc, t)`
- `icon_heart(cv, cx, cy, sc, t)`
- `icon_person(cv, cx, cy, sc, t)`
- `icon_rain(cv, cx, cy, sc, t)`
- `icon_sun(cv, cx, cy, sc, t)`
- `icon_tree(cv, cx, cy, sc, t)`
- `kita()`
- `pair_scene(sky, key, tag=None, tag_t0=0.3, left=None, right=None, left_mouth='smile', right_mouth='smile', hearts=False, hill=True, sun_y=1150, ground_col='#5d3f6e', seed=5, left_hand=None, right_hand=None, approach=0.0, tag_bg=None)` — Two people facing each other on a hill. approach>0: they walk in from the sides during the first `approach` s.
- `partner()`
- `split_compare(title, left_label, right_label, left_fn, right_fn, split_t=(0.6, 2.0), sky=None, key='cmp')` — left_fn/right_fn are normal draw(cv,t,d) functions. Divider sweeps from left to centre; both halves labelled.
- `steps_list(title, items, sky, key, t0=0.9, dt=0.9, seed=17)` — items = ['LABEL', ...] (max 5). Each row slides in with a numbered badge.
- `stranger()`
- `three_cards(title, cards, sky, key, times=(1.2, 2.6, 4.0), cols=None, seed=13, title_bg=None)` — cards = [(label, icon_fn)], icon_fn(cv,cx,cy,sc,t). Cards pop one by one at `times`. 'Three suspects / options / types'.
- `walk_parallax(sky, key, tag=None, tag_t0=0.3, person_kw=None, mouth='smile', seed=3, ground_col='#dcd3c0', mid_col='#8fb3b0', far_col='#a9c7cf', sun_col='#f7d88f', sun_r=70, flush_fn=None, speed=1.0, tag_bg=None)` — Side-view walk cycle in front of 2 scrolling skyline layers + trees. flush_fn(t)->0..1 makes the face red/sweaty.

## themes.py

- `apply_theme(name)` — Reset P to the base palette, then apply the named theme in place.
- `define_theme(name, **colors)` — Register a NEW theme for the current script. colors: P keys -> '#rrggbb' (or BGR tuple).
