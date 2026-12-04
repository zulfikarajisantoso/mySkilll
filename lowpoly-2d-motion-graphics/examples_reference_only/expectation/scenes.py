# ============================================================================================
# REFERENCE ONLY - DO NOT COPY, DO NOT REUSE ITS TOPIC, METAPHORS, LABELS, CAST ROLES OR PALETTE.
# Study HOW scenes are built (layout, layering, timing, motion). All CONTENT must come from the NEW script.
# ============================================================================================
"""Scenes for 'Kenapa orang tersayang paling sering mengecewakan'. Timing from WAV pause analysis."""
import math
from lpkit import *

ROSE = hexc('#e5658a'); PLUM = hexc('#4a3a6b'); LAV = hexc('#b9a7e0'); PEACH = hexc('#ffb88c')
GOLD = hexc('#f6c177'); SLATE = hexc('#5b6b8c'); MIST = hexc('#9fb0cc'); WARMW = hexc('#fff3dc')
KITA = dict(shirt=P['teal'], pants=P['deep'], hair=P['navy'])
DIA = dict(shirt=ROSE, pants=hexc('#5a3d5c'), hair=hexc('#5a3a2a'), skin=hexc('#e0b074'))
ORG = dict(shirt=hexc('#8a7fb0'), pants=hexc('#3b4252'), hair=hexc('#2b2b3a'), skin=hexc('#d9a066'))


def tg(cv, t, txt, t0, y=250, size=50, bg=None, fg=None, x=540):
    cv.tag(txt, x, y, size, bg=PLUM if bg is None else bg, fg=fg, sc=pop(t, t0))


def ground2(cv, y, col):
    cv.rect(0, y, W, H - y, col)
    cv.rect(0, y, W, 24, shade(col, 0.14))


def heart(cv, x, y, s, col=None, a=1.0):
    col = ROSE if col is None else col
    if s <= 0.02: return
    u = 52 * s
    pts = [(0, 0.92), (-1.0, -0.1), (-0.96, -0.62), (-0.55, -0.92), (0, -0.52), (0.55, -0.92), (0.96, -0.62), (1.0, -0.1)]
    F = lambda L: [(x + px * u, y + py * u) for px, py in L]
    cv.poly(F(pts), col, a)
    cv.poly(F([pts[0], pts[1], pts[2], pts[3], pts[4], (0, 0.1)]), shade(col, 0.16), a)
    cv.poly(F([pts[4], pts[5], pts[6], (0.4, -0.35)]), shade(col, 0.1), a)


def broken_heart(cv, x, y, s, gap, col=None, fall=0.0):
    col = ROSE if col is None else col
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


def raincloud(cv, x, y, s, t, col=None, rain=1.0):
    col = hexc('#6d7893') if col is None else col
    cloud(cv, x, y, s * 1.2, col, 1)
    for i in range(10):
        life = (t * 1.4 + i * 0.37) % 1
        px = x - 110 * s + i * 24 * s
        cv.limb((px, y + 50 * s + life * 330 * s), (px - 8, y + 50 * s + life * 330 * s + 34), 6, hexc('#a9c4e8'), a=rain * (1 - life))


def balloon(cv, x, y, r, col, t, label=None, str_to=None):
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
    cv.fcircle(cx, cy, r + 12, PLUM, 12, 0.1, 0.1)
    cv.fcircle(cx, cy, r, WARMW, 12, 0.1, 0.06)
    for i in range(12):
        a = i * math.pi / 6
        cv.limb((cx + (r - 8) * math.sin(a), cy - (r - 8) * math.cos(a)), (cx + (r - 28) * math.sin(a), cy - (r - 28) * math.cos(a)), 6, PLUM)
    cv.limb((cx, cy), (cx + (r - 36) * math.sin(ang), cy - (r - 36) * math.cos(ang)), 9, ROSE)
    cv.limb((cx, cy), (cx + (r * 0.5) * math.sin(ang / 12), cy - (r * 0.5) * math.cos(ang / 12)), 12, PLUM)
    cv.circle(cx, cy, 12, PLUM, 1, 6)


def gauge(cv, cx, cy, r, level, t=0):
    for i in range(12):
        a0 = math.pi + i * math.pi / 12; a1 = a0 + math.pi / 12
        col = mix(P['teal'], P['red'], i / 11)
        cv.poly([(cx + r * math.cos(a0), cy + r * math.sin(a0)), (cx + r * math.cos(a1), cy + r * math.sin(a1)),
                 (cx + (r - 56) * math.cos(a1), cy + (r - 56) * math.sin(a1)), (cx + (r - 56) * math.cos(a0), cy + (r - 56) * math.sin(a0))], col)
    ang = math.pi + math.pi * (0.04 + 0.92 * level)
    cv.limb((cx, cy), (cx + (r - 14) * math.cos(ang), cy + (r - 14) * math.sin(ang)), 14, P['cream'], 5)
    cv.circle(cx, cy, 24, P['cream'], 1, 8)


def sparkle(cv, x, y, r, col, a=1.0, rot=0.0):
    pts = []
    for i in range(8):
        rr = r if i % 2 == 0 else r * 0.32
        ang = rot + i * math.pi / 4
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    cv.poly(pts, col, a)


