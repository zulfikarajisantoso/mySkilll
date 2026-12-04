"""Low-poly 2D drawing kit (cv2 + numpy). All animation is a pure function of time."""
import math, random
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
import os, glob
def _find_font():
    here = os.path.dirname(os.path.abspath(__file__))
    cands = [os.path.join(here, '..', 'assets', 'fonts', 'Poppins-Bold.ttf'),
             '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',
             '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf']
    for c in cands:
        if os.path.exists(c): return os.path.abspath(c)
    g = glob.glob('/usr/share/fonts/**/*Bold*.ttf', recursive=True)
    if g: return g[0]
    raise RuntimeError('No bold TTF font found; copy Poppins-Bold.ttf to assets/fonts/')
FONT = _find_font()


def hexc(h):
    h = h.lstrip('#')
    return (int(h[4:6], 16), int(h[2:4], 16), int(h[0:2], 16))  # BGR


P = {k: hexc(v) for k, v in dict(
    navy='#1d2b45', deep='#264653', teal='#2a9d8f', mint='#8ab17d', leaf='#4f9d69', leaf2='#3d8456',
    sand='#e9c46a', orange='#f4a261', coral='#e76f51', cream='#fff3dc', sky='#8ecae6', ice='#cdeefa',
    dusk='#6d597a', grey='#6b7280', asphalt='#3b4252', concrete='#9aa5b1', skin='#f1c27d',
    red='#d64550', brown='#8a5a3c', white='#ffffff', gold='#e0a030', night='#14213d',
    rose='#e5658a', plum='#4a3a6b', lav='#b9a7e0', peach='#ffb88c', mist='#9fb0cc', slate='#5b6b8c', warmw='#fff3dc').items()}


def clamp(x, a=0.0, b=1.0): return a if x < a else b if x > b else x
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= a else 0.0)
def lerp(a, b, u): return a + (b - a) * u
def e_out(u): return 1 - (1 - u) ** 3
def e_in(u): return u ** 3
def e_io(u): return 3 * u * u - 2 * u ** 3
def e_back(u):
    c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
def pop(t, t0, dur=0.45): return 0.0 if t < t0 else e_back(prog(t, t0, t0 + dur))


def mix(a, b, u):
    u = clamp(u)
    return tuple(int(a[i] + (b[i] - a[i]) * u) for i in range(3))


def shade(c, k): return mix(c, (255, 255, 255), k) if k > 0 else mix(c, (0, 0, 0), -k)


def vgrad(stops, u):
    for i in range(len(stops) - 1):
        (p0, c0), (p1, c1) = stops[i], stops[i + 1]
        if u <= p1:
            return mix(c0, c1, (u - p0) / max(1e-6, p1 - p0))
    return stops[-1][1]


def ngon(cx, cy, r, n=8, rot=0.0):
    return [(cx + r * math.cos(rot + 2 * math.pi * i / n), cy + r * math.sin(rot + 2 * math.pi * i / n)) for i in range(n)]


_spr = {}
def sprite(txt, size):
    k = (txt, size)
    if k not in _spr:
        f = ImageFont.truetype(FONT, size)
        d = ImageDraw.Draw(Image.new('L', (4, 4)))
        sp = int(size * 0.22)
        bb = d.multiline_textbbox((0, 0), txt, font=f, align='center', spacing=sp)
        w, h = int(bb[2] - bb[0]) + 8, int(bb[3] - bb[1]) + 8
        im = Image.new('L', (w, h), 0)
        ImageDraw.Draw(im).multiline_text((4 - bb[0], 4 - bb[1]), txt, font=f, fill=255, align='center', spacing=sp)
        _spr[k] = np.asarray(im, np.float32) / 255.0
    return _spr[k]


