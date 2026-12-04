# ============================================================================================
# REFERENCE ONLY - DO NOT COPY, DO NOT REUSE ITS TOPIC, METAPHORS, LABELS, CAST ROLES OR PALETTE.
# Study HOW scenes are built (layout, layering, timing, motion). All CONTENT must come from the NEW script.
# ============================================================================================
"""Scenes: each is draw(cv, t, d) with t = local seconds. Timing from WAV pause analysis (ffmpeg silencedetect)."""
import math
from lpkit import *

TAGX = 585  # tag centre x when a number badge sits at left


def head(cv, t, n, text, t0=0.2, size=48):
    cv.badge(n, 150, 262, 58, pop(t, t0))
    cv.tag(text, TAGX, 262, size, sc=pop(t, t0 + 0.12))


def scroll_items(span, spacing, scroll, fn):
    n = int(span // spacing) + 1
    for i in range(n):
        fn((i * spacing - scroll) % span - spacing, i)


def ground(cv, y, col, col2=None, t=0):
    cv.rect(0, y, W, H - y, col)
    cv.poly([(0, y), (W, y), (W, y + 26), (0, y + 26)], shade(col, 0.12))


# ---------------------------------------------------------------- S1 DULU 10.00
def s1(cv, t, d):
    use_bg(cv, 's1', [(0, hexc('#bfe3f2')), (0.5, hexc('#f6e7cf')), (1, hexc('#d4ead0'))], 3)
    sun(cv, 800, 560 + 200 * (1 - e_out(prog(t, 0, 3.5))), 70, t, hexc('#f7d88f'), glow=0.6)
    cloud(cv, 260 - t * 12, 470, 1.2, a=0.9)
    cloud(cv, 880 - t * 8, 700, 0.9, a=0.8)
    skyline(cv, 1250, t * 16, hexc('#a9c7cf'), 11, 160, 420, 90, 170)
    skyline(cv, 1330, t * 40, hexc('#8fb3b0'), 12, 100, 260, 100, 190)
    ground(cv, 1330, hexc('#b8d8a8'))
    scroll_items(1800, 360, t * 85, lambda x, i: tree(cv, x, 1400, 380 + (i % 3) * 40, mix(P['leaf'], P['mint'], 0.3 + (i % 3) * 0.15), sway=math.sin(t * 2 + i)))
    ground(cv, 1500, hexc('#dcd3c0'))
    scroll_items(1440, 240, t * 190, lambda x, i: cv.poly([(x, 1560), (x + 150, 1560), (x + 120, 1600), (x - 30, 1600)], hexc('#cfc5ae')))
    scroll_items(1440, 480, t * 190, lambda x, i: (cv.limb((x, 1500), (x, 1140), 14, P['grey']), cv.poly([(x - 30, 1140), (x + 40, 1140), (x + 30, 1166), (x - 24, 1166)], P['grey'])))
    person(cv, 450, 1640, 2.0, ph=t * 6, mouth='smile', t=t)
    for i in range(3):
        yy = 760 + i * 90
        x = (t * 160 + i * 400) % 1400 - 200
        cv.polyline([(x, yy), (x + 100, yy)], 6, P['white'], 0.6)
    cv.tag('DULU\n10.00', 540, 270, 70, bg=P['teal'], sc=pop(t, 0.2), pad=44)
    thermo(cv, 930, 1010, 330, 0.2, t, sc=pop(t, 0.7))


# ---------------------------------------------------------------- S2 SEKARANG 08.00 -> risol
def s2_hot(cv, t, d):
    use_bg(cv, 's2', [(0, hexc('#f4a261')), (0.45, hexc('#f7c77d')), (1, hexc('#e9a35f'))], 5)
    heat = e_io(prog(t, 0, 1.8))
    sun(cv, 760, 640, 150 + 60 * heat, t, hexc('#ffd86b'), rays=14, glow=1.5)
    skyline(cv, 1250, t * 16, hexc('#c98e6a'), 11, 160, 420, 90, 170)
    skyline(cv, 1330, t * 40, hexc('#b07458'), 12, 100, 260, 100, 190)
    ground(cv, 1330, hexc('#d9a46b'))
    scroll_items(1800, 360, t * 85, lambda x, i: tree(cv, x, 1400, 380 + (i % 3) * 40, mix(P['leaf2'], hexc('#a89a4a'), 0.6), sway=math.sin(t * 2 + i) * 0.3))
    ground(cv, 1500, hexc('#c9b08a'))
    waves(cv, 0, 1500, W, 520, t, hexc('#ffe0a0'), n=9, a=0.35, lw=12)
    person(cv, 450, 1640, 2.0, ph=t * 6.6, flush=heat, mouth='open', sweat=heat, t=t)
    cv.tag('SEKARANG\n08.00', 540, 270, 70, bg=P['coral'], sc=pop(t, 0.1), pad=44)
    thermo(cv, 930, 1010, 330, 0.2 + 0.8 * e_out(prog(t, 0.2, 1.8)), t)


def s2_pan(cv, t, d):
    use_bg(cv, 's2p', [(0, hexc('#3a2a24')), (1, hexc('#6b3a22'))], 8)
    # kitchen counter + pan with oil
    cv.rect(0, 1420, W, 500, hexc('#2c2c34'))
    cv.poly([(100, 1180), (980, 1180), (900, 1500), (180, 1500)], hexc('#23232b'))
    cv.poly([(100, 1180), (980, 1180), (950, 1250), (130, 1250)], hexc('#34343e'))
    cv.limb((960, 1230), (1160, 1160), 56, hexc('#1b1b22'))
    cv.poly([(150, 1240), (930, 1240), (880, 1440), (200, 1440)], mix(P['gold'], P['sand'], 0.2))
    cv.poly([(150, 1240), (540, 1240), (540, 1440), (200, 1440)], shade(P['gold'], 0.1))
    for i in range(14):  # bubbles
        life = (t * 0.9 + i * 0.37) % 1
        bx = 220 + (i * 53) % 640
        by = 1420 - life * 190
        cv.circle(bx, by, 8 + 12 * life, hexc('#fff0b0'), 0.8 * (1 - life), 6)
    # risol drop
    u = prog(t, 0.2, 1.0)
    ry = lerp(450, 1290, e_in(u)) if u < 1 else 1330 + math.sin((t - 1.0) * 6) * 8
    rot = (1 - u) * 0.8
    cx = 540
    if t >= 1.0:
        k = prog(t, 1.0, 1.7)
        for i in range(10):  # splash
            a = -math.pi * (0.1 + 0.8 * i / 9)
            cv.circle(cx + math.cos(a) * 170 * k, 1330 + math.sin(a) * 280 * k + 400 * k * k * 0.5, 14 * (1 - k), P['sand'], 1 - k, 5)
    pts = [(-120, -70), (-30, -100), (80, -90), (130, -30), (110, 60), (0, 90), (-100, 60), (-135, -10)]
    cr, sr = math.cos(rot), math.sin(rot)
    def R(p): return (cx + p[0] * cr - p[1] * sr, ry + p[0] * sr + p[1] * cr)
    crust = mix(hexc('#e4a845'), hexc('#8a4a1c'), prog(t, 1.2, 4.0))
    cv.poly([R(p) for p in pts], crust)
    cv.poly([R(pts[i]) for i in (0, 1, 2, 3)] + [R((0, 0))], shade(crust, 0.14))
    cv.poly([R((0, 0)), R(pts[3]), R(pts[4]), R(pts[5])], shade(crust, -0.12))
    for i in range(5):
        a = i * 1.25
        cv.circle(*R((60 * math.cos(a), 45 * math.sin(a))), 6, shade(crust, 0.3), 0.9, 4)
    ex = pop(t, 1.3)
    for sx in (-38, 28):  # little face -> sweating risol
        e = R((sx, -8))
        cv.rect(e[0] - 5, e[1] - 10 * ex, 10, 20 * ex, P['night'])
    cv.polyline([R((-20, 38)), R((0, 30)), R((20, 38))], 5, P['night'], ex)
    if t > 1.7:
        for i in range(3):
            life = (t * 1.2 + i / 3) % 1
            cv.circle(*R((-90 + i * 90, -80 - life * 60)), 7, P['sky'], (1 - life), 5)
    for i in range(7):  # sizzle steam
        life = (t * 0.7 + i * 0.29) % 1
        cv.polyline([(200 + i * 110 + math.sin(t * 4 + i) * 16, 1180 - life * 260),
                     (200 + i * 110 + math.sin(t * 4 + i + 1) * 16, 1180 - life * 260 - 70)], 10, P['cream'], 0.4 * (1 - life))
    cv.tag('RISOL MAYO', 540, 270, 62, bg=P['coral'], sc=pop(t, 0.6))


def s2(cv, t, d):
    iris(cv, lambda c: s2_hot(c, t, d), lambda c: s2_pan(c, t - 2.0, d), prog(t, 2.0, 2.7), (450, 1300))


# ---------------------------------------------------------------- S3 bukan halusinasi
def s3(cv, t, d):
    use_bg(cv, 's3', [(0, hexc('#f6d7a7')), (1, hexc('#eab67a'))], 14)
    sun(cv, 880, 400, 90, t, hexc('#ffd86b'), glow=1.2)
    ground(cv, 1500, hexc('#cdb48b'))
    skyline(cv, 1500, 0, hexc('#d9a77e'), 21, 140, 360, 100, 180)
    waves(cv, 0, 1500, W, 380, t, hexc('#fff0c0'), n=8, a=0.4, lw=12)
    person(cv, 400, 1640, 2.0, ph=0, flush=0.8, mouth='flat', sweat=1, hand=(36, -296), t=t)
    # mirage thought bubble
    k = pop(t, 0.1) * (1 - e_in(prog(t, 1.15, 1.6)))
    if k > 0.02:
        cv.circle(470, 980, 22 * k, P['cream'], 0.9, 8); cv.circle(520, 900, 32 * k, P['cream'], 0.9, 8)
        cv.circle(640, 700, 220 * k, P['cream'], 0.92, 9)
        for i in range(5):
            pts = [(500 + i * 40 + math.sin(t * 6 + j * 0.8 + i) * 18 * k, 800 + j * 30) for j in range(9)]
            cv.polyline(pts, 9, P['orange'], 0.7 * k)
    # stamp
    u = prog(t, 1.2, 1.55)
    if u > 0:
        sc = lerp(2.4, 1.0, e_out(u)); shake = (1 - u) * 14
        cv.tag('BUKAN\nHALUSINASI', 540 + shake, 800, 84, fg=P['cream'], bg=P['red'], sc=sc, a=min(1, u * 3), pad=50)
    # thin wallet
    w = pop(t, 2.2)
    if w > 0:
        cx, cy = 800, 1440
        cv.poly([(cx - 120 * w, cy - 40 * w), (cx + 120 * w, cy - 40 * w), (cx + 120 * w, cy + 40 * w), (cx - 120 * w, cy + 40 * w)], P['brown'])
        cv.poly([(cx - 120 * w, cy - 40 * w), (cx + 120 * w, cy - 40 * w), (cx + 120 * w, cy - 6 * w), (cx - 120 * w, cy + 4 * w)], shade(P['brown'], 0.15))
        cv.poly([(cx + 60 * w, cy - 14 * w), (cx + 120 * w, cy - 14 * w), (cx + 120 * w, cy + 16 * w), (cx + 60 * w, cy + 16 * w)], P['sand'])
        cv.circle(cx + 90 * w, cy + 1 * w, 5 * w, P['brown'], 1, 6)
        cv.text('tipis', cx, cy + 90, 44, P['brown'], w, 1)


# ---------------------------------------------------------------- S4 tiga tersangka
def s4(cv, t, d):
    use_bg(cv, 's4', [(0, hexc('#f0a35e')), (0.6, hexc('#e76f51')), (1, hexc('#9b3d3d'))], 17)
    sun(cv, 540, 860, 190 + 14 * math.sin(t * 4), t, hexc('#ffd86b'), rays=16, glow=1.6)
    skyline(cv, 1500, 0, hexc('#7d3f45'), 31, 220, 700, 110, 190, windows=True, lit=0.3)
    cv.rect(0, 1500, W, 420, hexc('#4a2a34'))
    thermo(cv, 140, 1260, 420, 0.4 + 0.6 * e_out(prog(t, 0, 2.4)), t)
    cv.tag('KOTA NAIK SUHU', 560, 270, 52, bg=P['navy'], sc=pop(t, 0.2))
    # lineup
    k = e_out(prog(t, 2.3, 3.2))
    if k > 0:
        cv.fill(P['navy'], 0.82 * k)
        cv.tag('3 TERSANGKA', 540, 270, 62, bg=P['coral'], sc=1)
        for i in range(3):
            p = pop(t, 2.8 + i * 0.35)
            cx, cy = 190 + i * 350, 1010
            sc = p
            card = [(cx - 150 * sc, cy - 330 * sc), (cx + 150 * sc, cy - 330 * sc), (cx + 150 * sc, cy + 330 * sc), (cx - 150 * sc, cy + 330 * sc)]
            cv.poly(card, hexc('#2d3a5c'))
            cv.poly([card[0], card[1], (cx + 150 * sc, cy), (cx - 150 * sc, cy)], hexc('#37466d'))
            for j in range(5):
                cv.rect(cx - 150 * sc, cy - 300 * sc + j * 130 * sc, 40 * sc, 5, P['cream'], 0.35)
            # silhouette icon per suspect
            if i == 0: tree(cv, cx, cy + 200 * sc, 380 * sc, P['night'], trunk=P['night'])
            elif i == 1:
                cv.rect(cx - 110 * sc, cy + 80 * sc, 220 * sc, 110 * sc, P['night'])
                cv.rect(cx - 90 * sc, cy - 120 * sc, 70 * sc, 200 * sc, P['night']); cv.rect(cx + 20 * sc, cy - 20 * sc, 70 * sc, 100 * sc, P['night'])
            else:
                cv.rect(cx - 100 * sc, cy - 60 * sc, 200 * sc, 140 * sc, P['night']); cv.circle(cx, cy + 10 * sc, 50 * sc, hexc('#37466d'), 1, 8)
            cv.text('?', cx, cy - 190 * sc, 130, P['sand'], 0.9 * sc, 1)
            cv.badge(i + 1, cx, cy + 250 * sc, 46, sc)


# ---------------------------------------------------------------- S5 tersangka 1: pohon
TREES = [(90, 1230, 330), (290, 1230, 350), (500, 1230, 330), (700, 1230, 350), (900, 1230, 330),
         (190, 1390, 430), (420, 1390, 440), (650, 1390, 430), (880, 1390, 440), (1030, 1390, 410),
         (110, 1580, 520), (540, 1580, 540), (970, 1580, 520)]
ORDER = [4, 0, 9, 2, 6, 11, 1, 7, 3, 12, 5, 8, 10]


def s5a(cv, t, d):
    use_bg(cv, 's5', [(0, hexc('#d6f0d0')), (0.5, hexc('#a8d5a0')), (1, hexc('#7fb77e'))], 23)
    cloud(cv, 250, 470, 1.1, a=0.9); cloud(cv, 800, 640, 0.9, a=0.8)
    skyline(cv, 1230, 0, hexc('#9fcab0'), 41, 100, 250, 120, 220)  # far hills as blocks
    conc = e_io(prog(t, 3.4, 8.0))
    cv.rect(0, 1230, W, 700, mix(hexc('#86b97f'), hexc('#8a929c'), conc))
    for k, (x, y, h) in enumerate(TREES):
        vi = ORDER.index(k)
        sc = 1 - e_in(prog(t, 1.9 + vi * 0.17, 2.3 + vi * 0.17))
        tree(cv, x, y, h, mix(P['leaf'], P['mint'], (k % 3) * 0.2), sway=math.sin(t * 2 + k) * 0.8, sc=sc)
        if 0 < sc < 1:
            for q in range(5):
                a = q * 1.25
                cv.circle(x + math.cos(a) * (1 - sc) * 160, y - h * 0.5 + math.sin(a) * (1 - sc) * 120, 10 * sc, P['leaf'], sc, 5)
    # ruko
    u = pop(t, 4.0, 0.5)
    if u > 0:
        building(cv, 40, 1580, 320, 640 * u, hexc('#e6b17e'), (3, 3), 0.5, 0, t)
        for i in range(3): cv.rect(60, 1580 - 640 * u + 40 + 0 * i, 0, 0, P['red'])
        cv.poly([(30, 1580 - 640 * u + 0), (370, 1580 - 640 * u), (370, 1580 - 640 * u + 54), (30, 1580 - 640 * u + 54)], P['coral'])
        cv.tag('RUKO', 200, 1660, 40, bg=P['coral'], sc=pop(t, 4.3), pad=20)
    # kafe
    u = pop(t, 5.5, 0.5)
    if u > 0:
        building(cv, 400, 1580, 320, 440 * u, hexc('#8ecae6'), None, 0, 0, t)
        y0 = 1580 - 440 * u
        cv.poly([(380, y0 + 150), (740, y0 + 150), (720, y0 + 220), (400, y0 + 220)], P['cream'])
        for i in range(4): cv.poly([(380 + i * 90, y0 + 150), (380 + i * 90 + 45, y0 + 150), (400 + i * 90 + 40, y0 + 220), (400 + i * 90, y0 + 220)], P['coral'])
        cv.rect(450, y0 + 260, 220, 150 * u, shade(P['night'], 0.1))
        cv.poly([(540, y0 + 40), (610, y0 + 40), (600, y0 + 110), (550, y0 + 110)], P['cream'])
        cv.limb((540, y0 + 20), (560, y0 - 20), 8, P['cream'], a=0.8)
        cv.tag('KAFE ESTETIK', 560, 1665, 38, bg=P['dusk'], sc=pop(t, 5.8), pad=18)
    # parkir
    u = pop(t, 6.9, 0.5)
    if u > 0:
        cv.poly([(740, 1500), (1060, 1500), (1080, 1760), (720, 1760)], P['asphalt'])
        for i in range(3): cv.rect(780 + i * 100, 1520, 8, 200 * u, P['cream'], 0.8)
        cv.limb((1000, 1500), (1000, 1230), 14, P['grey'])
        cv.rect(955, 1180, 90 * u, 90 * u, P['sky'])
        cv.text('P', 1000, 1225, 80, P['white'], u, 1)
        car(cv, 840, 1730, 0.7, 1, P['coral'], t)
        cv.tag('LAHAN PARKIR', 900, 1830, 36, bg=P['grey'], sc=pop(t, 7.2), pad=16)
    head(cv, t, 1, 'POHON MAKIN PUNAH')


def s5b(cv, t, d):
    use_bg(cv, 's5b', [(0, hexc('#cfeff5')), (0.6, hexc('#b8e3e0')), (1, hexc('#8fcab0'))], 27)
    ground(cv, 1500, hexc('#7fb77e'))
    tree(cv, 540, 1600, 900 * e_out(prog(t, 0.2, 1.4)), P['leaf'], sway=math.sin(t * 2), sc=1)
    # cool air
    for i in range(7):
        life = (t * 0.6 + i / 7) % 1
        ang = i * 0.9
        px = 540 + math.cos(ang) * (200 + life * 330); py = 760 + math.sin(ang) * (150 + life * 200)
        cv.poly(ngon(px, py, 18 + 10 * life, 6, ang), P['ice'], 0.8 * (1 - life))
    for i in range(3):
        cv.polyline([(180, 820 + i * 60 + math.sin(t * 4 + k) * 8 + 0) for k in range(1)] + [(380, 820 + i * 60)], 8, P['sky'], 0.5)
    cv.tag('AC OUTDOOR', 560, 262, 52, bg=P['teal'], sc=pop(t, 0.9))
    cv.badge('1', 150, 262, 58, 1) if False else cv.badge(1, 150, 262, 58, 1)
    # electricity saver
    q = pop(t, 2.4)
    if q > 0:
        cv.poly([(110, 1420), (210, 1420), (160, 1580), (240, 1580), (90, 1780), (130, 1640), (60, 1640)], P['sand'], q)
        cv.polyline([(70, 1380), (250, 1800)], 16, P['red'], q); cv.polyline([(250, 1380), (70, 1800)], 16, P['red'], 0)
        cv.tag('HEMAT LISTRIK', 300, 1860, 40, bg=P['navy'], sc=q, pad=22)
    # remote with turbo
    r = pop(t, 4.4)
    if r > 0:
        x, y = 830, 1180
        cv.poly([(x - 90 * r, y - 250 * r), (x + 90 * r, y - 250 * r), (x + 100 * r, y + 250 * r), (x - 100 * r, y + 250 * r)], P['night'])
        cv.rect(x - 60 * r, y - 210 * r, 120 * r, 70 * r, P['teal'])
        for i in range(3):
            for j in range(2): cv.circle(x - 40 + j * 80, y - 70 + i * 70, 22 * r, P['grey'], 1, 6)
        cv.circle(x, y + 190 * r, 52 * r, P['coral'], 1, 8)
        cv.text('TURBO', x, y + 120 * r, 30, P['cream'], r, 1)
        x2 = prog(t, 5.6, 6.2)
        if x2 > 0:
            cv.polyline([(x - 150, y + 90), (x + 150, y + 290)], 22, P['red'], x2)
            cv.polyline([(x + 150, y + 90), (x - 150, y + 290)], 22, P['red'], x2)


def s5(cv, t, d):
    iris(cv, lambda c: s5a(c, t, d), lambda c: s5b(c, t - 8.4, d), prog(t, 8.4, 9.3), (540, 1100), P['leaf'])


# ---------------------------------------------------------------- S6/S7 tersangka 2: aspal & beton
def city_street(cv, t, mode, store, t_abs):
    """mode 'day' or 'night'"""
    if mode == 'day':
        use_bg(cv, 's6', [(0, hexc('#8ecae6')), (0.5, hexc('#f6d58e')), (1, hexc('#f4a261'))], 33)
        sun(cv, 540, 380, 110, t, hexc('#ffd86b'), glow=1.6)
        wall = hexc('#b7bfc7'); sk = hexc('#a1abb5')
    else:
        use_bg(cv, 's7', [(0, hexc('#0f1a38')), (0.6, hexc('#2a2f5a')), (1, hexc('#5a3d5c'))], 35)
        wall = hexc('#5b6277'); sk = hexc('#434a66')
        for i in range(24):
            x = (i * 197) % W; y = 120 + (i * 331) % 700
            cv.circle(x, y, 3 + 2 * math.sin(t * 3 + i), P['cream'], 0.8, 4)
        cv.fcircle(860, 330, 90, hexc('#f1ecd2'), 10, 0.2, 0.08)
        cv.circle(900, 310, 80, hexc('#1a2547'), 1, 10)
    skyline(cv, 1380, 0, sk, 51, 260, 640, 130, 220, windows=(mode == 'night'), lit=0.4)
    # hero wall building (dinding gedung)
    heat = store
    wc = mix(wall, hexc('#e8895a'), heat * 0.8)
    building(cv, 560, 1400, 420, 760, wc, (3, 5), 0.6 if mode == 'night' else 0.0, 0, t)
    # sidewalk + road
    cv.rect(0, 1400, W, 520, mix(hexc('#7d8794'), hexc('#e8895a'), heat * 0.8))
    cv.rect(0, 1400, W, 40, mix(hexc('#a7b0ba'), hexc('#f0a070'), heat * 0.8))
    cv.rect(0, 1560, W, 360, mix(P['asphalt'], hexc('#e0643c'), heat * 0.85))
    cv.poly([(0, 1560), (W, 1560), (W, 1600), (0, 1600)], mix(hexc('#2c313d'), hexc('#c04a2e'), heat * 0.85))
    for i in range(6): cv.rect(i * 220 - 40, 1740, 120, 18, P['cream'], 0.8)
    return wc


def tandon(cv, x, y, level, t, sc=1.0):
    """heat tank ('tandon')"""
    if sc <= 0.02: return
    w, h = 200 * sc, 300 * sc
    cv.poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)], hexc('#cfe3ea'))
    fh = (h - 20) * level
    cv.poly([(x - w / 2 + 10, y - 10 - fh), (x + w / 2 - 10, y - 10 - fh), (x + w / 2 - 10, y - 10), (x - w / 2 + 10, y - 10)], mix(P['orange'], P['red'], level))
    cv.poly([(x, y - 10 - fh), (x + w / 2 - 10, y - 10 - fh), (x + w / 2 - 10, y - 10), (x, y - 10)], shade(mix(P['orange'], P['red'], level), -0.12))
    cv.poly([(x - w / 2 - 6, y - h), (x + w / 2 + 6, y - h), (x + w / 2 - 20, y - h - 40 * sc), (x - w / 2 + 20, y - h - 40 * sc)], hexc('#8aa7b3'))
    cv.limb((x - 60 * sc, y), (x - 70 * sc, y + 30 * sc), 14 * sc, P['grey']); cv.limb((x + 60 * sc, y), (x + 70 * sc, y + 30 * sc), 14 * sc, P['grey'])