def hill_bg(cv, key, stops, seed, sun_y=None, hills=((hexc('#c77d9a'), 1260), (hexc('#9a6a8e'), 1360), (hexc('#6d4f7d'), 1450))):
    use_bg(cv, key, stops, seed)
    if sun_y is not None:
        cv.circle(540, sun_y, 330, hexc('#ffd9a8'), 0.18, 12)
        cv.circle(540, sun_y, 220, hexc('#ffd9a8'), 0.28, 12)
        cv.fcircle(540, sun_y, 140, hexc('#ffe3b3'), 12, 0.2, 0.06)
    for i, (c, y) in enumerate(hills):
        pts = [(0, y + 80)] + [(x, y - 70 * math.sin(x / 260 + i * 2) - 40 * math.sin(x / 90 + i)) for x in range(0, W + 91, 90)] + [(W, y + 80), (W, H), (0, H)]
        cv.poly(pts, c)


# ------------------------------------------------------------------ A0 intro
def a0(cv, t, d):
    hill_bg(cv, 'a0', [(0, hexc('#3b3566')), (0.5, hexc('#c4608a')), (1, hexc('#ffb88c'))], 3, sun_y=1180)
    ground2(cv, 1560, hexc('#5d3f6e'))
    k = e_io(prog(t, 0.2, 3.2))
    kx, dx = lerp(-120, 340, k), lerp(1200, 740, k)
    person(cv, kx, 1700, 1.9, ph=t * 5 * (1 - k * 0.9), mouth='smile', t=t, **KITA)
    person(cv, dx, 1700, 1.9, ph=t * 5 * (1 - k * 0.9), d=-1, mouth='smile', t=t, **DIA)
    p = 1 + 0.07 * math.sin(t * 5)
    heart(cv, 540, 850, 2.2 * p * e_out(prog(t, 0.5, 1.8)), ROSE)
    hearts_up(cv, 540, 1000, t, 7, 220, hexc('#ffc2d4'), 420, 0.3)


# ------------------------------------------------------------------ A1 sayang + percaya
def a1(cv, t, d):
    hill_bg(cv, 'a1', [(0, hexc('#5a4a8a')), (0.5, hexc('#e07a9a')), (1, hexc('#ffc9a0'))], 5, sun_y=1150)
    ground2(cv, 1560, hexc('#5d3f6e'))
    person(cv, 330, 1700, 2.0, mouth='smile', t=t, hand=(70, -190) if t > 3.2 else None, **KITA)
    person(cv, 750, 1700, 2.0, d=-1, mouth='smile', t=t, hand=(70, -190) if t > 3.2 else None, hand_b=(60, -170) if t > 3.2 else None, **DIA)
    if t < 3.2:
        for i in range(8):
            life = (t * 0.55 + i / 8) % 1
            x = lerp(420, 650, life); y = 1180 - math.sin(life * math.pi) * 220 + math.sin(i) * 30
            heart(cv, x, y, 0.28 + 0.16 * math.sin(i * 1.3) ** 2, ROSE, 0.95 * min(1, life * 6) * (1 - life ** 3))
        heart(cv, 330, 1150, 0.55 * (1 + 0.1 * math.sin(t * 6)), ROSE)
        tg(cv, t, 'PALING KITA SAYANG', 0.25)
    else:
        u = e_io(prog(t, 3.5, 5.0))
        hx = lerp(470, 610, u); hy = 1170 - math.sin(u * math.pi) * 160
        cv.circle(hx, hy, 70, GOLD, 0.22 + 0.1 * math.sin(t * 6), 10)
        heart(cv, hx, hy, 0.62, GOLD)
        for i in range(4):
            sparkle(cv, hx + math.cos(t * 2 + i * 1.6) * 90, hy + math.sin(t * 2 + i * 1.6) * 90, 14, P['cream'], 0.8, t)
        tg(cv, t, 'PALING KITA PERCAYA', 3.3, bg=hexc('#7a5ca0'))


# ------------------------------------------------------------------ A2 kecewa
def a2(cv, t, d):
    use_bg(cv, 'a2', [(0, hexc('#3e4768')), (0.6, hexc('#6a7596')), (1, hexc('#8b94b0'))], 7)
    skyline(cv, 1480, 0, hexc('#586184'), 201, 200, 520, 110, 190)
    ground2(cv, 1560, hexc('#4a5270'))
    raincloud(cv, 330, 760, 1.5, t)
    px = 750 + e_in(prog(t, 0.8, 4.0)) * 520
    person(cv, 330, 1700, 2.0, mouth='sad', sweat=1, t=t, **KITA)
    person(cv, px, 1700, 1.9 - 0.4 * prog(t, 0.8, 4.0), ph=t * 5.5, d=1, mouth='flat', t=t, **DIA)
    g = e_out(prog(t, 1.2, 2.4))
    if t < 1.2: heart(cv, 540, 1000, 2.0 * (1 + 0.05 * math.sin(t * 8)), ROSE)
    else:
        broken_heart(cv, 540, 1000, 2.0, 6 + 46 * g, fall=e_in(prog(t, 2.2, 4.0)) * 380)
    tg(cv, t, 'KECEWA', 1.4, bg=hexc('#3a2f55'))


