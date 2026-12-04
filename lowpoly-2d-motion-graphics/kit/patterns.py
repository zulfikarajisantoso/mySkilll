"""Parametric scene factories. Each returns draw(cv, t, d)  (t = local seconds, d = scene duration).

They encode the house layout so new videos stay on-style: headline in the safe area (y~250), subject in the
vertical middle, ground ~y1560, nothing important in the bottom 250 px (platform UI).

    from patterns import *
    SCENES = [('Intro', 0, 5, walk_parallax(SKY['dawn'], 'a', tag='PAGI HARI')), ...]

Compose them or write bespoke scene functions with lpkit/components when the story needs a custom metaphor."""
import math
from lpkit import *
from components import *
from themes import SKY

KITA = dict(shirt=None, pants=None, hair=None)   # defaults (teal shirt, navy hair) come from lpkit.person
def kita(): return dict(shirt=P['teal'], pants=P['deep'], hair=P['navy'])
def dia(): return dict(shirt=P['rose'], pants=hexc('#5a3d5c'), hair=hexc('#5a3a2a'), skin=hexc('#e0b074'))
def hero(): return kita()          # neutral aliases: use these names in new projects
def partner(): return dia()
def bystander(): return stranger()
def stranger(): return dict(shirt=hexc('#8a7fb0'), pants=hexc('#3b4252'), hair=hexc('#2b2b3a'), skin=hexc('#d9a066'))


# ---------------------------------------------------------------- icons: icon(cv, cx, cy, sc, t)
def icon_heart(cv, cx, cy, sc, t): heart(cv, cx, cy, 1.4 * sc * (1 + 0.05 * math.sin(t * 6)))
def icon_tree(cv, cx, cy, sc, t): tree(cv, cx, cy + 170 * sc, 360 * sc, sway=math.sin(t * 2))
def icon_sun(cv, cx, cy, sc, t): sun(cv, cx, cy, 70 * sc, t)
def icon_cloud(cv, cx, cy, sc, t): cloud(cv, cx, cy, 1.4 * sc)
def icon_rain(cv, cx, cy, sc, t): raincloud(cv, cx, cy - 60 * sc, 0.9 * sc, t)
def icon_clock(cv, cx, cy, sc, t): clock(cv, cx, cy, 110 * sc, t * 0.8)
def icon_bolt(cv, cx, cy, sc, t):
    cv.poly([(cx + 10 * sc, cy - 140 * sc), (cx - 70 * sc, cy + 10 * sc), (cx - 5 * sc, cy + 10 * sc), (cx - 30 * sc, cy + 140 * sc), (cx + 80 * sc, cy - 30 * sc), (cx + 12 * sc, cy - 30 * sc)], P['sand'])
def icon_person(cv, cx, cy, sc, t): person(cv, cx, cy + 170 * sc, 0.9 * sc, ph=t * 5, t=t, **kita())
def icon_balloon(cv, cx, cy, sc, t): balloon(cv, cx, cy - 20 * sc, 90 * sc, P['rose'], t)
ICONS = dict(heart=icon_heart, tree=icon_tree, sun=icon_sun, cloud=icon_cloud, rain=icon_rain, clock=icon_clock,
             bolt=icon_bolt, person=icon_person, balloon=icon_balloon)


# ---------------------------------------------------------------- 1. walking character with parallax
def walk_parallax(sky, key, tag=None, tag_t0=0.3, person_kw=None, mouth='smile', seed=3, ground_col='#dcd3c0',
                  mid_col='#8fb3b0', far_col='#a9c7cf', sun_col='#f7d88f', sun_r=70, flush_fn=None, speed=1.0, tag_bg=None):
    """Side-view walk cycle in front of 2 scrolling skyline layers + trees. flush_fn(t)->0..1 makes the face red/sweaty."""
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        if sun_col: sun(cv, 800, 560, sun_r, t, hexc(sun_col) if isinstance(sun_col, str) else sun_col, glow=0.7)
        cloud(cv, 260 - t * 12, 470, 1.2, a=0.9)
        skyline(cv, 1250, t * 16 * speed, hexc(far_col), 11, 160, 420, 90, 170)
        skyline(cv, 1330, t * 40 * speed, hexc(mid_col), 12, 100, 260, 100, 190)
        ground(cv, 1330, mix(hexc(ground_col), P['leaf'], 0.5))
        scroll_items(1800, 360, t * 85 * speed, lambda x, i: tree(cv, x, 1400, 380 + (i % 3) * 40, mix(P['leaf'], P['mint'], 0.3 + (i % 3) * 0.15), sway=math.sin(t * 2 + i)))
        ground(cv, 1500, hexc(ground_col))
        scroll_items(1440, 240, t * 190 * speed, lambda x, i: cv.poly([(x, 1560), (x + 150, 1560), (x + 120, 1600), (x - 30, 1600)], shade(hexc(ground_col), -0.05)))
        f = flush_fn(t) if flush_fn else 0.0
        kw = person_kw or kita()
        person(cv, 450, 1640, 2.0, ph=t * 6 * speed, flush=f, mouth='open' if f > 0.4 else mouth, sweat=f, t=t, **kw)
        if tag: headline(cv, t, tag, tag_t0, bg=tag_bg)
    return draw