def s6(cv, t, d):
    store = e_io(prog(t, 3.0, 11.5)) * 0.95
    city_street(cv, t, 'day', store, t)
    # sun rays down into surfaces
    for i in range(7):
        life = (t * 0.7 + i / 7) % 1
        x = 80 + i * 150
        yy = 700 + life * 820
        if x > 540 - 0:
            harrow(cv, x, yy - 90, x, yy + 40, 14, hexc('#ffb347'), 0.8 * min(1, t / 1.2) * (1 - 0.4 * life))
    head(cv, t, 2, 'ASPAL & BETON')
    for lbl, xx, yy, t0 in (('JALAN', 220, 1660, 4.0), ('TROTOAR', 220, 1480, 4.9), ('DINDING', 770, 1000, 5.8)):
        cv.tag(lbl, xx, yy, 38, bg=P['navy'], sc=pop(t, t0), pad=18)
    q = pop(t, 7.4)
    if q > 0:  # broken heart "kenangan mantan"
        hx, hy = 770, 1160
        pul = 1 + 0.08 * math.sin(t * 8)
        L = [(hx, hy + 70), (hx - 80, hy - 10), (hx - 70, hy - 60), (hx - 30, hy - 75), (hx, hy - 40), (hx - 8, hy - 10), (hx + 8, hy + 20)]
        R = [(hx + 8, hy + 20), (hx - 8, hy - 10), (hx, hy - 40), (hx + 30, hy - 75), (hx + 70, hy - 60), (hx + 80, hy - 10), (hx, hy + 70)]
        for pts, o in ((L, -6), (R, 6)):
            cv.poly([(hx + (px - hx) * q * pul + o * q, hy + (py - hy) * q * pul) for px, py in pts], P['red'])
        cv.tag('KENANGAN MANTAN', 770, 1290, 32, bg=P['dusk'], sc=pop(t, 7.8), pad=16)
    tandon(cv, 180, 1230, 0.1 + store * 0.9, t, pop(t, 2.2))
    cv.tag('TANDON PANAS', 180, 840, 30, bg=P['coral'], sc=pop(t, 2.4), pad=14)