# ------------------------------------------------------------------ A3 ekspektasi terlalu tinggi
def a3(cv, t, d):
    use_bg(cv, 'a3', [(0, hexc('#a8c8ff')), (0.55, hexc('#e6d0f5')), (1, hexc('#ffd6c4'))], 9)
    cloud(cv, 220 - t * 6, 520, 1.2); cloud(cv, 860 - t * 4, 900, 1.0)
    ground2(cv, 1560, hexc('#8fb78a'))
    gr = e_out(prog(t, 1.2, 4.6))
    r = lerp(70, 250, gr)
    by = lerp(1100, 560, e_out(prog(t, 1.2, 5.0)))
    handp = (330 + 70 * 2.0, 1700 - 190 * 2.0)
    pul = 1 + 0.02 * math.sin(t * 6)
    balloon(cv, 540 + math.sin(t * 1.5) * 20, by, r * pul, ROSE, t, 'EKSPEKTASI' if r > 120 else None, handp)
    person(cv, 330, 1700, 2.0, mouth='smile', hand=(70, -190), t=t, **KITA)
    # height ruler
    cv.rect(980, 420, 14, 1100, P['cream'], 0.5)
    for i in range(10): cv.rect(960, 420 + i * 110, 54, 6, P['cream'], 0.6)
    ay = lerp(1500, 520, gr)
    cv.poly([(940, ay), (900, ay - 30), (900, ay + 30)], ROSE)
    tg(cv, t, 'TERLALU TINGGI', 2.2, bg=ROSE)
    if t < 1.6:
        q = pop(t, 0.2)
        cv.text('?', 560, 700, 280, P['cream'], 1, q * (1 - prog(t, 1.2, 1.6)))


# ------------------------------------------------------------------ street helper
def street(cv, key, stops, t, spd=0.0):
    use_bg(cv, key, stops, 11)
    skyline(cv, 1380, t * spd * 0.3, hexc('#8d9fc0'), 221, 260, 620, 120, 200, windows=True, lit=0.25)
    skyline(cv, 1450, t * spd * 0.6, hexc('#76879f'), 222, 140, 330, 110, 190)
    ground2(cv, 1450, hexc('#7d8798'))
    cv.rect(0, 1600, W, 320, hexc('#5a6275'))
    for i in range(6): cv.rect((i * 240 - t * spd) % 1500 - 200, 1760, 130, 14, P['cream'], 0.6)


# ------------------------------------------------------------------ A4 orang asing
def a4(cv, t, d):
    street(cv, 'a4', [(0, hexc('#9fc3e8')), (1, hexc('#dfe6f3'))], t)
    u = prog(t, 0.6, 4.6)
    kx = lerp(150, 450, e_out(u) if u < 1 else 1)
    sx = lerp(1250, 150, prog(t, 0.6, 5.6))
    bump = 1 if abs(sx - kx) < 170 else 0
    jolt = 22 * bump
    person(cv, kx - jolt, 1730, 1.9, ph=t * 6 if u < 1 else 0, mouth='flat' if t > 3.9 else 'smile', t=t, **KITA)
    person(cv, sx, 1730, 1.9, ph=t * 6, d=-1, mouth='flat', **ORG)
    tg(cv, t, 'ORANG ASING', 0.3, bg=hexc('#5b4a8a'))
    if t > 4.0:
        cv.tag('KASAR / CUEK', 540, 1000, 56, bg=ROSE, sc=pop(t, 4.1))
        for i in range(3):
            cv.circle(kx - 40 + i * 30, 1000 - 380 - i * 14 + 0, 0, P['grey'], 1, 5)
        cloud(cv, kx - 60, 780, 0.7, hexc('#6d7893'), 1)
        for i in range(2): cv.polyline([(kx - 120 + i * 30, 760 + i * 20), (kx - 90 + i * 30, 790 + i * 20), (kx - 70 + i * 30, 750 + i * 20)], 6, P['cream'], 0.7)


# ------------------------------------------------------------------ A5 lima menit lupa kenapa
def a5(cv, t, d):
    street(cv, 'a5', [(0, hexc('#b0cbe8')), (1, hexc('#e6ecf6'))], t)
    person(cv, 540, 1730, 1.9, mouth='flat' if t < 3.2 else 'smile', t=t, **KITA)
    # clock 5 min
    clock(cv, 540, 760, 190, e_io(prog(t, 0.8, 3.3)) * math.pi * 0.5)
    tg(cv, t, '5 MENIT', 0.5, bg=hexc('#5b4a8a'))
    shrink = 1 - e_in(prog(t, 1.0, 3.3))
    if shrink > 0.02:
        cloud(cv, 540, 1060, 1.1 * shrink + 0.05, hexc('#6d7893'), 1)
        for i in range(2): cv.polyline([(480 + i * 40, 1050), (510 + i * 40, 1080), (530 + i * 40, 1040)], 6, P['cream'], shrink)
    if 3.2 < t < 4.6:
        k = prog(t, 3.2, 4.6)
        for i in range(8):
            a = i * math.pi / 4 + 0.3
            sparkle(cv, 540 + math.cos(a) * 200 * k, 1060 + math.sin(a) * 200 * k, 18 * (1 - k), P['cream'], 1 - k, a)
    if t > 3.3: cv.tag('LUPA', 540, 1250, 60, bg=hexc('#5b8a7a'), sc=pop(t, 3.4))
    q = pop(t, 4.6, 0.5)
    if q > 0:
        cv.fill(PLUM, 0.55 * q)
        cv.text('KENAPA?', 540, 960, 170, P['cream'], 1, q)