# ---------------------------------------------------------------- 2. two characters
def pair_scene(sky, key, tag=None, tag_t0=0.3, left=None, right=None, left_mouth='smile', right_mouth='smile',
               hearts=False, hill=True, sun_y=1150, ground_col='#5d3f6e', seed=5, left_hand=None, right_hand=None,
               approach=0.0, tag_bg=None):
    """Two people facing each other on a hill. approach>0: they walk in from the sides during the first `approach` s."""
    def draw(cv, t, d):
        if hill: hill_bg(cv, key, sky, seed, sun_y=sun_y)
        else: use_bg(cv, key, sky, seed)
        ground(cv, 1560, hexc(ground_col))
        k = e_io(prog(t, 0.0, approach)) if approach > 0 else 1.0
        lx, rx = lerp(-120, 330, k), lerp(1200, 750, k)
        ph = t * 5 * (1 - 0.9 * k)
        person(cv, lx, 1700, 2.0, ph=ph, mouth=left_mouth, hand=left_hand, t=t, **(left or kita()))
        person(cv, rx, 1700, 2.0, ph=ph, d=-1, mouth=right_mouth, hand=right_hand, t=t, **(right or dia()))
        if hearts:
            for i in range(8):
                life = (t * 0.55 + i / 8) % 1
                heart(cv, lerp(420, 650, life), 1180 - math.sin(life * math.pi) * 220 + math.sin(i) * 30,
                      0.28 + 0.16 * math.sin(i * 1.3) ** 2, P['rose'], 0.95 * min(1, life * 6) * (1 - life ** 3))
        if tag: headline(cv, t, tag, tag_t0, bg=tag_bg)
    return draw


# ---------------------------------------------------------------- 3. three (or N) cards
def three_cards(title, cards, sky, key, times=(1.2, 2.6, 4.0), cols=None, seed=13, title_bg=None):
    """cards = [(label, icon_fn)], icon_fn(cv,cx,cy,sc,t). Cards pop one by one at `times`. 'Three suspects / options / types'."""
    cols = cols or [hexc('#7a5ca0'), hexc('#5b7aa8'), hexc('#5b8a7a')]
    xs = {1: [540], 2: [320, 760], 3: [190, 540, 890]}[len(cards)]
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        headline(cv, t, title, 0.2, bg=title_bg)
        for i, (label, icon) in enumerate(cards):
            p = pop(t, times[i])
            info_card(cv, xs[i], 1000, 320, 800, p, cols[i % len(cols)], label)
            if p > 0.5: icon(cv, xs[i], 1050, p, t)
    return draw


# ---------------------------------------------------------------- 4. gauge / meter
def gauge_scene(title, sky, key, level_fn, label=None, seed=9, subject=None):
    """Big meter whose needle follows level_fn(t) in 0..1. subject(cv,t) draws something below (person, city...)."""
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        headline(cv, t, title, 0.2)
        gauge(cv, 540, 860, 330, level_fn(t), t)
        if label: cv.text(label, 540, 920, 52, P['cream'], pop(t, 0.6), 1)
        if subject: subject(cv, t)
    return draw


# ---------------------------------------------------------------- 5. big statement / number
def big_stat(big, small, sky, key, col=None, seed=21):
    """One huge word or number with a small caption. Only use figures that appear in the script."""
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        k = pop(t, 0.3, 0.6)
        cv.fcircle(540, 900, 380 * k, col or P['coral'], 12, 0.2, 0.12)
        cv.text(big, 540, 880, 190, P['cream'], 1, k)
        cv.tag(small, 540, 1300, 54, sc=pop(t, 0.9))
        for i in range(6):
            sparkle(cv, 540 + math.cos(t * 1.5 + i * 1.05) * 430, 900 + math.sin(t * 1.5 + i * 1.05) * 380, 16, P['cream'], 0.8 * k, t)
    return draw