def room_scene(cv, t, d):
    use_bg(cv, 'room', [(0, hexc('#3a2f55')), (1, hexc('#5a3d5c'))], 61)
    cv.rect(0, 1560, W, 360, hexc('#4a3550'))
    cv.rect(120, 1000, 840, 560, hexc('#6a4a66'))
    cv.rect(120, 1000, 840, 40, shade(hexc('#6a4a66'), 0.1))
    cv.rect(700, 1100, 200, 220, hexc('#2f4a78'))
    cv.rect(700, 1100, 100, 220, hexc('#3d5c90'))
    # bed
    cv.rect(180, 1400, 640, 90, hexc('#c9c1d8'))
    cv.rect(160, 1390, 40, 200, hexc('#7b5a45'))
    cv.rect(820, 1440, 40, 150, hexc('#7b5a45'))
    cv.rect(180, 1360, 130, 50, P['cream'])
    flush = min(1, t / 1.5)
    # lying person
    cv.fcircle(250, 1330, 42, mix(P['skin'], P['coral'], flush * 0.7), 8, 0.4, 0.1)
    cv.poly([(208, 1320), (290, 1300), (300, 1250), (210, 1280)], P['navy'])
    cv.limb((300, 1360), (700, 1370), 90, P['teal'])
    cv.limb((300, 1330), (700, 1340), 70, shade(P['teal'], -0.12), a=0.0)
    cv.poly([(380, 1330), (800, 1340), (800, 1400), (380, 1400)], hexc('#e6a3a3'))
    for i in range(3):
        life = (t * 1.2 + i / 3) % 1
        cv.poly([(250 - 40 + i * 40, 1280 + life * 60 - 8), (256 - 40 + i * 40, 1290 + life * 60), (250 - 40 + i * 40, 1300 + life * 60), (244 - 40 + i * 40, 1290 + life * 60)], P['sky'], 1 - life)
    waves(cv, 140, 1250, 780, 520, t, hexc('#ff9a62'), n=7, a=0.5, lw=14)
    # sauna steam cloud + bucket
    cv.fcircle(870, 1500, 54, P['brown'], 7, 0.2, 0.1)
    for i in range(5):
        life = (t * 0.5 + i / 5) % 1
        cv.circle(870 + math.sin(i * 2 + t) * 30, 1450 - life * 360, 30 + life * 50, P['cream'], 0.5 * (1 - life), 7)
    cv.tag('SAUNA GRATIS', 540, 262, 56, bg=P['coral'], sc=pop(t, 0.4))