# ------------------------------------------------------------------ A6 tidak berharap
def a6(cv, t, d):
    street(cv, 'a6', [(0, hexc('#aebdd8')), (1, hexc('#e3e8f2'))], t, 0)
    person(cv, 300, 1730, 1.9, mouth='flat', t=t, **KITA)
    sx = lerp(1250, 300, prog(t, 0.2, 5.5))
    person(cv, sx, 1730, 1.5, ph=t * 6, d=-1, mouth='flat', **ORG)
    gauge(cv, 540, 860, 300, 0.0 + 0.01 * math.sin(t * 6))
    cv.text('HARAPAN', 540, 900, 52, P['cream'], pop(t, 0.8), 1)
    # deflated balloon
    bx, by = 300 + 70 * 1.9, 1730 - 190 * 1.9
    cv.poly([(bx, by), (bx + 40, by - 70), (bx + 30, by - 20)], hexc('#c88aa4'))
    tg(cv, t, 'NGGAK BERHARAP APA-APA', 1.2, size=44, bg=hexc('#5b4a8a'))


# ------------------------------------------------------------------ A7 pasangan, sahabat, keluarga
def card3(cv, cx, cy, w, h, sc, col, label, t):
    if sc <= 0.02: return
    hw, hh = w / 2 * sc, h / 2 * sc
    cv.poly([(cx - hw + 8, cy - hh + 12), (cx + hw + 8, cy - hh + 12), (cx + hw + 8, cy + hh + 12), (cx - hw + 8, cy + hh + 12)], (0, 0, 0), 0.2)
    cv.poly([(cx - hw, cy - hh + 26), (cx - hw + 26, cy - hh), (cx + hw - 26, cy - hh), (cx + hw, cy - hh + 26), (cx + hw, cy + hh), (cx - hw, cy + hh)], col)
    cv.poly([(cx - hw, cy - hh + 26), (cx - hw + 26, cy - hh), (cx + hw - 26, cy - hh), (cx + hw, cy - hh + 26), (cx + hw, cy), (cx - hw, cy)], shade(col, 0.1))
    cv.text(label, cx, cy - hh + 60 * sc, 40, P['cream'], 1, sc)


def a7(cv, t, d):
    use_bg(cv, 'a7', [(0, hexc('#4a3a6b')), (1, hexc('#b25a85'))], 13)
    tg(cv, t, 'TAPI BEDA CERITANYA', 0.2, bg=ROSE)
    ys = 1180
    p1 = pop(t, 1.5); p2 = pop(t, 4.0); p3 = pop(t, 6.0)
    card3(cv, 190, 1000, 320, 800, p1, hexc('#7a5ca0'), 'PASANGAN', t)
    card3(cv, 540, 1000, 320, 800, p2, hexc('#5b7aa8'), 'SAHABAT', t)
    card3(cv, 890, 1000, 320, 800, p3, hexc('#5b8a7a'), 'KELUARGA', t)
    if p1 > 0.5:
        person(cv, 140, 1340, 1.05 * p1, mouth='smile', t=t, **KITA); person(cv, 245, 1340, 1.05 * p1, d=-1, mouth='smile', t=t, **DIA)
        heart(cv, 192, 1000 + math.sin(t * 4) * 8, 0.9 * p1, ROSE)
    if p2 > 0.5:
        person(cv, 490, 1340, 1.05 * p2, mouth='big', hand=(60, -300), t=t, shirt=P['sand'], pants=P['deep'], hair=P['navy'])
        person(cv, 595, 1340, 1.05 * p2, d=-1, mouth='big', hand=(60, -300), t=t, shirt=P['sky'], pants=P['deep'], hair=hexc('#5a3a2a'))
        for i in range(3): sparkle(cv, 540 + math.cos(t * 3 + i * 2.1) * 70, 1050 + math.sin(t * 3 + i * 2.1) * 40, 14, GOLD, 0.9, t)
    if p3 > 0.5:
        person(cv, 835, 1340, 1.05 * p3, mouth='smile', t=t, shirt=P['orange'], pants=P['deep'], hair=hexc('#8a8a8a'))
        person(cv, 945, 1340, 1.05 * p3, d=-1, mouth='smile', t=t, shirt=P['sky'], pants=P['deep'], hair=hexc('#5a3a2a'))
        person(cv, 890, 1340, 0.5 * p3, mouth='big', t=t, shirt=P['sand'], pants=P['deep'], hair=P['navy'])
        heart(cv, 890, 1000 + math.sin(t * 4) * 8, 0.9 * p3, ROSE)


# ------------------------------------------------------------------ A8 membangun harapan
def a8(cv, t, d):
    use_bg(cv, 'a8', [(0, hexc('#5a4a8a')), (1, hexc('#e07a9a'))], 15)
    ground2(cv, 1560, hexc('#5d3f6e'))
    person(cv, 400, 1730, 2.3, mouth='smile', t=t, **KITA)
    heart(cv, 400 + 12, 1730 - 150 * 2.3, 0.45 * (1 + 0.15 * math.sin(t * 7)), ROSE)
    # thought bubble
    for i, (x, y, r) in enumerate(((470, 1060, 18), (520, 970, 30))): cv.circle(x, y, r * pop(t, 0.4 + i * 0.15), WARMW, 0.95, 8)
    cv.circle(640, 640, 320 * pop(t, 0.7), WARMW, 0.95, 10)
    n = int(prog(t, 1.0, 3.0) * 8)
    colors = [ROSE, GOLD, LAV, PEACH]
    for i in range(n):
        k = pop(t, 1.0 + i * 0.25, 0.3)
        w = 190 - i * 8
        cv.rect(640 - w / 2, 860 - i * 62 - (1 - k) * 40, w, 56, colors[i % 4], k)
        cv.rect(640 - w / 2, 860 - i * 62 - (1 - k) * 40, w, 12, P['white'], 0.25 * k)
    tg(cv, t, 'MEMBANGUN HARAPAN', 0.8, bg=ROSE)


