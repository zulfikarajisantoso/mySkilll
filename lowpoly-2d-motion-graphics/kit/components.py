"""Reusable story components (proven in two shipped videos). Import with:  from components import *
Every function draws onto a Cv `cv` and is a pure function of time `t` (seconds). Colours come from P[...] so
themes.apply_theme() re-skins everything without touching geometry."""
import math
from lpkit import *


# ----------------------------------------------------------------- layout helpers
def headline(cv, t, text, t0=0.25, y=250, size=50, bg=None, fg=None, x=540):
    """Standard top label (safe area: y~250). Pops with overshoot. ALWAYS short, words taken from the script."""
    cv.tag(text, x, y, size, bg=P['plum'] if bg is None else bg, fg=fg, sc=pop(t, t0))


def numbered_headline(cv, t, n, text, t0=0.2, size=48):
    """Badge + tag, used for 'Tersangka 1/2/3' style numbered sections."""
    cv.badge(n, 150, 262, 58, pop(t, t0))
    cv.tag(text, 585, 262, size, sc=pop(t, t0 + 0.12))


def ground(cv, y, col):
    cv.rect(0, y, W, H - y, col)
    cv.rect(0, y, W, 24, shade(col, 0.14))


def scroll_items(span, spacing, scroll, fn):
    """Call fn(x, i) for repeating items that wrap around while `scroll` increases (parallax strips)."""
    for i in range(int(span // spacing) + 1):
        fn((i * spacing - scroll) % span - spacing, i)


def hill_bg(cv, key, stops, seed, sun_y=None, hills=((hexc('#c77d9a'), 1260), (hexc('#9a6a8e'), 1360), (hexc('#6d4f7d'), 1450))):
    """Sunset/sunrise backdrop: gradient + optional sun halo + 3 layered low-poly hills."""
    use_bg(cv, key, stops, seed)
    if sun_y is not None:
        cv.circle(540, sun_y, 330, hexc('#ffd9a8'), 0.18, 12)
        cv.circle(540, sun_y, 220, hexc('#ffd9a8'), 0.28, 12)
        cv.fcircle(540, sun_y, 140, hexc('#ffe3b3'), 12, 0.2, 0.06)
    for i, (c, y) in enumerate(hills):
        pts = [(0, y + 80)] + [(x, y - 70 * math.sin(x / 260 + i * 2) - 40 * math.sin(x / 90 + i)) for x in range(0, W + 91, 90)] + [(W, y + 80), (W, H), (0, H)]
        cv.poly(pts, c)


def street_bg(cv, key, stops, t, spd=0.0, far=hexc('#8d9fc0'), near=hexc('#76879f'), road=hexc('#5a6275')):
    """City street: 2 skyline layers + pavement + dashed lane. spd>0 scrolls (use with a walking person)."""
    use_bg(cv, key, stops, 11)
    skyline(cv, 1380, t * spd * 0.3, far, 221, 260, 620, 120, 200, windows=True, lit=0.25)
    skyline(cv, 1450, t * spd * 0.6, near, 222, 140, 330, 110, 190)
    ground(cv, 1450, hexc('#7d8798'))
    cv.rect(0, 1600, W, 320, road)
    for i in range(6): cv.rect((i * 240 - t * spd) % 1500 - 200, 1760, 130, 14, P['cream'], 0.6)


# ----------------------------------------------------------------- emotion / abstract icons
def heart(cv, x, y, s, col=None, a=1.0):
    col = P['rose'] if col is None else col
    if s <= 0.02: return
    u = 52 * s
    pts = [(0, 0.92), (-1.0, -0.1), (-0.96, -0.62), (-0.55, -0.92), (0, -0.52), (0.55, -0.92), (0.96, -0.62), (1.0, -0.1)]
    F = lambda L: [(x + px * u, y + py * u) for px, py in L]
    cv.poly(F(pts), col, a)
    cv.poly(F([pts[0], pts[1], pts[2], pts[3], pts[4], (0, 0.1)]), shade(col, 0.16), a)
    cv.poly(F([pts[4], pts[5], pts[6], (0.4, -0.35)]), shade(col, 0.1), a)


def broken_heart(cv, x, y, s, gap, col=None, fall=0.0):
    """Two jagged halves; animate gap 6->50 then fall 0->400."""
    col = P['rose'] if col is None else col
    u = 52 * s
    L = [(0, 0.92), (-1.0, -0.1), (-0.96, -0.62), (-0.55, -0.92), (0, -0.52), (-0.1, -0.2), (0.12, 0.1), (-0.08, 0.4)]
    R = [(-0.08, 0.4), (0.12, 0.1), (-0.1, -0.2), (0, -0.52), (0.55, -0.92), (0.96, -0.62), (1.0, -0.1), (0, 0.92)]
    cv.poly([(x - gap + px * u, y + fall + py * u) for px, py in L], col)
    cv.poly([(x - gap + px * u, y + fall + py * u) for px, py in L[:5]] + [(x - gap - 0.05 * u, y + fall)], shade(col, 0.16))
    cv.poly([(x + gap + px * u, y + fall * 1.3 + py * u) for px, py in R], shade(col, -0.12))


def hearts_up(cv, x, y, t, n=6, spread=120, col=None, rise=300, sz=0.3):
    for i in range(n):
        life = (t * 0.45 + i / n) % 1
        heart(cv, x + math.sin(i * 2.1 + t * 2) * spread, y - life * rise, sz * (0.6 + 0.6 * math.sin(i)) ** 2 + 0.12, col, 0.9 * (1 - life))


def sparkle(cv, x, y, r, col, a=1.0, rot=0.0):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.32
        pts.append((x + rr * math.cos(rot + i * math.pi / 4), y + rr * math.sin(rot + i * math.pi / 4)))
    cv.poly(pts, col, a)


def raincloud(cv, x, y, s, t, col=None, rain=1.0):
    col = hexc('#6d7893') if col is None else col
    cloud(cv, x, y, s * 1.2, col, 1)
    for i in range(10):
        life = (t * 1.4 + i * 0.37) % 1
        px = x - 110 * s + i * 24 * s
        cv.limb((px, y + 50 * s + life * 330 * s), (px - 8, y + 50 * s + life * 330 * s + 34), 6, hexc('#a9c4e8'), a=rain * (1 - life))


def balloon(cv, x, y, r, col, t, label=None, str_to=None):
    """Inflatable metaphor (expectation, hype, pressure...). label is scaled with r."""
    kx, ky = x, y + r * 1.18
    if str_to:
        mid = ((kx + str_to[0]) / 2 + math.sin(t * 2) * 14, (ky + str_to[1]) / 2)
        pts = [(lerp(lerp(kx, mid[0], u), lerp(mid[0], str_to[0], u), u), lerp(lerp(ky, mid[1], u), lerp(mid[1], str_to[1], u), u)) for u in [i / 12 for i in range(13)]]
        cv.polyline(pts, 4, P['cream'], 0.9)
    cv.poly([(kx - r * 0.14, ky + r * 0.14), (kx + r * 0.14, ky + r * 0.14), (kx, ky - r * 0.1)], shade(col, -0.2))
    cv.fcircle(x, y, r, col, 10, 0.3, 0.18)
    cv.poly([(x - r * 0.5, y - r * 0.55), (x - r * 0.2, y - r * 0.75), (x - r * 0.25, y - r * 0.4)], P['white'], 0.35)
    if label: cv.text(label, x, y + r * 0.05, 44, P['cream'], 1, r / 175)


def clock(cv, cx, cy, r, ang):
    """Analog clock; ang = minute-hand angle in radians (0 = 12 o'clock)."""
    cv.fcircle(cx, cy, r + 12, P['plum'], 12, 0.1, 0.1)
    cv.fcircle(cx, cy, r, P['warmw'], 12, 0.1, 0.06)
    for i in range(12):
        a = i * math.pi / 6
        cv.limb((cx + (r - 8) * math.sin(a), cy - (r - 8) * math.cos(a)), (cx + (r - 28) * math.sin(a), cy - (r - 28) * math.cos(a)), 6, P['plum'])
    cv.limb((cx, cy), (cx + (r - 36) * math.sin(ang), cy - (r - 36) * math.cos(ang)), 9, P['rose'])
    cv.limb((cx, cy), (cx + (r * 0.5) * math.sin(ang / 12), cy - (r * 0.5) * math.cos(ang / 12)), 12, P['plum'])
    cv.circle(cx, cy, 12, P['plum'], 1, 6)


def gauge(cv, cx, cy, r, level, t=0):
    """Semicircle meter, level 0..1 (green -> red). Great for 'amount', 'speed', 'expectation', 'risk'."""
    for i in range(12):
        a0 = math.pi + i * math.pi / 12; a1 = a0 + math.pi / 12
        col = mix(P['teal'], P['red'], i / 11)
        cv.poly([(cx + r * math.cos(a0), cy + r * math.sin(a0)), (cx + r * math.cos(a1), cy + r * math.sin(a1)),
                 (cx + (r - 56) * math.cos(a1), cy + (r - 56) * math.sin(a1)), (cx + (r - 56) * math.cos(a0), cy + (r - 56) * math.sin(a0))], col)
    ang = math.pi + math.pi * (0.04 + 0.92 * level)
    cv.limb((cx, cy), (cx + (r - 14) * math.cos(ang), cy + (r - 14) * math.sin(ang)), 14, P['cream'], 5)
    cv.circle(cx, cy, 24, P['cream'], 1, 8)


def info_card(cv, cx, cy, w, h, sc, col, label):
    """Chamfered card with header label (pop with sc). Put persons/icons inside afterwards."""
    if sc <= 0.02: return
    hw, hh = w / 2 * sc, h / 2 * sc
    cv.poly([(cx - hw + 8, cy - hh + 12), (cx + hw + 8, cy - hh + 12), (cx + hw + 8, cy + hh + 12), (cx - hw + 8, cy + hh + 12)], (0, 0, 0), 0.2)
    cv.poly([(cx - hw, cy - hh + 26), (cx - hw + 26, cy - hh), (cx + hw - 26, cy - hh), (cx + hw, cy - hh + 26), (cx + hw, cy + hh), (cx - hw, cy + hh)], col)
    cv.poly([(cx - hw, cy - hh + 26), (cx - hw + 26, cy - hh), (cx + hw - 26, cy - hh), (cx + hw, cy - hh + 26), (cx + hw, cy), (cx - hw, cy)], shade(col, 0.1))
    cv.text(label, cx, cy - hh + 60 * sc, 40, P['cream'], 1, sc)


def tank(cv, x, y, level, sc=1.0):
    """Storage tank filling with a hot colour (heat, money, energy, data...). level 0..1."""
    if sc <= 0.02: return
    w, h = 200 * sc, 300 * sc
    cv.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], hexc('#cfe3ea'))
    fh = (h - 20) * level
    c = mix(P['orange'], P['red'], level)
    cv.poly([(x - w / 2 + 10, y - 10 - fh), (x + w / 2 - 10, y - 10 - fh), (x + w / 2 - 10, y - 10), (x - w / 2 + 10, y - 10)], c)
    cv.poly([(x, y - 10 - fh), (x + w / 2 - 10, y - 10 - fh), (x + w / 2 - 10, y - 10), (x, y - 10)], shade(c, -0.12))
    cv.poly([(x - w / 2 - 6, y - h), (x + w / 2 + 6, y - h), (x + w / 2 - 20, y - h - 40 * sc), (x - w / 2 + 20, y - h - 40 * sc)], hexc('#8aa7b3'))


def cross(cv, x, y, r, w=22, a=1.0, col=None):
    """Red X: 'does not work / forbidden'."""
    col = P['red'] if col is None else col
    cv.polyline([(x - r, y - r), (x + r, y + r)], w, col, a)
    cv.polyline([(x + r, y - r), (x - r, y + r)], w, col, a)


def checkmark(cv, x, y, r, w=22, a=1.0, col=None):
    col = P['leaf'] if col is None else col
    cv.polyline([(x - r, y), (x - r * 0.3, y + r * 0.7), (x + r, y - r * 0.7)], w, col, a)


def tree_icon(cv, x, y, h, col=None, sc=1.0):
    tree(cv, x, y, h, col, 0.0, sc)