def s7(cv, t, d):
    def A(c):
        store = 0.95 * (1 - e_io(prog(t, 0, 5.2)) * 0.7)
        city_street(c, t, 'night', store, t)
        for i in range(8):  # heat released rising
            x = 40 + i * 140
            waves(c, x - 60, 1560, 120, 640 * (0.5 + 0.5 * store), t + i * 0.3, hexc('#ff9a62'), n=2, a=0.5 * store, lw=12)
        waves(c, 580, 1400, 380, 800, t, hexc('#ff9a62'), n=3, a=0.5 * store, lw=12)
        tandon(c, 180, 1230, 0.1 + store * 0.9, t)
        head(c, t, 2, 'DILEPAS SAAT MALAM', 0.2, 42)
    iris(cv, A, lambda c: room_scene(c, t - 5.2, d), prog(t, 5.0, 5.8), (540, 1300), hexc('#ff9a62'))


# ---------------------------------------------------------------- S8 tersangka 3: knalpot & AC
def s8(cv, t, d):
    cam = e_io(prog(t, 6.4, 7.8)) * W
    use_bg(cv, 's8', [(0, hexc('#f3b27a')), (0.6, hexc('#f6c88d')), (1, hexc('#d9a46b'))], 71)
    sun(cv, 800, 420, 90, t, hexc('#ffd86b'), glow=1.2)
    skyline(cv, 1250, cam * 0.35, hexc('#c98e6a'), 81, 160, 420, 90, 180, span=2400)
    skyline(cv, 1330, cam * 0.6, hexc('#b07458'), 82, 100, 260, 100, 190, span=2400)
    cv.rect(0, 1330, W, 700, hexc('#d9a46b'))
    cv.rect(0, 1580, W, 340, P['asphalt'])
    scroll_items(2160, 240, cam, lambda x, i: cv.rect(x, 1740, 130, 18, P['cream'], 0.8))
    # vehicles (world screen 1)
    vx1 = lerp(-250, 1500, prog(t, 4.0, 7.2)) - cam * 0.0
    vx2 = lerp(-500, 1700, prog(t, 4.4, 7.6))
    if vx1 > -300 and vx1 - cam < W + 300:
        moto(cv, vx1 - cam, 1700, 1.6, 1, P['coral'], t, 1.0)
    if vx2 - cam < W + 300:
        car(cv, vx2 - cam, 1840, 1.5, 1, P['sky'], t)
    for i in range(2):
        waves(cv, 60 + i * 400 - cam, 1500, 300, 260, t, hexc('#ffdca0'), n=3, a=0.25 * (1 - prog(cam, 0, W)), lw=10)
    # houses (world screen 2)
    ox = W - cam
    house(cv, 60 + ox, 1500, 400, 340, hexc('#e8d9b5'), P['coral'], glow=hexc('#7fd0ec'))
    house(cv, 640 + ox, 1500, 400, 340, hexc('#cfe0c3'), P['dusk'], glow=None)
    # yard grass of neighbour burning to dry
    cv.rect(520 + ox, 1500, 560, 90, mix(P['leaf'], hexc('#c79a4a'), prog(t, 9.4, 11.2)))
    cv.rect(0 + ox, 1500, 520, 90, P['leaf'])
    ac_unit(cv, 440 + ox - 8, 1230, 150, 110, t, hexc('#dfe4e8'), blow=t > 8.3)
    if t > 8.3:
        k = prog(t, 8.3, 11)
        waves(cv, 620 + ox, 1560, 400, 460 * k, t, hexc('#ff7a45'), n=6, a=0.55, lw=12)
    person(cv, 880 + ox, 1590, 1.1, 0, flush=prog(t, 9.0, 11), mouth='open', sweat=prog(t, 9.0, 10.5), hand=(40, -300), t=t)
    # tags
    if t < 6.4:
        head(cv, t, 3, 'KNALPOT & AC', 0.3)
        cv.tag('KNALPOT', 300, 1000, 44, bg=P['navy'], sc=pop(t, 3.7), pad=22)
    else:
        cv.tag('AC RUMAH', 300 + ox - 0, 1030, 44, bg=P['teal'], sc=pop(t, 7.2), pad=22) if ox < W * 0.9 else None
        cv.tag('KE HALAMAN TETANGGA', 780 + ox - 80, 1090, 36, bg=P['coral'], sc=pop(t, 9.0), pad=20)
        cv.badge(3, 150, 262, 58, 1)
        cv.tag('KNALPOT & AC', TAGX, 262, 48, sc=1)