# ------------------------------------------------------------------ A9 mengerti tanpa dijelaskan
def a9(cv, t, d):
    use_bg(cv, 'a9', [(0, hexc('#6a5aa0')), (1, hexc('#e29ab0'))], 17)
    ground2(cv, 1560, hexc('#5d3f6e'))
    person(cv, 280, 1700, 2.0, mouth='flat', t=t, **KITA)
    person(cv, 800, 1700, 2.0, d=-1, mouth='open' if t > 1.5 else 'flat', t=t, **DIA)
    # empty dashed speech bubble from kita
    for i in range(8):
        a = i * math.pi / 4 + t * 0.4
        if i % 2 == 0: cv.polyline([(380 + 90 * math.cos(a), 830 + 70 * math.sin(a)), (380 + 90 * math.cos(a + 0.5), 830 + 70 * math.sin(a + 0.5))], 6, P['cream'], 0.9)
    cv.text('...', 380, 830, 100, P['cream'], 0.9, 1)
    # mind waves
    for i in range(4):
        life = (t * 0.7 + i / 4) % 1
        x = lerp(330, 740, life)
        cv.polyline([(x, 700 - 80), (x + 24, 700 - 20), (x, 700 + 40), (x + 24, 700 + 100)], 8, GOLD, 0.9 * math.sin(life * math.pi))
    bulb = pop(t, 1.7)
    cv.circle(800 - 20, 560 - 0, 60 * bulb, GOLD, 1, 10)
    cv.rect(800 - 36, 600, 32 * bulb, 22, P['grey'])
    tg(cv, t, 'MENGERTI TANPA DIJELASKAN', 0.2, size=44)


# ------------------------------------------------------------------ A10 persis seperti kita
def a10(cv, t, d):
    use_bg(cv, 'a10', [(0, hexc('#8a6aa8')), (1, hexc('#f0a8a8'))], 19)
    ground2(cv, 1560, hexc('#6d4f7d'))
    person(cv, 300, 1700, 2.0, mouth='smile', hand=(80, -170), t=t, **KITA)
    person(cv, 780, 1700, 2.0, d=-1, mouth='flat', t=t, **DIA)
    # kita gives a flower-heart
    if t < 2.0:
        heart(cv, 300 + 80 * 2 + math.sin(t * 5) * 6, 1700 - 170 * 2 - 40, 0.55, ROSE)
    else:
        u = e_io(prog(t, 1.4, 2.6))
        heart(cv, lerp(460, 620, u), 1300 - math.sin(u * math.pi) * 100, 0.55, ROSE)
    # ghost expectation: dia gives back the same
    g = pop(t, 2.6)
    if g > 0:
        for i in range(10):
            a = i * 2 * math.pi / 10
            cv.polyline([(780 - 120 + 300 * 0 + 0, 0)] * 0 + [(560 + 200 * math.cos(a) * g, 880 + 150 * math.sin(a) * g), (560 + 200 * math.cos(a + 0.3) * g, 880 + 150 * math.sin(a + 0.3) * g)], 6, P['cream'], 0.9) if i % 2 == 0 else None
        heart(cv, 560, 880, 0.9 * g, ROSE, 0.55)
        cv.text('?', 560, 700, 120, P['cream'], 0.9, g)
    tg(cv, t, 'PERSIS SEPERTI KITA', 0.3, bg=ROSE)


# ------------------------------------------------------------------ A11 manusia biasa
def a11(cv, t, d):
    use_bg(cv, 'a11', [(0, hexc('#ffd9c0')), (1, hexc('#e7a4b2'))], 21)
    ground2(cv, 1560, hexc('#8a6a7a'))
    deflate = e_io(prog(t, 1.6, 3.2))
    ph = 380 * (1 - deflate)
    # pedestal
    if ph > 4:
        cv.poly([(380, 1640 - ph), (700, 1640 - ph), (730, 1640), (350, 1640)], hexc('#cfc3e0'))
        cv.poly([(540, 1640 - ph), (700, 1640 - ph), (730, 1640), (540, 1640)], hexc('#a99cc4'))
    base = 1640 - ph
    # glow behind
    cv.circle(540, base - 330, 360 * (1 - deflate), GOLD, 0.25 * (1 - deflate), 12)
    cv.poly([(430, base - 210), (330, base - 40), (560, base - 80), (540, base - 220)], hexc('#d64550'), 1 - deflate)
    person(cv, 540, base, 2.0, mouth='smile' if deflate < 0.5 else 'flat', t=t, hand=(55, -230) if deflate > 0.6 else None, **DIA)
    # halo drops
    hy = base - 640 + e_in(prog(t, 1.8, 2.8)) * 600
    if hy < base - 120: cv.polyline(ngon(540, hy, 80, 10), 12, GOLD, 1 - prog(t, 2.5, 2.9), True)
    if deflate > 0.6:
        cv.poly([(540 + 55 * 2 - 22, base - 210 * 1.0 - 70), (540 + 55 * 2 + 22, base - 280), (540 + 55 * 2 + 18, base - 215), (540 + 55 * 2 - 18, base - 215)], hexc('#8a5a3c'), pop(t, 2.4))
    heart(cv, 540, 380, 1.2 * (1 - 0.3 * deflate) * (1 + 0.05 * math.sin(t * 6)), ROSE, 0.9)
    tg(cv, t, 'MANUSIA BIASA', 1.7, bg=hexc('#7a5ca0'))