class Cv:
    def __init__(s, im=None):
        s.im = np.zeros((H, W, 3), np.uint8) if im is None else im

    # ---- primitives -------------------------------------------------
    def poly(s, pts, col, a=1.0):
        if a <= 0.01: return
        p = np.asarray(pts, np.float32)
        if a >= 0.99:
            cv2.fillPoly(s.im, [np.round(p * 16).astype(np.int32)], col, cv2.LINE_AA, 4)
            return
        x0, y0 = max(0, int(p[:, 0].min()) - 2), max(0, int(p[:, 1].min()) - 2)
        x1, y1 = min(W, int(p[:, 0].max()) + 3), min(H, int(p[:, 1].max()) + 3)
        if x1 <= x0 or y1 <= y0: return
        roi = s.im[y0:y1, x0:x1]
        ov = roi.copy()
        q = (p - [x0, y0]) * 16
        cv2.fillPoly(ov, [np.round(q).astype(np.int32)], col, cv2.LINE_AA, 4)
        cv2.addWeighted(ov, a, roi, 1 - a, 0, roi)

    def polyline(s, pts, w, col, a=1.0, closed=False):
        if a <= 0.01: return
        p = np.asarray(pts, np.float32)
        x0, y0 = max(0, int(p[:, 0].min() - w) - 2), max(0, int(p[:, 1].min() - w) - 2)
        x1, y1 = min(W, int(p[:, 0].max() + w) + 3), min(H, int(p[:, 1].max() + w) + 3)
        if x1 <= x0 or y1 <= y0: return
        roi = s.im[y0:y1, x0:x1]
        ov = roi.copy() if a < 0.99 else roi
        q = np.round((p - [x0, y0]) * 16).astype(np.int32)
        cv2.polylines(ov, [q], closed, col, max(1, int(w)), cv2.LINE_AA, 4)
        if a < 0.99: cv2.addWeighted(ov, a, roi, 1 - a, 0, roi)

    def rect(s, x, y, w, h, col, a=1.0): s.poly([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], col, a)

    def fill(s, col, a=1.0):
        if a >= 0.99: s.im[:] = col
        elif a > 0.01: cv2.addWeighted(np.full_like(s.im, col), a, s.im, 1 - a, 0, s.im)

    def circle(s, cx, cy, r, col, a=1.0, n=10, rot=0.0):
        if r > 0.5: s.poly(ngon(cx, cy, r, n, rot), col, a)

    def fcircle(s, cx, cy, r, col, n=8, rot=0.0, amp=0.16, a=1.0):
        """faceted disc: triangle fan, lit from upper-left"""
        if r < 1: return
        pts = ngon(cx, cy, r, n, rot)
        for i in range(n):
            am = rot + 2 * math.pi * (i + 0.5) / n
            k = amp * math.cos(am + 2.36)
            s.poly([(cx, cy), pts[i], pts[(i + 1) % n]], shade(col, k), a)

    def limb(s, p0, p1, w0, col, w1=None, a=1.0):
        w1 = w0 if w1 is None else w1
        dx, dy = p1[0] - p0[0], p1[1] - p0[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        s.poly([(p0[0] + nx * w0 / 2, p0[1] + ny * w0 / 2), (p1[0] + nx * w1 / 2, p1[1] + ny * w1 / 2),
                (p1[0] - nx * w1 / 2, p1[1] - ny * w1 / 2), (p0[0] - nx * w0 / 2, p0[1] - ny * w0 / 2)], col, a)

    def text(s, txt, cx, cy, size, col, a=1.0, sc=1.0):
        if a <= 0.01 or sc <= 0.01: return
        m = sprite(txt, size)
        if abs(sc - 1) > 1e-3:
            m = cv2.resize(m, (max(1, int(m.shape[1] * sc)), max(1, int(m.shape[0] * sc))), interpolation=cv2.INTER_LINEAR)
        h, w = m.shape
        x0, y0 = int(cx - w / 2), int(cy - h / 2)
        xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
        if xb <= xa or yb <= ya: return
        mm = (m[ya - y0:yb - y0, xa - x0:xb - x0] * a)[:, :, None]
        roi = s.im[ya:yb, xa:xb]
        roi[:] = (roi * (1 - mm) + np.array(col, np.float32) * mm).astype(np.uint8)

    def tag(s, txt, cx, cy, size=54, fg=None, bg=None, sc=1.0, a=1.0, pad=30):
        if sc <= 0.02 or a <= 0.01: return
        fg = P['cream'] if fg is None else fg
        bg = P['navy'] if bg is None else bg
        m = sprite(txt, size)
        hh0, ww0 = m.shape
        hw, hh = (ww0 / 2 + pad) * sc, (hh0 / 2 + pad * 0.55) * sc
        c = min(hh * 0.55, 40)
        pts = [(cx - hw + c, cy - hh), (cx + hw - c, cy - hh), (cx + hw, cy - hh + c), (cx + hw, cy + hh - c),
               (cx + hw - c, cy + hh), (cx - hw + c, cy + hh), (cx - hw, cy + hh - c), (cx - hw, cy - hh + c)]
        s.poly([(p[0] + 8 * sc, p[1] + 10 * sc) for p in pts], (0, 0, 0), 0.22 * a)
        s.poly(pts, bg, a)
        s.poly([pts[0], pts[1], pts[2], (cx + hw, cy), (cx - hw, cy), pts[7]], shade(bg, 0.10), a)
        s.text(txt, cx, cy, size, fg, a, sc)

    def badge(s, n, cx, cy, r=58, sc=1.0, col=None):
        if sc <= 0.02: return
        col = P['coral'] if col is None else col
        s.fcircle(cx + 6, cy + 8, r * sc, (0, 0, 0), n=8, rot=0.39, amp=0, a=0.22)
        s.fcircle(cx, cy, r * sc, col, n=8, rot=0.39, amp=0.14)
        s.text(str(n), cx, cy - 2, 66, P['cream'], 1, sc)


# ---------------------------------------------------------------------
_bg = {}
def lowpoly_bg(key, stops, seed=1, w=W, h=H, cell=190, jit=0.3, var=0.06, horizontal=False):
    k = (key, str(stops), w, h)
    if k in _bg: return _bg[k]
    rnd = random.Random(seed)
    cols, rows = int(w / cell) + 3, int(h / cell) + 3
    pts = [[(i * cell - cell + rnd.uniform(-jit, jit) * cell, j * cell - cell + rnd.uniform(-jit, jit) * cell)
            for i in range(cols)] for j in range(rows)]
    im = np.zeros((h, w, 3), np.uint8)
    for j in range(rows - 1):
        for i in range(cols - 1):
            a, b, c, d = pts[j][i], pts[j][i + 1], pts[j + 1][i + 1], pts[j + 1][i]
            tris = [(a, b, c), (a, c, d)] if (i + j) % 2 else [(a, b, d), (b, c, d)]
            for tr in tris:
                cx = sum(p[0] for p in tr) / 3; cy = sum(p[1] for p in tr) / 3
                u = clamp((cx if horizontal else cy) / (w if horizontal else h))
                col = shade(vgrad(stops, u), rnd.uniform(-var, var))
                cv2.fillPoly(im, [np.round(np.array(tr)).astype(np.int32)], col, cv2.LINE_8)
    _bg[k] = im
    return im


def use_bg(cv, key, stops, seed=1):
    """Fill the whole frame with a cached low-poly gradient background."""
    im = lowpoly_bg(key, stops, seed, w=W + 400)
    cv.im[:] = im[:H, 200:200 + W]


# ---------------------------------------------------------------------
_sk = {}
def skyline(cv, base_y, scroll, col, seed, hmin, hmax, wmin, wmax, span=2400, windows=False, lit=0.35, t=0.0, side=0.14):
    k = (seed, hmin, hmax, wmin, wmax, span)
    if k not in _sk:
        rnd = random.Random(seed); x = 0; L = []
        while x < span:
            w = rnd.randint(wmin, wmax); h = rnd.randint(hmin, hmax)
            L.append((x, w, h, rnd.choice([0, 0, 1, 2]), rnd.random()))
            x += w + rnd.randint(0, 14)
        _sk[k] = L
    for (x, w, h, roof, r) in _sk[k]:
        xx = (x - scroll) % span - wmax
        if xx > W or xx + w < 0: continue
        top = base_y - h
        cv.rect(xx, top, w, h + 4, col)
        cv.rect(xx + w * (1 - 0.34), top, w * 0.34, h + 4, shade(col, -side))
        if roof == 1: cv.poly([(xx, top), (xx + w, top), (xx + w * 0.55, top - w * 0.28)], shade(col, 0.08))
        elif roof == 2:
            cv.rect(xx + w * 0.2, top - 38, w * 0.5, 40, shade(col, 0.06))
            cv.rect(xx + w * 0.62, top - 38, w * 0.08, 40, shade(col, -0.05))
        if windows:
            cw, ch = 22, 30
            nx = max(1, int((w - 20) // 42))
            for j in range(int((h - 40) // 56)):
                for i in range(nx):
                    wx = xx + 14 + i * 42; wy = top + 22 + j * 56
                    on = ((i * 7 + j * 13 + int(r * 100)) % 10) / 10 < lit
                    cv2.rectangle(cv.im, (int(wx), int(wy)), (int(wx + cw), int(wy + ch)),
                                  P['sand'] if on else shade(col, -0.22), -1)


def tree(cv, x, y, h, col=None, sway=0.0, sc=1.0, trunk=None):
    if sc <= 0.02: return
    col = P['leaf'] if col is None else col
    trunk = P['brown'] if trunk is None else trunk
    h *= sc
    tw = h * 0.08
    cv.poly([(x - tw, y), (x + tw, y), (x + tw * 0.6, y - h * 0.38), (x - tw * 0.6, y - h * 0.38)], trunk)
    cv.poly([(x, y), (x + tw, y), (x + tw * 0.6, y - h * 0.38), (x, y - h * 0.38)], shade(trunk, -0.15))
    for i in range(3):
        by = y - h * (0.22 + i * 0.22); w = h * (0.40 - i * 0.07); top = by - h * 0.36
        sx = sway * (i + 1) * h * 0.012
        ap = (x + sx, top)
        cv.poly([(x - w, by), (x, by), ap], shade(col, 0.10 - i * 0.02))
        cv.poly([(x, by), (x + w, by), ap], shade(col, -0.12 - i * 0.02))


def building(cv, x, y, w, h, col, win=None, lit=0.4, roof=0, t=0.0, seed=0):
    """y = ground line, building grows up"""
    top = y - h
    cv.rect(x, top, w, h, col)
    cv.rect(x + w * 0.68, top, w * 0.32, h, shade(col, -0.14))
    if roof == 1: cv.poly([(x - 6, top), (x + w + 6, top), (x + w * 0.5, top - w * 0.3)], shade(col, -0.05))
    if win:
        cols, rows = win
        mw, mh = w / (cols * 1.9), h * 0.55 / rows
        for j in range(rows):
            for i in range(cols):
                wx = x + w * 0.1 + i * (w * 0.8 / cols); wy = top + h * 0.08 + j * (h * 0.7 / rows)
                on = ((i * 5 + j * 11 + seed) % 10) / 10 < lit
                cv.rect(wx, wy, mw, mh, P['sand'] if on else shade(col, -0.25))


def sun(cv, x, y, r, t, col=None, rays=14, glow=1.0, a=1.0):
    col = P['sand'] if col is None else col
    cv.circle(x, y, r * 2.3, col, 0.10 * glow * a, 12)
    cv.circle(x, y, r * 1.7, col, 0.16 * glow * a, 12)
    for i in range(rays):
        ang = t * 0.35 + i * 2 * math.pi / rays
        pul = 1 + 0.16 * math.sin(t * 5 + i)
        r0, r1, hw = r * 1.25, r * 1.25 + r * 0.55 * pul, 0.11
        cv.poly([(x + r0 * math.cos(ang - hw), y + r0 * math.sin(ang - hw)),
                 (x + r1 * math.cos(ang), y + r1 * math.sin(ang)),
                 (x + r0 * math.cos(ang + hw), y + r0 * math.sin(ang + hw))], shade(col, 0.15), a)
    cv.fcircle(x, y, r, col, 10, t * 0.3, 0.14, a)


def cloud(cv, x, y, s, col=None, a=1.0):
    col = P['cream'] if col is None else col
    for dx, dy, r in ((-60, 0, 44), (-10, -26, 56), (50, -6, 46), (95, 8, 32)):
        cv.circle(x + dx * s, y + dy * s, r * s, col, a, 7, 0.3)
    cv.rect(x - 85 * s, y + 6 * s, 200 * s, 34 * s, shade(col, -0.08), a)


def waves(cv, x, y, w, h, t, col, n=4, a=0.5, lw=8, up=True):
    for i in range(n):
        bx = x + (i + 0.5) * w / n
        pts = []
        for k in range(14):
            u = k / 13
            yy = y - u * h if up else y + u * h
            pts.append((bx + math.sin(t * 4 + u * 7 + i * 1.7) * (10 + 10 * u), yy))
        cv.polyline(pts, lw, col, a * (0.7 + 0.3 * math.sin(t * 3 + i)))


def harrow(cv, x0, y0, x1, y1, w, col, a=1.0):
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    hl = w * 2.4
    cv.limb((x0, y0), (x1 - ux * hl * 0.6, y1 - uy * hl * 0.6), w, col, a=a)
    nx, ny = -uy, ux
    cv.poly([(x1, y1), (x1 - ux * hl + nx * w * 1.2, y1 - uy * hl + ny * w * 1.2),
             (x1 - ux * hl - nx * w * 1.2, y1 - uy * hl - ny * w * 1.2)], col, a)


def thermo(cv, cx, cy, h, level, t=0.0, sc=1.0):
    """cy = bulb centre. level 0..1"""
    if sc <= 0.02: return
    sh = math.sin(t * 40) * 3 * clamp((level - 0.85) * 6) if level > 0.85 else 0
    cx += sh
    tw, br = 30 * sc, 56 * sc
    top = cy - h * sc
    cv.poly([(cx - tw - 8, top - 8), (cx + tw + 8, top - 8), (cx + tw + 8, cy), (cx - tw - 8, cy)], P['cream'])
    cv.circle(cx, cy, br + 8, P['cream'], 1, 10, 0.2)
    cv.poly([(cx - tw + 6, top + 8), (cx + tw - 6, top + 8), (cx + tw - 6, cy), (cx - tw + 6, cy)], shade(P['ice'], 0.3))
    col = mix(P['sky'], P['red'], level)
    cv.circle(cx, cy, br, col, 1, 10, 0.2)
    ty = cy - level * (h * sc - 30 * sc)
    cv.poly([(cx - tw * 0.45, ty), (cx + tw * 0.45, ty), (cx + tw * 0.45, cy), (cx - tw * 0.45, cy)], col)
    cv.poly([(cx, ty), (cx + tw * 0.45, ty), (cx + tw * 0.45, cy), (cx, cy)], shade(col, -0.12))
    for i in range(6):
        yy = top + 24 + i * (h * sc - 60 * sc) / 5
        cv.rect(cx + tw + 14, yy - 3, 30 * sc if i % 2 == 0 else 18 * sc, 6, P['cream'])


# ---------------------------------------------------------------------
def person(cv, x, y, s=1.0, ph=0.0, flush=0.0, shirt=None, pants=None, hair=None, skin=None, d=1,
           mouth='smile', sweat=0.0, hand=None, t=0.0, cool=0.0, hand_b=None):
    shirt = P['teal'] if shirt is None else shirt
    pants = P['deep'] if pants is None else pants
    hair = P['navy'] if hair is None else hair
    skin = P['skin'] if skin is None else skin
    sk = mix(skin, P['coral'], flush * 0.65)
    sk = mix(sk, P['sky'], cool * 0.25)

    def T(px, py): return (x + px * s * d, y + py * s)

    sw = math.sin(ph)
    hip, sho = (0, -104), (0, -208)
    # back arm
    a_b = -sw * 0.7
    hb = (sho[0] + 78 * math.sin(a_b), sho[1] + 78 * math.cos(a_b)) if hand_b is None else hand_b
    cv.limb(T(*sho), T(*hb), 22 * s, shade(shirt, -0.28))
    cv.circle(*T(*hb), 10 * s, shade(sk, -0.12), 1, 6)
    # legs
    for sgn, k in ((-1, -0.22), (1, 0.0)):
        ang = sw * sgn * 0.6
        lift = max(0, math.cos(ph) * sgn) * 10
        foot = (hip[0] + 104 * math.sin(ang), hip[1] + 104 * math.cos(ang) - lift)
        col = shade(pants, k)
        cv.limb(T(*hip), T(*foot), 28 * s, col, 22 * s)
        fx, fy = foot
        cv.poly([T(fx - 10, fy - 12), T(fx + 8, fy - 12), T(fx + 36, fy + 2), T(fx - 10, fy + 2)], shade(P['night'], 0.06 if sgn > 0 else -0.05))
    # torso
    cv.poly([T(-36, -214), T(36, -214), T(30, -100), T(-30, -100)], shirt)
    cv.poly([T(0, -214), T(36, -214), T(30, -100), T(0, -100)], shade(shirt, -0.14))
    cv.poly([T(-30, -100), T(30, -100), T(30, -84), T(-30, -84)], pants)
    # neck/head
    cv.poly([T(-10, -222), T(10, -222), T(10, -240), T(-10, -240)], shade(sk, -0.18))
    hc = T(0, -272)
    cv.fcircle(hc[0], hc[1], 42 * s, sk, 8, 0.39, 0.10)
    cv.poly([T(-44, -270), T(-40, -300), T(-16, -318), T(18, -316), T(42, -298), T(46, -270),
             T(32, -282), T(12, -294), T(-14, -288), T(-30, -276)], hair)
    cv.poly([T(-14, -318), T(18, -316), T(42, -298), T(12, -300)], shade(hair, 0.12))
    for ex in (-8, 20):
        e = T(ex, -270)
        cv.poly([(e[0] - 4 * s, e[1] - 6 * s), (e[0] + 4 * s, e[1] - 6 * s), (e[0] + 4 * s, e[1] + 6 * s), (e[0] - 4 * s, e[1] + 6 * s)], P['night'])
    if mouth == 'smile':
        cv.polyline([T(0, -250), T(10, -245), T(22, -251)], max(2, 3 * s), P['night'])
    elif mouth == 'open':
        cv.circle(*T(11, -246), 7 * s, P['night'], 1, 6)
    elif mouth == 'sad':
        cv.polyline([T(0, -243), T(11, -250), T(23, -243)], max(2, 3 * s), P['night'])
    elif mouth == 'flat':
        cv.polyline([T(2, -247), T(22, -247)], max(2, 3 * s), P['night'])
    elif mouth == 'big':
        cv.poly([T(-2, -251), T(24, -251), T(11, -234)], P['night'])
    if sweat > 0:
        for i in range(3):
            life = (t * 1.3 + i / 3) % 1
            dx, dy = (-38 + i * 34) * 1.0, -300 + life * 70
            c = T(dx, dy)
            cv.poly([(c[0], c[1] - 10 * s), (c[0] + 6 * s, c[1] + 2 * s), (c[0], c[1] + 10 * s), (c[0] - 6 * s, c[1] + 2 * s)],
                    P['sky'], sweat * (1 - life) * 0.95)
    # front arm
    if hand is None:
        a_f = sw * 0.7
        hf = (sho[0] + 78 * math.sin(a_f), sho[1] + 78 * math.cos(a_f))
    else:
        hf = hand
    cv.limb(T(*sho), T(*hf), 24 * s, shade(shirt, -0.04))
    cv.circle(*T(*hf), 11 * s, sk, 1, 6)


# ---------------------------------------------------------------------
def puffs(cv, x, y, t, dx=-1, n=5, col=None, up=140, sz=1.0, a=0.8, speed=0.9):
    col = P['orange'] if col is None else col
    for k in range(n):
        life = (t * speed + k / n) % 1
        px, py = x + dx * life * 150 * sz, y - life * up * sz
        cv.circle(px, py, (10 + life * 44) * sz, mix(col, P['grey'], life), (1 - life) * a, 7, k)


def moto(cv, x, y, s=1.0, d=1, col=None, t=0.0, speed=1.0):
    col = P['coral'] if col is None else col

    def T(px, py): return (x + px * s * d, y + py * s)
    for wx in (-56, 56):
        c = T(wx, -30)
        cv.fcircle(c[0], c[1], 30 * s, P['night'], 8, -t * 14 * speed * d, 0.35)
        cv.circle(c[0], c[1], 12 * s, P['concrete'], 1, 6)
    cv.limb(T(-30, -48), T(-86, -40), 12 * s, P['grey'])
    cv.poly([T(-62, -72), T(-22, -102), T(40, -102), T(62, -64), T(30, -46), T(-30, -46)], col)
    cv.poly([T(10, -102), T(52, -96), T(64, -64), T(30, -62)], shade(col, 0.15))
    cv.limb(T(50, -92), T(56, -34), 8 * s, P['grey'])
    cv.limb(T(46, -104), T(66, -122), 8 * s, P['night'])
    cv.poly([T(62, -86), T(76, -82), T(76, -70), T(62, -72)], P['sand'])
    cv.poly([T(-34, -102), T(10, -106), T(10, -112), T(-34, -110)], P['night'])
    # rider
    cv.limb(T(-14, -108), T(8, -170), 34 * s, P['deep'], 30 * s)
    cv.limb(T(2, -160), T(60, -120), 16 * s, shade(P['deep'], 0.05))
    cv.fcircle(*T(14, -192), 22 * s, P['sand'], 7, 0.3, 0.1)
    cv.poly([T(-8, -192), T(14, -218), T(38, -200), T(34, -190), T(-8, -188)], P['coral'] if col != P['coral'] else P['dusk'])
    puffs(cv, *T(-90, -42), t, dx=-d, col=P['orange'], sz=s)


def car(cv, x, y, s=1.0, d=1, col=None, t=0.0):
    col = P['sky'] if col is None else col

    def T(px, py): return (x + px * s * d, y + py * s)
    cv.poly([T(-112, -38), T(-106, -76), T(-60, -82), T(-34, -120), T(48, -120), T(88, -82), T(118, -74), T(122, -38)], col)
    cv.poly([T(-34, -120), T(48, -120), T(88, -82), T(-60, -82)], shade(col, 0.1))
    cv.poly([T(-34, -80), T(-14, -112), T(14, -112), T(14, -80)], P['night'])
    cv.poly([T(26, -80), T(26, -112), T(44, -112), T(70, -80)], P['night'])
    cv.poly([T(-112, -38), T(122, -38), T(122, -50), T(-112, -50)], shade(col, -0.18))
    cv.poly([T(108, -66), T(122, -66), T(122, -56), T(108, -56)], P['sand'])
    for wx in (-66, 72):
        c = T(wx, -26)
        cv.fcircle(c[0], c[1], 27 * s, P['night'], 8, -t * 12 * d, 0.35)
        cv.circle(c[0], c[1], 10 * s, P['concrete'], 1, 6)
    cv.limb(T(-116, -34), T(-134, -30), 10 * s, P['grey'])
    puffs(cv, *T(-138, -32), t, dx=-d, col=P['orange'], sz=s * 1.1, n=6)


def ac_unit(cv, x, y, w, h, t, col=None, blow=True, d=1):
    col = P['concrete'] if col is None else col
    cv.poly([(x + 10, y + 12), (x + w + 10, y + 12), (x + w + 10, y + h + 12), (x + 10, y + h + 12)], (0, 0, 0), 0.2)
    cv.rect(x, y, w, h, col)
    cv.rect(x, y, w, h * 0.12, shade(col, 0.2))
    cv.rect(x + w * 0.72, y, w * 0.28, h, shade(col, -0.15))
    c = (x + w * 0.36, y + h * 0.52)
    cv.fcircle(c[0], c[1], h * 0.36, P['night'], 10, 0.0, 0.1)
    for i in range(3):
        ang = t * 9 + i * 2 * math.pi / 3
        r = h * 0.3
        cv.poly([c, (c[0] + r * math.cos(ang - 0.5), c[1] + r * math.sin(ang - 0.5)),
                 (c[0] + r * math.cos(ang + 0.3), c[1] + r * math.sin(ang + 0.3))], P['sky'] if i else P['ice'])
    cv.circle(c[0], c[1], h * 0.06, P['concrete'], 1, 6)
    if blow:
        for i in range(4):
            yy = y + h * (0.2 + 0.2 * i)
            pts = [(x + w + 12 + k * 28 * d if d > 0 else x - 12 - k * 28, yy + math.sin(t * 5 + k * 0.9 + i) * 10) for k in range(10)]
            cv.polyline(pts, 8, P['coral'], 0.55)


def fan(cv, x, y, s, t, col=None, flip=1):
    col = P['teal'] if col is None else col
    cv.poly([(x - 70 * s, y), (x + 70 * s, y), (x + 46 * s, y - 24 * s), (x - 46 * s, y - 24 * s)], shade(col, -0.2))
    cv.limb((x, y - 20 * s), (x, y - 190 * s), 16 * s, P['concrete'])
    c = (x, y - 250 * s)
    cv.fcircle(c[0], c[1], 96 * s, shade(col, 0.5), 12, 0.0, 0.05, 0.55)
    for i in range(3):
        ang = t * 16 + i * 2 * math.pi / 3
        cv.poly([c, (c[0] + 82 * s * math.cos(ang - 0.4), c[1] + 82 * s * math.sin(ang - 0.4)),
                 (c[0] + 82 * s * math.cos(ang + 0.4), c[1] + 82 * s * math.sin(ang + 0.4))], col)
    cv.polyline(ngon(c[0], c[1], 98 * s, 12), 5, P['concrete'], 1, True)
    cv.circle(c[0], c[1], 14 * s, P['night'], 1, 6)


def house(cv, x, y, w, h, wall, roof, glow=None, door=True, t=0.0):
    cv.rect(x, y - h, w, h, wall)
    cv.rect(x + w * 0.7, y - h, w * 0.3, h, shade(wall, -0.13))
    cv.poly([(x - 24, y - h), (x + w + 24, y - h), (x + w * 0.5, y - h - w * 0.34)], roof)
    cv.poly([(x + w * 0.5, y - h - w * 0.34), (x + w + 24, y - h), (x + w * 0.5, y - h)], shade(roof, -0.15))
    if door: cv.rect(x + w * 0.12, y - h * 0.46, w * 0.2, h * 0.46, shade(P['brown'], -0.05))
    wc = glow if glow else shade(wall, -0.3)
    cv.rect(x + w * 0.42, y - h * 0.7, w * 0.24, h * 0.3, wc)
    if glow: cv.rect(x + w * 0.42, y - h * 0.7, w * 0.12, h * 0.3, shade(glow, 0.2))


def globe(cv, cx, cy, r, t, heat):
    oc = mix(P['sky'], P['coral'], heat)
    land = mix(P['leaf'], P['sand'], heat)
    x0, y0 = int(cx - r), int(cy - r)
    size = int(2 * r)
    sub = Cv(np.zeros((size, size, 3), np.uint8))
    sub_im = sub.im
    # draw ocean facets into sub canvas via a local offset
    n = 14
    pts = ngon(r, r, r, n, 0.1)
    for i in range(n):
        am = 0.1 + 2 * math.pi * (i + 0.5) / n
        cv2.fillPoly(sub_im, [np.round(np.array([(r, r), pts[i], pts[(i + 1) % n]])).astype(np.int32)],
                     shade(oc, 0.15 * math.cos(am + 2.36)), cv2.LINE_8)
    conts = [[(0.05, 0.3), (0.3, 0.18), (0.5, 0.3), (0.42, 0.55), (0.25, 0.7), (0.1, 0.5)],
             [(0.62, 0.22), (0.85, 0.28), (0.95, 0.5), (0.8, 0.72), (0.66, 0.5)],
             [(0.35, 0.72), (0.55, 0.78), (0.5, 0.95), (0.33, 0.88)]]
    off = (t * 0.06) % 1.0
    for k in (-1, 0, 1):
        for c in conts:
            q = np.array([((u + off + k) * 2 * r, v * 2 * r) for u, v in c])
            cv2.fillPoly(sub_im, [np.round(q).astype(np.int32)], land, cv2.LINE_8)
            q2 = np.array([((u + off + k) * 2 * r, v * 2 * r) for u, v in c[:3] + [c[0]]])
            cv2.fillPoly(sub_im, [np.round(q2).astype(np.int32)], shade(land, 0.12), cv2.LINE_8)
    mask = np.zeros((size, size), np.uint8)
    cv2.fillPoly(mask, [np.round(np.array(ngon(r, r, r - 1, 28))).astype(np.int32)], 255, cv2.LINE_AA)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + size), min(H, y0 + size)
    if xb <= xa or yb <= ya: return
    m = (mask[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32) / 255)[:, :, None]
    roi = cv.im[ya:yb, xa:xb]
    roi[:] = (roi * (1 - m) + sub_im[ya - y0:yb - y0, xa - x0:xb - x0] * m).astype(np.uint8)


def iris(cv, drawA, drawB, p, center, color=None):
    """octagonal iris wipe from A to B"""
    if p <= 0: drawA(cv); return
    if p >= 1: drawB(cv); return
    drawA(cv)
    tmp = Cv(np.zeros_like(cv.im))
    drawB(tmp)
    R = 1500 * e_io(p)
    mask = np.zeros((H, W), np.uint8)
    cv2.fillPoly(mask, [np.round(np.array(ngon(center[0], center[1], R, 8, 0.39))).astype(np.int32)], 255)
    np.copyto(cv.im, tmp.im, where=mask[:, :, None] > 0)
    cv.polyline(ngon(center[0], center[1], R, 8, 0.39), 10, color or P['cream'], 0.9, True)


def shard_wipe(out, A, B, p):
    """low-poly triangle shard transition between two frames (numpy)"""
    cols, rows = 6, 11
    cw, rh = W / cols, H / rows
    mask = np.zeros((H, W), np.uint8)
    for j in range(rows):
        for i in range(cols):
            x0, y0 = i * cw, j * rh
            for tri in (((x0, y0), (x0 + cw, y0), (x0, y0 + rh)), ((x0 + cw, y0), (x0 + cw, y0 + rh), (x0, y0 + rh))):
                cx = sum(q[0] for q in tri) / 3; cy = sum(q[1] for q in tri) / 3
                delay = 0.5 * ((cx / W) * 0.6 + (cy / H) * 0.4) + 0.06 * ((i * 7 + j * 3) % 5) / 5
                u = clamp((p - delay) / 0.45)
                if u <= 0: continue
                u = e_out(u) * 1.15
                q = np.array([(cx + (px - cx) * u, cy + (py - cy) * u) for px, py in tri])
                cv2.fillPoly(mask, [np.round(q * 8).astype(np.int32)], 255, cv2.LINE_AA, 3)
    m = (mask.astype(np.float32) / 255)[:, :, None]
    out[:] = (A * (1 - m) + B * m).astype(np.uint8)