# ---------------------------------------------------------------- S9 pintu: kutub utara -> sahara
def s9(cv, t, d):
    open_u = e_io(prog(t, 3.1, 3.9))
    use_bg(cv, 's9', [(0, hexc('#d8f1fb')), (1, hexc('#9fd3ea'))], 91)
    for i in range(18):  # snow
        life = (t * 0.25 + i * 0.173) % 1
        x = (i * 137) % W + math.sin(t * 2 + i) * 20
        cv.poly(ngon(x, life * H, 8 + (i % 3) * 3, 6, i), P['white'], 0.9)
    cv.rect(0, 1560, W, 360, hexc('#bfe3f0'))
    # igloo-ish ice blocks
    for i, (x, y, s_) in enumerate(((120, 1560, 1.0), (940, 1560, 0.8))):
        cv.poly([(x - 90 * s_, y), (x - 50 * s_, y - 110 * s_), (x + 50 * s_, y - 110 * s_), (x + 90 * s_, y)], P['ice'])
        cv.poly([(x, y), (x, y - 110 * s_), (x + 50 * s_, y - 110 * s_), (x + 90 * s_, y)], shade(P['ice'], -0.1))
    # doorway
    dx0, dx1, dy0, dy1 = 300, 780, 560, 1560
    cv.rect(dx0 - 30, dy0 - 30, dx1 - dx0 + 60, dy1 - dy0 + 30, hexc('#4d3a2a'))
    # outside (desert) behind door
    ot = Cv(np.zeros_like(cv.im))
    ot.im[:] = hexc('#f8c471')
    ot.poly([(0, 1300), (350, 1100), (700, 1300), (1080, 1150), (1080, 1920), (0, 1920)], hexc('#e8a653'))
    ot.poly([(350, 1100), (700, 1300), (500, 1300)], hexc('#cf8a3f'))
    sun(ot, 540, 780, 130, t, hexc('#fff0a0'), glow=1.6)
    ot.poly([(560, 1500), (580, 1380), (600, 1500)], hexc('#5c8a4a'))
    ot.rect(572, 1330, 16, 170, hexc('#5c8a4a')); ot.rect(540, 1400, 50, 14, hexc('#5c8a4a')); ot.rect(540, 1370, 14, 44, hexc('#5c8a4a'))
    ot.rect(588, 1380, 50, 14, hexc('#5c8a4a')); ot.rect(624, 1350, 14, 44, hexc('#5c8a4a'))
    waves(ot, 300, 1560, 480, 700, t, hexc('#fff0c0'), n=5, a=0.4, lw=12)
    m = np.zeros((H, W), np.uint8)
    cv2.rectangle(m, (dx0, dy0), (dx1, dy1), 255, -1)
    ww = int((dx1 - dx0) * 1.0)
    roi = np.s_[dy0:dy1, dx0:dx1]
    inside_col = hexc('#2a3b52')
    cv.im[roi] = np.where(open_u > 0.02, ot.im[roi], cv.im[roi]) if open_u > 0.02 else np.full_like(cv.im[roi], hexc('#7ec0dc'))
    # door leaf swings (hinge on left)
    wl = (dx1 - dx0) * (1 - open_u * 0.85)
    cv.poly([(dx0, dy0), (dx0 + wl, dy0 + open_u * 50), (dx0 + wl, dy1 - open_u * 20), (dx0, dy1)], hexc('#a56a3a'))
    cv.poly([(dx0, dy0), (dx0 + wl * 0.5, dy0 + open_u * 25), (dx0 + wl * 0.5, dy1 - open_u * 10), (dx0, dy1)], hexc('#b97b46'))
    cv.circle(dx0 + wl - 30, 1080, 14, P['sand'], 1, 6)
    # heat blast into the room
    if open_u > 0.05:
        blast = e_out(prog(t, 3.4, 5.6))
        cv.poly([(dx0, dy0 + 200), (dx0 - 330 * blast - 40, 1000), (dx0 - 330 * blast - 40, 1500), (dx0, 1500)], hexc('#ff9a62'), 0.28 * blast)
        waves(cv, dx0 - 280, 1500, 300, 700 * blast, t, hexc('#ff7a45'), n=4, a=0.5 * blast, lw=12)
    flush = prog(t, 3.8, 5.8)
    person(cv, 150, 1680, 1.5, ph=0, flush=flush, cool=1 - flush, mouth='big' if flush < 0.1 else 'open', sweat=flush, t=t,
           shirt=P['dusk'])
    if flush < 0.2:  # scarf
        cv.poly([(90, 1280), (210, 1280), (200, 1310), (100, 1310)], P['coral'])
    cv.tag('KUTUB UTARA', 540, 262, 62, bg=P['sky'], fg=P['navy'], sc=pop(t, 0.3) * (1 - prog(t, 3.3, 3.5)), pad=34)
    cv.tag('GURUN SAHARA', 540, 262, 62, bg=P['coral'], sc=pop(t, 3.4), pad=34)