# ------------------------------------------------------------------ A12 hari buruk, ego, keterbatasan, nggak sadar
def a12(cv, t, d):
    use_bg(cv, 'a12', [(0, hexc('#5b6b8c')), (1, hexc('#b49ab8'))], 23)
    ground2(cv, 1560, hexc('#4a5270'))
    person(cv, 720, 1700, 2.0, d=-1, mouth='flat' if t < 4.2 else 'smile', t=t, **DIA)
    hx = 720
    if t < 1.2:
        pass
    tg(cv, t, 'HARI BURUK', 0.2, bg=hexc('#3a2f55')) if t < 1.3 else None
    tg(cv, t, 'EGO', 1.3, bg=hexc('#3a2f55')) if 1.3 <= t < 2.4 else None
    tg(cv, t, 'KETERBATASAN', 2.5, bg=hexc('#3a2f55')) if 2.4 <= t < 4.2 else None
    if t < 1.3:
        raincloud(cv, hx, 700, 1.3, t)
        pass
    if 1.4 < t < 3.1:
        pass
    # ego
    if 1.2 <= t < 2.4:
        k = pop(t, 1.2)
        cv.poly([(hx - 70 * k, 760), (hx - 40 * k, 690), (hx, 740), (hx + 40 * k, 690), (hx + 70 * k, 760)], GOLD)
        cv.text('EGO', hx, 800, 70, P['cream'], k, 1)
    if t >= 2.4 and t < 4.0:
        # battery low
        k = pop(t, 2.4)
        cv.rect(hx - 100 * k, 640, 200 * k, 90 * k, P['cream'])
        cv.rect(hx + 100 * k, 665, 20 * k, 40 * k, P['cream'])
        cv.rect(hx - 90 * k, 650, 40 * k, 70 * k, P['red'])
        cv.text('KETERBATASAN', hx - 150, 520, 44, P['cream'], k, 1)
    # kita on the left flinching
    flinch = prog(t, 5.6, 6.4)
    person(cv, 300, 1700, 2.0, mouth='sad' if flinch > 0 else 'smile', sweat=flinch, t=t, **KITA)
    if t >= 4.2:
        k = e_io(prog(t, 4.6, 6.2))
        sx = lerp(620, 380, k)
        tgp = [(sx, 1180), (sx - 30, 1130), (sx - 6, 1110), (sx - 28, 1060), (sx + 20, 1090), (sx + 8, 1115), (sx + 36, 1150)]
        cv.poly(tgp, P['red'], 1 - prog(t, 6.0, 6.5))
        for i in range(3): cv.text('♪', 720 + i * 40, 880 - i * 70 - (t * 40) % 60, 50, GOLD, 0.8, 1) if False else None
        if k >= 1: heart(cv, 320, 1430, 0.5, ROSE) if False else None
    if t >= 6.0:
        k = prog(t, 6.0, 7.4)
        broken_heart(cv, 290, 1330, 0.5, 4 + 14 * k, fall=0)
        cv.tag('NGGAK SADAR', 540, 250, 52, bg=hexc('#3a2f55'), sc=pop(t, 4.4)) if False else None
    if t >= 4.2:
        cv.tag('NGGAK SADAR', 540, 250, 52, bg=PLUM, sc=pop(t, 4.4))
        for i in range(3):
            life = (t * 0.6 + i / 3) % 1
            cv.circle(780 + math.sin(life * 6 + i) * 30, 900 - life * 200, 12, P['cream'], 0.8 * (1 - life), 6)


# ------------------------------------------------------------------ A13 perbuatan menyakitkan
def a13(cv, t, d):
    use_bg(cv, 'a13', [(0, hexc('#4a5578')), (1, hexc('#8a7a9e'))], 25)
    ground2(cv, 1560, hexc('#3f4766'))
    person(cv, 460, 1700, 2.3, mouth='sad', sweat=1, t=t, **KITA)
    raincloud(cv, 460, 640, 1.0, t, rain=0.6)
    k = pop(t, 0.6)
    heart(cv, 460 + 8, 1700 - 150 * 2.3, 0.55 * k, ROSE)
    # thorn
    u = e_out(prog(t, 1.6, 2.6))
    tx = lerp(1100, 560, u)
    cv.poly([(tx, 1350), (tx + 220, 1318), (tx + 220, 1382)], hexc('#cdd3e0'))
    cv.poly([(tx + 220, 1318), (tx + 300, 1300), (tx + 280, 1350), (tx + 300, 1400), (tx + 220, 1382)], P['coral'])
    if u > 0.9:
        for i in range(6):
            a = i * math.pi / 3
            sparkle(cv, 480 + math.cos(a) * 80, 1350 + math.sin(a) * 80, 12, P['cream'], 0.9, a)
    tg(cv, t, 'BUKAN CUMA PERBUATAN', 0.3, size=44, bg=hexc('#3a2f55'))