# ---------------------------------------------------------------- 6. numbered steps
def steps_list(title, items, sky, key, t0=0.9, dt=0.9, seed=17):
    """items = ['LABEL', ...] (max 5). Each row slides in with a numbered badge."""
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        headline(cv, t, title, 0.2)
        for i, it in enumerate(items):
            p = pop(t, t0 + i * dt)
            y = 600 + i * 230
            cv.badge(i + 1, 170, y, 66, p)
            cv.tag(it, 560 + (1 - p) * 500, y, 50, sc=1, a=min(1, p * 2))
    return draw


# ---------------------------------------------------------------- 7. bar chart
def bar_chart(title, labels, values, sky, key, colors=None, t0=0.8, show_values=False, seed=23):
    """values are relative (0..1 recommended). Bars grow upward with overshoot. show_values prints value text."""
    colors = colors or [P['coral'], P['teal'], P['sand'], P['leaf'], P['sky']]
    n = len(values); gap = 960 / n; bw = gap * 0.6
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        headline(cv, t, title, 0.2)
        cv.rect(60, 1400, 960, 10, P['cream'], 0.7)
        for i, (lab, v) in enumerate(zip(labels, values)):
            g = e_back(prog(t, t0 + i * 0.35, t0 + i * 0.35 + 0.8))
            h = 800 * v * g
            x = 60 + gap * (i + 0.5)
            c = colors[i % len(colors)]
            cv.rect(x - bw / 2, 1400 - h, bw, h, c)
            cv.rect(x, 1400 - h, bw / 2, h, shade(c, -0.14))
            cv.poly([(x - bw / 2, 1400 - h), (x + bw / 2, 1400 - h), (x + bw / 2 - 20, 1400 - h - 20), (x - bw / 2 + 20, 1400 - h - 20)], shade(c, 0.2))
            cv.text(lab, x, 1470, 36, P['cream'], 1, 1)
            if show_values: cv.text(str(v), x, 1400 - h - 50, 44, P['cream'], min(1, g), 1)
    return draw


# ---------------------------------------------------------------- 8. cause -> effect chain
def cause_chain(title, nodes, sky, key, t0=0.9, dt=1.2, seed=19):
    """nodes = [(label, icon_fn)] stacked top-to-bottom with arrows between (2-4 nodes)."""
    n = len(nodes); step = 1100 / n
    def draw(cv, t, d):
        use_bg(cv, key, sky, seed)
        headline(cv, t, title, 0.2)
        for i, (lab, icon) in enumerate(nodes):
            p = pop(t, t0 + i * dt)
            y = 560 + step * i + step * 0.4
            cv.poly(ngon(300, y, 140 * p, 8, 0.39), P['navy'], 0.35)
            if p > 0.4: icon(cv, 300, y, 0.8 * p, t)
            cv.tag(lab, 760, y, 46, sc=p, pad=26)
            if i < n - 1:
                a = prog(t, t0 + i * dt + 0.5, t0 + i * dt + 1.0)
                if a > 0: harrow(cv, 300, y + 150, 300, y + 150 + (step - 300) * a + 40, 16, P['cream'], a)
    return draw


# ---------------------------------------------------------------- 9. split compare (A | B with sliding divider)
def split_compare(title, left_label, right_label, left_fn, right_fn, split_t=(0.6, 2.0), sky=None, key='cmp'):
    """left_fn/right_fn are normal draw(cv,t,d) functions. Divider sweeps from left to centre; both halves labelled."""
    def draw(cv, t, d):
        left_fn(cv, t, d)
        tmp = Cv(np.zeros_like(cv.im)); right_fn(tmp, t, d)
        x = int(lerp(W, 540, e_io(prog(t, *split_t))))
        mask = np.zeros((H, W), np.uint8); mask[:, x:] = 255
        np.copyto(cv.im, tmp.im, where=mask[:, :, None] > 0)
        cv.rect(x - 5, 0, 10, H, P['cream'])
        headline(cv, t, title, 0.2)
        cv.tag(left_label, 270, 400, 44, sc=pop(t, split_t[1]))
        cv.tag(right_label, 810, 400, 44, sc=pop(t, split_t[1] + 0.2), bg=P['coral'])
    return draw