# ---------------------------------------------------------------- S10 Urban Heat Island
def s10(cv, t, d):
    use_bg(cv, 's10', [(0, hexc('#fbe3c0')), (1, hexc('#cfe7c5'))], 101)
    cv.tag('URBAN\nHEAT ISLAND', 540, 330, 78, bg=P['coral'], sc=pop(t, 0.2), pad=44)
    base = 1000
    # terrain: city (left) -> village (right)
    xs = list(range(0, W + 1, 36))
    def temp(x):
        u = x / W
        city = 1 / (1 + math.exp((u - 0.58) * 20))
        return 0.18 + 0.75 * city + 0.04 * math.sin(u * 14)
    reveal = e_out(prog(t, 1.2, 4.6)) * W
    for i in range(len(xs) - 1):
        x0, x1 = xs[i], xs[i + 1]
        if x0 > reveal: break
        h0, h1 = temp(x0) * 440, temp(x1) * 440
        col = mix(hexc('#8fcf9a'), hexc('#e8553d'), temp((x0 + x1) / 2) * 1.15 - 0.1)
        cv.poly([(x0, base - h0), (x1, base - h1), (x1, base), (x0, base)], col, 0.92)
        cv.poly([(x0, base - h0), (x1, base - h1), (x1, base - h1 + 40), (x0, base - h0 + 40)], shade(col, 0.2), 0.9)
    pts = [(x, base - temp(x) * 440 + 8 * math.sin(t * 4 + x * 0.02) * (temp(x) - 0.2)) for x in xs if x <= reveal]
    if len(pts) > 1: cv.polyline(pts, 10, P['cream'], 1)
    # ground
    cv.rect(0, base, W, H - base, hexc('#b9c4c9'))
    cv.rect(560, base, 520, H - base, hexc('#9fcf8c'))
    # city skyline (left) and village (right)
    for i, (x, w, h) in enumerate(((10, 150, 600), (150, 120, 470), (260, 170, 700), (420, 120, 520), (520, 90, 380))):
        k = pop(t, 2.2 + i * 0.12)
        building(cv, x, 1520, w, h * k, hexc('#8a929c') if i % 2 else hexc('#7b8490'), (3, 6), 0.5, 0, t, i)
    cv.rect(0, 1520, 620, 400, hexc('#6f7782'))
    for i, (x, hh) in enumerate(((650, 1), (790, 0.8), (900, 1.1), (1010, 0.9))):
        k = pop(t, 3.4 + i * 0.12)
        tree(cv, x, 1520, 360 * hh * k, mix(P['leaf'], P['mint'], 0.2 * i), sway=math.sin(t * 2 + i))
    house(cv, 700, 1700, 190, 130, hexc('#e8d9b5'), P['coral'], door=True)
    cv.rect(560, 1520, 520, 400, hexc('#8fc58b'))
    house(cv, 700, 1760, 190, 130, hexc('#e8d9b5'), P['coral'])
    house(cv, 930, 1770, 150, 110, hexc('#cfe0c3'), P['dusk'])
    tr = pop(t, 4.8)
    cv.tag('KOTA', 270, 1050 + 520, 54, bg=P['coral'], sc=tr, pad=24)
    cv.tag('DESA / PINGGIRAN', 800, 1050 + 520 + 0, 40, bg=P['leaf2'], sc=tr, pad=20) if False else None
    cv.tag('DESA &\nPINGGIRAN', 830, 1640 + 0, 40, bg=P['leaf2'], sc=tr, pad=22) if False else None
    cv.tag('DESA &\nPINGGIRAN', 830, 1380, 36, bg=P['leaf2'], sc=tr, pad=22)
    cv.tag('KOTA', 270, 1360, 54, bg=P['coral'], sc=tr, pad=24) if False else None
    waves(cv, 20, 1000, 520, 260, t, hexc('#e8553d'), n=5, a=0.5 * e_out(prog(t, 3, 5)), lw=12)
    thermo(cv, 960, 940, 250, 0.2, t, sc=pop(t, 5.6) * 0.7)
    thermo(cv, 90, 860, 330, 1.0, t, sc=pop(t, 5.6) * 0.8)


# ---------------------------------------------------------------- S11 pemanasan global
def s11(cv, t, d):
    heat = e_io(prog(t, 0.5, 4.2))
    use_bg(cv, 's11', [(0, hexc('#14213d')), (1, hexc('#3b2f5a'))], 111)
    for i in range(30):
        cv.circle((i * 211) % W, (i * 389) % 1100, 3, P['cream'], 0.7, 4)
    sun(cv, 150, 520, 80, t, hexc('#ffd86b'), glow=1.4)
    shake = math.sin(t * 50) * 4 * prog(t, 3.2, 4.4)
    for i in range(5):
        harrow(cv, 230 + i * 10, 470 + i * 45, 400, 640 + i * 30, 12, hexc('#ffb347'), 0.6 + 0.4 * math.sin(t * 5 + i))
    globe(cv, 560 + shake, 760, 290, t, heat)
    thermo(cv, 960, 1130, 480, 0.15 + 0.85 * heat, t)
    for i in range(6):
        life = (t * 0.6 + i / 6) % 1
        a = i * 1.05
        cv.circle(560 + math.cos(a) * (290 + life * 100), 760 + math.sin(a) * (290 + life * 100), 10, hexc('#ff7a45'), 0.7 * (1 - life) * heat, 5)
    # speedometer ("ngegas tanpa rem")
    gx, gy, gr = 540, 1560, 250
    for i in range(12):
        a0 = math.pi + i * math.pi / 12; a1 = a0 + math.pi / 12
        col = mix(P['teal'], P['red'], i / 11)
        cv.poly([(gx + gr * math.cos(a0), gy + gr * math.sin(a0)), (gx + gr * math.cos(a1), gy + gr * math.sin(a1)),
                 (gx + (gr - 60) * math.cos(a1), gy + (gr - 60) * math.sin(a1)), (gx + (gr - 60) * math.cos(a0), gy + (gr - 60) * math.sin(a0))], col)
    ang = math.pi + math.pi * (0.1 + 0.9 * e_in(prog(t, 1.0, 3.6))) + math.sin(t * 40) * 0.03 * prog(t, 3.6, 5)
    cv.limb((gx, gy), (gx + (gr - 20) * math.cos(ang), gy + (gr - 20) * math.sin(ang)), 16, P['cream'], 6)
    cv.circle(gx, gy, 28, P['cream'], 1, 8)
    cv.tag('PEMANASAN GLOBAL', 540, 262, 54, bg=P['coral'], sc=pop(t, 0.2))