# ------------------------------------------------------------------ A14 jurang harapan vs kenyataan
def a14(cv, t, d):
    use_bg(cv, 'a14', [(0, hexc('#2f3358')), (0.6, hexc('#6a5a8e')), (1, hexc('#c88a9e'))], 27)
    gap = 60 + e_io(prog(t, 0.8, 5.0)) * 300
    lx = 520 - gap / 2; rx = 520 + gap / 2 + 40
    # abyss
    cv.poly([(lx, 1250), (rx, 1330), (rx, H), (lx, H)], hexc('#14172e'))
    for i in range(6):
        cv.polyline([(lx + 20, 1500 + i * 70), (rx - 20, 1480 + i * 70)], 4, hexc('#2a2f55'), 0.7)
    cv.poly([(0, 1250), (lx, 1250), (lx - 40, H), (0, H)], hexc('#6f5a85'))
    cv.poly([(0, 1250), (lx, 1250), (lx - 10, 1290), (0, 1300)], hexc('#9a84b0'))
    cv.poly([(rx, 1330), (W, 1330), (W, H), (rx + 40, H)], hexc('#5a4a70'))
    cv.poly([(rx, 1330), (W, 1330), (W, 1370), (rx, 1370)], hexc('#8a76a0'))
    # dream castle on left (HARAPAN), glow
    cv.circle(200, 900, 260, GOLD, 0.14 + 0.04 * math.sin(t * 3), 12)
    for x, h in ((110, 260), (200, 340), (290, 220)):
        cv.rect(x - 40, 1250 - h, 80, h, hexc('#f0c8a0')); cv.poly([(x - 48, 1250 - h), (x + 48, 1250 - h), (x, 1250 - h - 70)], ROSE)
        cv.rect(x - 8, 1250 - h + 60, 16, 30, GOLD)
    person(cv, lx - 110, 1250, 1.8, mouth='sad', hand=(60, -190), t=t, **KITA)
    # right: plain small hut
    house(cv, rx + 40, 1330, 200, 140, hexc('#c9b8a8'), hexc('#7a6a8a'))
    person(cv, rx + 330, 1330, 1.3, d=-1, mouth='flat', **DIA)
    cv.tag('HARAPAN', 200, 1100, 38, bg=ROSE, sc=pop(t, 0.5), pad=18)
    cv.tag('KENYATAAN', 800, 1000, 38, bg=SLATE, sc=pop(t, 1.0), pad=18)
    tg(cv, t, 'JURANG', 1.2, bg=hexc('#14172e'), fg=GOLD)


# ------------------------------------------------------------------ A15 mereka tetap sayang
def a15(cv, t, d):
    hill_bg(cv, 'a15', [(0, hexc('#4a3a7a')), (0.5, hexc('#e07a9a')), (1, hexc('#ffc9a0'))], 29, sun_y=1180)
    ground2(cv, 1560, hexc('#5d3f6e'))
    person(cv, 300, 1700, 2.0, mouth='smile', t=t, **KITA)
    person(cv, 760, 1700, 2.0, d=-1, mouth='smile', hand=(70, -180), t=t, **DIA)
    p = pop(t, 0.6)
    hx, hy = 760 - 70 * 2.0, 1700 - 180 * 2.0 - 10
    cv.circle(hx, hy - 20, 110 * p, GOLD, 0.25 + 0.08 * math.sin(t * 6), 10)
    heart(cv, hx, hy - 20, 0.7 * p * (1 + 0.06 * math.sin(t * 6)), ROSE)
    hearts_up(cv, hx, hy - 60, t, 5, 80, hexc('#ffc2d4'), 300, 0.25)
    tg(cv, t, 'MEREKA TETAP SAYANG', 0.5, bg=ROSE)


# ------------------------------------------------------------------ A16 cara mencintai vs skenario
def a16(cv, t, d):
    use_bg(cv, 'a16', [(0, hexc('#6a5aa0')), (1, hexc('#f0b0a0'))], 31)
    ground2(cv, 1560, hexc('#6d4f7d'))
    person(cv, 280, 1700, 2.0, mouth='smile', t=t, **KITA)
    # scenario panel in head (storyboard)
    sc = pop(t, 3.2)
    if sc > 0:
        cv.circle(300, 1000, 14 * sc, WARMW, 0.95, 8); cv.circle(380, 900, 24 * sc, WARMW, 0.95, 8)
        x0, y0, w_, h_ = 200, 360, 560, 480
        pts = [(x0 + 540 * (1 - sc) / 2, y0 + 240 * (1 - sc)), (x0 + w_ - 540 * (1 - sc) / 2, y0 + 240 * (1 - sc)), (x0 + w_ - 540 * (1 - sc) / 2, y0 + h_ - 240 * (1 - sc)), (x0 + 540 * (1 - sc) / 2, y0 + h_ - 240 * (1 - sc))]
        cv.poly(pts, WARMW, 0.96)
        if sc > 0.8:
            cv.text('SKENARIO', 480, y0 + 52, 44, PLUM, 1, 1)
            for i in range(4):
                cv.rect(250, y0 + 110 + i * 80, 40, 40, PLUM)
                cv.polyline([(256, y0 + 130 + i * 80), (268, y0 + 144 + i * 80), (284, y0 + 118 + i * 80)], 6, P['cream'], 1)
                cv.rect(320, y0 + 122 + i * 80, 380 - (i % 2) * 60, 16, MIST)
    # dia arrives with a different gesture: a blanket / tea cup
    dx = lerp(1250, 700, e_out(prog(t, 0.2, 2.6)))
    person(cv, dx, 1700, 2.0, ph=t * 6 if t < 2.6 else 0, d=-1, mouth='smile', hand=(70, -170), t=t, **DIA)
    if t > 1.0:
        cx, cy = dx - 70 * 2.0, 1700 - 170 * 2.0
        cv.poly([(cx - 36, cy - 20), (cx + 36, cy - 20), (cx + 28, cy + 50), (cx - 28, cy + 50)], P['cream'])
        cv.poly([(cx + 36, cy - 6), (cx + 62, cy - 6), (cx + 62, cy + 24), (cx + 32, cy + 24)], P['cream'], 0.9)
        for i in range(3):
            life = (t * 0.8 + i / 3) % 1
            cv.polyline([(cx - 16 + i * 16 + math.sin(t * 4 + i) * 6, cy - 30 - life * 70), (cx - 16 + i * 16, cy - 50 - life * 70)], 8, P['cream'], 0.6 * (1 - life))
        heart(cv, cx, cy - 130 - math.sin(t * 4) * 6, 0.35, ROSE)
    cv.tag('CARA MEREKA MENCINTAI', 540, 250, 44, bg=ROSE, sc=pop(t, 0.3)) if t < 3.2 else tg(cv, t, 'TIDAK SESUAI SKENARIO', 3.3, size=44, bg=PLUM)