# ---------------------------------------------------------------- S12 air fryer
def fryer_city(cv, cx, cy, t):
    x0, y0, w, h = cx - 220, cy - 150, 440, 330
    cv.rect(x0, y0, w, h, hexc('#3a2418'))
    cv.rect(x0, y0, w, h, hexc('#ff8a3d'), 0.55 + 0.1 * math.sin(t * 6))
    bx = [(0, 90, 220), (95, 80, 150), (180, 100, 260), (285, 70, 180), (360, 80, 120)]
    for (dx, bw, bh) in bx:
        cv.rect(x0 + dx, y0 + h - bh, bw, bh, hexc('#7d3f45'))
        cv.rect(x0 + dx + bw * 0.68, y0 + h - bh, bw * 0.32, bh, hexc('#5f2d36'))
        for j in range(bh // 50):
            cv.rect(x0 + dx + 14, y0 + h - bh + 14 + j * 50, 16, 20, P['sand'])
    for i in range(3):
        life = (t * 0.8 + i / 3) % 1
        cv.polyline(ngon(cx, cy + 10, 60 + i * 50 + life * 20, 10, t * 2 + i)[: 8], 9, hexc('#ffd28a'), 0.7)


def s12(cv, t, d):
    use_bg(cv, 's12', [(0, hexc('#ffe3b0')), (1, hexc('#f4a261'))], 121)
    cv.rect(0, 1560, W, 360, hexc('#a97c5a'))
    cv.rect(0, 1560, W, 36, hexc('#c39a74'))
    p = pop(t, 0.2, 0.6)
    cx, cy = 540, 1000
    body = [(cx - 330, cy - 420), (cx + 330, cy - 420), (cx + 380, cy - 300), (cx + 380, cy + 480), (cx - 380, cy + 480), (cx - 380, cy - 300)]
    sc = p
    def S(pts): return [(cx + (px - cx) * sc, cy + (py - cy) * sc) for px, py in pts]
    cv.poly(S(body), hexc('#2f3646'))
    cv.poly(S([(cx - 330, cy - 420), (cx + 330, cy - 420), (cx + 380, cy - 300), (cx - 380, cy - 300)]), hexc('#4a556e'))
    cv.poly(S([(cx, cy - 420), (cx + 330, cy - 420), (cx + 380, cy - 300), (cx + 380, cy + 480), (cx, cy + 480)]), hexc('#262c3a'), 0.6)
    if sc > 0.9:
        cv.rect(cx - 250, cy - 330, 500, 120, hexc('#1a1f2b'))
        cv.text('AIR FRYER', cx, cy - 270, 62, P['sand'], 1, 1)
        cv.circle(cx - 190, cy - 270, 0, P['red'], 1, 4)
        cv.rect(cx - 250, cy - 150, 500, 440, hexc('#1a1f2b'))
        fryer_city(cv, cx, cy + 90, t)
        cv.limb((cx - 190, cy + 340), (cx + 190, cy + 340), 54, P['night'])
        for i in range(4):
            life = (t * 0.6 + i / 4) % 1
            cv.polyline([(cx - 300 + i * 200 + math.sin(t * 4 + i) * 14, cy - 420 - life * 160), (cx - 300 + i * 200, cy - 500 - life * 160)], 12, P['cream'], 0.4 * (1 - life))
    cv.tag('KOTA = AIR FRYER', 540, 262, 50, bg=P['coral'], sc=pop(t, 0.5))
    # two feeble fans
    k = pop(t, 4.8, 0.5)
    if k > 0:
        fan(cv, 130, 1750, 1.0 * k, t, P['teal'])
        fan(cv, 950, 1750, 1.0 * k, t, P['teal'])
        for sx in (240, 840):
            dirn = 1 if sx < 540 else -1
            for i in range(3):
                life = (t * 0.9 + i / 3) % 1
                x = sx + dirn * life * 120
                cv.polyline([(x, 1460 + i * 40), (x + dirn * 60, 1460 + i * 40)], 8, P['ice'], 0.8 * (1 - life))
        x2 = prog(t, 6.2, 6.8)
        cv.polyline([(380, 1180), (700, 1480)], 28, P['red'], x2)
        cv.polyline([(700, 1180), (380, 1480)], 28, P['red'], x2)
        cv.tag('KIPAS ANGIN', 540, 1640, 44, bg=P['navy'], sc=pop(t, 5.2), pad=24)


# ---------------------------------------------------------------- S13 solusi
def s13(cv, t, d):
    g = e_io(prog(t, 0.4, 2.8))  # greening
    use_bg(cv, 's13', [(0, hexc('#c8e6f2')), (1, hexc('#e8f4d8'))], 131)
    sun(cv, 880, 420, 80, t, hexc('#ffe08a'), glow=0.8)
    cloud(cv, 250, 460, 1.1, a=0.9)
    skyline(cv, 1300, 0, mix(hexc('#8a929c'), hexc('#8cc4a0'), g), 141, 300, 700, 120, 200, windows=True, lit=0.25)
    ground(cv, 1300, mix(hexc('#8a929c'), hexc('#7fb77e'), g))
    # green roofs on buildings
    for i, (x, h) in enumerate(((60, 640), (260, 520), (460, 760), (660, 560), (860, 680))):
        building(cv, x, 1300, 190, h, hexc('#9aa5b1'), (3, 5), 0.3, 0, t, i)
        cv.poly([(x, 1300 - h), (x + 190, 1300 - h), (x + 190, 1300 - h - 26 * g), (x, 1300 - h - 26 * g)], P['leaf'], g)
        tree(cv, x + 95, 1300 - h, 120 * g, P['leaf'], sway=math.sin(t * 2 + i), sc=1) if g > 0.05 else None
    # park trees growing
    for i, x in enumerate((80, 260, 460, 680, 880, 1010)):
        k = e_out(prog(t, 0.8 + i * 0.25, 2.2 + i * 0.25))
        tree(cv, x, 1560 + (i % 2) * 120, 440 * k, mix(P['leaf'], P['mint'], 0.2 * (i % 3)), sway=math.sin(t * 2 + i))
    # chainsaw blocked
    c = prog(t, 2.4, 4.4)
    if c > 0 and t < 5.2:
        sx = lerp(1250, 700, e_out(prog(t, 2.4, 3.6))) + (0 if t < 3.6 else math.sin(t * 40) * 3)
        if t > 3.8: sx += (t - 3.8) * 600
        cv.poly([(sx, 1480), (sx + 220, 1480), (sx + 220, 1540), (sx, 1540)], P['coral'])
        cv.rect(sx - 190, 1495, 190, 26, P['grey'])
        cv.rect(sx - 190, 1495, 190, 8, P['cream'], 0.6)
        cv.limb((sx + 40, 1480), (sx + 80, 1440), 18, P['night'])
        sh = pop(t, 3.4, 0.4)
        if sh > 0:
            cx, cy = 590, 1400
            cv.poly(ngon(cx, cy, 120 * sh, 6, 0.52), P['teal'])
            cv.poly(ngon(cx, cy, 120 * sh, 6, 0.52)[:4] + [(cx, cy)], shade(P['teal'], 0.15))
            cv.poly(ngon(cx, cy, 70 * sh, 6, 0.0)[:3] + [(cx, cy)], P['mint'])
            cv.tag('JAGA POHON', 540, 1240, 48, bg=P['leaf2'], sc=pop(t, 3.6), pad=26)
    # pollution -> clean
    clean = e_io(prog(t, 5.0, 7.0))
    for i, x in enumerate((140, 560)):
        cv.rect(x - 24, 760 - i * 40, 48, 120, P['grey'])
        for k in range(5):
            life = (t * 0.5 + k / 5 + i * 0.2) % 1
            col = mix(hexc('#4a4f5a'), P['white'], clean)
            cv.circle(x + math.sin(t + k + i) * 20, 740 - i * 40 - life * 360 * (1 - 0.6 * clean), (24 + life * 50) * (1 - 0.7 * clean), col, 0.8 * (1 - life) * (1 - 0.7 * clean), 7)
    # heart tree = friendly city
    hh = pop(t, 7.0, 0.6)
    if hh > 0:
        hx, hy = 540, 1000
        pul = 1 + 0.06 * math.sin(t * 6)
        hp = [(hx, hy + 70), (hx - 90, hy - 15), (hx - 76, hy - 70), (hx - 32, hy - 86), (hx, hy - 48), (hx + 32, hy - 86), (hx + 76, hy - 70), (hx + 90, hy - 15)]
        cv.poly([(hx + (a - hx) * hh * pul, hy + (b - hy) * hh * pul) for a, b in hp], P['leaf'])
        cv.poly([(hx + (a - hx) * hh * pul, hy + (b - hy) * hh * pul) for a, b in (hp[0], hp[3], hp[4], hp[5], hp[6], hp[7])][:3] + [(hx, hy)], shade(P['leaf'], 0.2))
    lbl = 'RUANG HIJAU' if t < 3.0 else 'JAGA POHON' if t < 5.0 else 'KURANGI POLUSI' if t < 7.0 else 'KOTA RAMAH ALAM'
    col = P['leaf2'] if t < 5.0 else P['teal']
    cv.tag(lbl, 540, 262, 58, bg=col, sc=pop(t, 0.2 if t < 3 else 3.0 if t < 5 else 5.0 if t < 7 else 7.0))


# ---------------------------------------------------------------- S14 martabak
def s14(cv, t, d):
    use_bg(cv, 's14', [(0, hexc('#f7c77d')), (1, hexc('#e9904f'))], 151)
    cook = prog(t, 3.2, 6.0)
    sx, sy = 540, 600 + e_in(prog(t, 5.2, 6.6)) * 700
    sr = lerp(160, 190, cook) if t < 5.2 else lerp(190, 230, prog(t, 5.2, 6.6))
    sun(cv, sx, sy, sr, t, mix(hexc('#ffd86b'), hexc('#e0a030'), prog(t, 5.4, 6.6)), glow=1.6 * (1 - prog(t, 5.2, 6.6)),
        rays=14 if t < 5.4 else 0)
    ground(cv, 1500, hexc('#9aa5b1'))
    skyline(cv, 1500, 0, hexc('#a7b0ba'), 161, 180, 520, 120, 200)
    # trees falling then concrete
    fall = prog(t, 0.2, 1.4)
    for i, x in enumerate((90, 330, 560, 790, 990)):
        if fall < 1:
            ang = e_in(fall) * 1.4 * (1 if i % 2 else -1)
            # rotate trunk about base
            def R(px, py): return (x + (px - x) * math.cos(ang) - (py - 1500) * math.sin(ang), 1500 + (px - x) * math.sin(ang) + (py - 1500) * math.cos(ang))
            h = 360
            cv.poly([R(x - 22, 1500), R(x + 22, 1500), R(x + 14, 1500 - h * 0.4), R(x - 14, 1500 - h * 0.4)], P['brown'])
            cv.poly([R(x - 120, 1500 - h * 0.35), R(x + 120, 1500 - h * 0.35), R(x, 1500 - h)], P['leaf'])
        sl = e_out(prog(t, 1.2 + i * 0.12, 1.9 + i * 0.12))
        if sl > 0:
            cv.poly([(x - 120, 1500 + 400 * (1 - sl)), (x + 120, 1500 + 400 * (1 - sl)), (x + 120, 1560 + 400 * (1 - sl)), (x - 120, 1560 + 400 * (1 - sl))], hexc('#8a929c'))
    cv.rect(0, 1500, W, 420, hexc('#8a929c'))
    cv.rect(0, 1500, W, 30, hexc('#aab3bd'))
    waves(cv, 0, 1500, W, 420, t, hexc('#ffe0a0'), n=9, a=0.4, lw=12)
    # person getting "matang"
    px = lerp(120, 700, prog(t, 2.0, 7.0))
    skin_ = mix(P['skin'], hexc('#a8612c'), cook)
    person(cv, px, 1700, 1.5, ph=t * 6, flush=cook * 0.5, skin=skin_, mouth='open' if cook > 0.1 else 'smile', sweat=cook, t=t,
           shirt=P['teal'])
    # martabak telor appears on the plate
    m = pop(t, 6.3, 0.7)
    if m > 0:
        mx, my = 540, 1250
        cv.poly(ngon(mx, my + 40, 280 * m, 10, 0.3), hexc('#f2f2f2'))
        cv.fcircle(mx, my, 230 * m, hexc('#d79a3c'), 12, 0.2, 0.12)
        for i in range(8):
            a = i * math.pi / 4 + 0.3
            cv.polyline([(mx + 60 * m * math.cos(a), my + 60 * m * math.sin(a)), (mx + 210 * m * math.cos(a), my + 210 * m * math.sin(a))], 6, hexc('#a9701f'), 0.7)
        cv.fcircle(mx, my, 70 * m, hexc('#ffe27a'), 8, 0.0, 0.1)
        for i in range(4):
            life = (t * 0.7 + i / 4) % 1
            cv.polyline([(mx - 150 + i * 100 + math.sin(t * 4 + i) * 12, my - 250 - life * 120), (mx - 150 + i * 100, my - 320 - life * 120)], 12, P['cream'], 0.5 * (1 - life))


SCENES = [
    ('S1  Dulu 10.00', 0.00, 4.69, s1),
    ('S2  Sekarang 08.00 -> risol mayo', 4.69, 9.77, s2),
    ('S3  Bukan halusinasi / dompet tipis', 9.77, 13.52, s3),
    ('S4  Kota naik suhu / 3 tersangka', 13.52, 18.84, s4),
    ('S5  Tersangka 1: pohon punah', 18.84, 33.34, s5),
    ('S6  Tersangka 2: aspal & beton (siang)', 33.34, 45.20, s6),
    ('S7  Dilepas malam hari -> kamar sauna', 45.20, 55.08, s7),
    ('S8  Tersangka 3: knalpot & AC', 55.08, 66.90, s8),
    ('S9  Kutub utara -> Sahara', 66.90, 73.86, s9),
    ('S10 Urban Heat Island', 73.86, 84.90, s10),
    ('S11 Pemanasan global', 84.90, 89.77, s11),
    ('S12 Air fryer & kipas angin', 89.77, 98.70, s12),
    ('S13 Solusi: ruang hijau', 98.70, 107.99, s13),
    ('S14 Beton -> martabak telor', 107.99, 115.20, s14),
]


CONFIG = dict(transition="shard", tw0=0.15, tw1=0.40, fps=30)   # energetic explainer: triangle-shard wipes