# ------------------------------------------------------------------ A17 turunkan ekspektasi
def a17(cv, t, d):
    use_bg(cv, 'a17', [(0, hexc('#9fb8e8')), (0.55, hexc('#e8c8e0')), (1, hexc('#ffd9c4'))], 33)
    cloud(cv, 220 - t * 6, 560, 1.2); cloud(cv, 860 - t * 4, 880, 1.0)
    ground2(cv, 1560, hexc('#8fb78a'))
    low = e_io(prog(t, 3.0, 5.4))
    by = lerp(560, 960, low); r = lerp(250, 190, low)
    handp = (330 + 70 * 2.0, 1700 - 160 * 2.0)
    balloon(cv, 560, by, r, ROSE, t, 'EKSPEKTASI', handp)
    person(cv, 330, 1700, 2.0, mouth='smile', hand=(70, -160), hand_b=(30, -120), t=t, **KITA)
    pulse = 1 + 0.08 * math.sin(t * 5)
    cv.circle(330, 1700 - 150 * 2.0, 70 * pulse, GOLD, 0.28, 10)
    heart(cv, 330 + 12, 1700 - 150 * 2.0, 0.62 * pulse, ROSE)
    hearts_up(cv, 330, 1350, t, 5, 70, hexc('#ffc2d4'), 260, 0.22)
    if t < 2.4: tg(cv, t, 'MULAI SEKARANG', 0.2, bg=hexc('#7a5ca0'))
    else: tg(cv, t, 'TURUNKAN SEDIKIT EKSPEKTASI', 2.6, size=42, bg=ROSE)
    # arrow down
    if 3.0 < t < 5.6: harrow(cv, 900, 700, 900, 700 + 260 * low + 60, 20, P['cream'], 0.9)


# ------------------------------------------------------------------ A18 melindungi hati
def a18(cv, t, d):
    use_bg(cv, 'a18', [(0, hexc('#2f2a5a')), (0.6, hexc('#8a4f8a')), (1, hexc('#e8907a'))], 35)
    for i in range(20):
        cv.circle((i * 211) % W, (i * 331) % 900, 3 + math.sin(t * 3 + i), P['cream'], 0.7, 4)
    ground2(cv, 1560, hexc('#4a3566'))
    person(cv, 540, 1740, 2.4, mouth='smile', hand=(60, -190), hand_b=(-10, -170), t=t, **KITA)
    u = pop(t, 0.3, 0.7)
    hx, hy = 540 + 60 * 2.4 * 0.0 + 80, 1740 - 185 * 2.4
    # shield bubble
    R = 190 * u
    cv.poly(ngon(hx, hy, R, 6, 0.52), P['ice'], 0.25)
    cv.polyline(ngon(hx, hy, R, 6, 0.52), 8, P['cream'], 0.9, True)
    cv.poly([(hx, hy - R), (hx + R * 0.87, hy - R * 0.5), (hx, hy)], P['white'], 0.18)
    pul = 1 + 0.06 * math.sin(t * 5)
    heart(cv, hx, hy, 0.95 * u * pul, ROSE)
    hearts_up(cv, hx, hy - 150, t, 5, 120, hexc('#ffc2d4'), 360, 0.25)
    fade = prog(t, d - 1.0, d)
    cv.fill((10, 8, 24), fade)


SCENES = [
    ('A0 intro', 0.00, 4.08, a0),
    ('A1 sayang & percaya', 4.08, 10.00, a1),
    ('A2 kecewa', 10.00, 14.10, a2),
    ('A3 ekspektasi terlalu tinggi', 14.10, 19.70, a3),
    ('A4 orang asing', 19.70, 25.80, a4),
    ('A5 lima menit lupa', 25.80, 31.60, a5),
    ('A6 tidak berharap', 31.60, 37.00, a6),
    ('A7 pasangan sahabat keluarga', 37.00, 45.70, a7),
    ('A8 membangun harapan', 45.70, 49.30, a8),
    ('A9 mengerti tanpa dijelaskan', 49.30, 53.20, a9),
    ('A10 persis seperti kita', 53.20, 57.70, a10),
    ('A11 manusia biasa', 57.70, 61.70, a11),
    ('A12 hari buruk ego nggak sadar', 61.70, 70.60, a12),
    ('A13 bukan cuma perbuatan', 70.60, 75.70, a13),
    ('A14 jurang', 75.70, 81.60, a14),
    ('A15 tetap sayang', 81.60, 85.80, a15),
    ('A16 cara mencintai vs skenario', 85.80, 93.30, a16),
    ('A17 turunkan ekspektasi', 93.30, 99.70, a17),
    ('A18 lindungi hati', 99.70, 102.20, a18),
]


CONFIG = dict(transition="fade", tw0=0.20, tw1=0.30, fps=30)     # emotional story: soft crossfades
