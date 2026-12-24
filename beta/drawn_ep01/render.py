#!/usr/bin/env python3
"""BETA TEST ONLY (Matt, 2026-12-24). Not part of the daily pipeline.

The same 30-second Mary Celeste cut as beta/photoreal_ep01 and beta/stills_ep01, with every picture drawn here:
no photographs, no generated images. Vector drawing (cairo) at 2160x3840, lit and animated per frame: the sea
moves, the ship rolls, a lantern swings, the wheel turns. Lettering is drawn at 4K as well.

  python3 beta/drawn_ep01/render.py OUT.mp4              full render
  python3 beta/drawn_ep01/render.py stills DIR [t ...]   full-size frames to look at
"""
import os, sys, math, subprocess
import numpy as np, cv2
import cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
W, H, FPS = 2160, 3840, 30
VOICE = os.path.join(ROOT, "beta", "photoreal_ep01", "voice.mp3"); MUSIC = os.path.join(ROOT, "audio", "bed_cello.mp3")
TIMES = [(0.0, 5.96), (6.24, 8.32), (8.44, 10.64), (10.68, 13.36), (13.44, 15.68), (15.84, 19.04), (19.2, 21.12)]
CUTS = [0.0, 6.12, 10.66, 13.40, 19.12]          # scene starts; each picture arrives with its sentence
DUR = 28.42
INK = (233, 221, 196); DIM = (160, 166, 164); ACC = (206, 66, 52)
TAU = 2 * math.pi
rng = np.random.default_rng(7)


def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def rgb(c, a=1.0): return (c[0] / 255, c[1] / 255, c[2] / 255, a)


# ---------------------------------------------------------------- surfaces
_keep = []
def surf_from(arr):
    """BGRA premultiplied uint8 array -> cairo surface (the array is kept alive)."""
    arr = np.ascontiguousarray(arr); _keep.append(arr)
    return cairo.ImageSurface.create_for_data(memoryview(arr.reshape(-1)), cairo.FORMAT_ARGB32, arr.shape[1], arr.shape[0], arr.shape[1] * 4)

def new(w, h):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(w), int(h)); return s, cairo.Context(s)

def as_array(s):
    return np.frombuffer(s.get_data(), np.uint8).reshape(s.get_height(), s.get_width(), 4)

def blurred(s, sigma, gain=1.0):
    """A blurred copy of a surface (done at quarter size)."""
    a = as_array(s); h, w = a.shape[:2]
    q = cv2.resize(a, (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    q = cv2.GaussianBlur(q, (0, 0), sigma / 4)
    if gain != 1.0: q = cv2.convertScaleAbs(q, alpha=gain)
    return surf_from(cv2.resize(q, (w, h), interpolation=cv2.INTER_LINEAR))

def mask_surface(mask, color):
    """float mask 0..1 (h, w) + colour -> premultiplied surface."""
    m = np.nan_to_num(np.clip(mask, 0, 1)).astype(np.float32); a = np.empty(m.shape + (4,), np.uint8)
    a[..., 0] = (color[2] * m); a[..., 1] = (color[1] * m); a[..., 2] = (color[0] * m); a[..., 3] = (255 * m)
    return surf_from(a)

def noise(w, h, sig, seed):
    r = np.random.default_rng(seed).normal(0, 1, (h // 8 + 1, w // 8 + 1)).astype(np.float32)
    n = cv2.GaussianBlur(r, (0, 0), sig / 8) + 0.45 * cv2.GaussianBlur(r, (0, 0), sig / 24)
    n = (n - n.min()) / (n.max() - n.min())
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)


# ---------------------------------------------------------------- lettering (drawn at 4K)
FONTS = dict(big="playfair-display-latin-700-normal.woff", it="playfair-display-latin-400-italic.woff",
             mono="DejaVuSansMono.ttf", monob="DejaVuSansMono-Bold.ttf")
FEAT = ["lnum"]          # lining figures: Playfair's default numerals read as "1o" and a dropped 9
def font(kind, size): return ImageFont.truetype(os.path.join(ROOT, "fonts", FONTS[kind]), int(size))

def text_surface(t, kind, size, color, track=0):
    f = font(kind, size)
    if track:
        ws = [f.getlength(ch) + track for ch in t]; w = int(sum(ws) - track) + 8
    else:
        w = int(f.getlength(t, features=FEAT)) + 8
    asc, desc = f.getmetrics(); h = asc + desc + 8
    P = int(size * 0.9) + 30                                    # room for the shadow to die away: no visible box
    im = Image.new("L", (w + 2 * P, h + 2 * P), 0); d = ImageDraw.Draw(im)
    if track:
        x = P
        for ch, cw in zip(t, ws): d.text((x, P), ch, font=f, fill=255); x += cw
    else:
        d.text((P, P), t, font=f, fill=255, features=FEAT)
    m = np.asarray(im, np.float32) / 255
    sh = cv2.GaussianBlur(m, (0, 0), size * 0.20) * 1.25 + cv2.GaussianBlur(m, (0, 0), size * 0.05) * 0.5
    return dict(s=mask_surface(m, color), sh=mask_surface(np.clip(sh, 0, 0.8), (0, 0, 0)), w=w + 2 * P, h=h + 2 * P, line=h, pad=P)

class Lettering:
    """A centred stack of lines; each line fades and rises in at its own time (seconds from scene start)."""
    def __init__(self, top, items):
        self.items = []; y = top
        for it in items:
            if it[0] == "gap": y += it[1]; continue
            kind, t, size, color, at = it[:5]
            if kind == "label": ts = text_surface(t, "mono", size, color, track=size * 0.34)
            elif kind == "big": ts = text_surface(t, "big", size, color)
            else: ts = text_surface(t, "it", size, color)
            self.items.append((ts, y, at)); y += ts["line"] * (1.34 if kind == "label" else 1.02 if kind == "big" else 1.12)
        self.bottom = y
    def draw(self, ctx, t):
        for ts, y, at in self.items:
            k = 1.0 if at < 0 else eout((t - at) / 0.55)
            if k <= 0: continue
            x = (W - ts["w"]) / 2; yy = y - ts["pad"] + 20 + (1 - k) * 26
            ctx.set_source_surface(ts["sh"], x, yy + 6); ctx.paint_with_alpha(0.85 * k)
            ctx.set_source_surface(ts["s"], x, yy); ctx.paint_with_alpha(k)

_hdr = None
def header(ctx):
    global _hdr
    if _hdr is None: _hdr = text_surface("HYSTORI MISTORY   \u00b7   CASE FILE No. 01", "mono", 38, DIM, track=11)
    x = (W - _hdr["w"]) / 2; y = 210 - _hdr["pad"]
    ctx.set_source_surface(_hdr["sh"], x, y + 4); ctx.paint_with_alpha(0.8)
    ctx.set_source_surface(_hdr["s"], x, y); ctx.paint_with_alpha(0.9)
    ctx.set_source_rgba(*rgb(DIM, 0.35)); ctx.set_line_width(2); ctx.move_to(W / 2 - 300, 300); ctx.line_to(W / 2 + 300, 300); ctx.stroke()


# ---------------------------------------------------------------- shared pieces: sky, sea, ship
def make_sky(horizon, seed=3, moon=None):
    s, c = new(W, H)
    g = cairo.LinearGradient(0, 0, 0, horizon)
    for p, col in ((0, (6, 11, 20)), (0.45, (11, 22, 37)), (0.8, (22, 42, 60)), (1, (46, 72, 90))): g.add_color_stop_rgb(p, *[v / 255 for v in col])
    c.set_source(g); c.paint()
    r = np.random.default_rng(seed)
    for _ in range(520):
        x, y = r.uniform(0, W), r.uniform(0, horizon * 0.72); m = r.uniform(0.2, 1) ** 2.2
        c.set_source_rgba(0.86, 0.9, 1.0, (0.25 + 0.7 * m) * (1 - y / (horizon * 0.72)) ** 0.8); c.arc(x, y, 1.2 + 3.2 * m, 0, TAU); c.fill()
    if moon:
        mx, my, mr = moon
        gl, gc = new(W, H)
        for rr, a in ((mr * 7, 0.05), (mr * 3.6, 0.10), (mr * 1.9, 0.22)):
            gc.set_source_rgba(0.72, 0.82, 0.92, a); gc.arc(mx, my, rr, 0, TAU); gc.fill()
        c.set_source_surface(blurred(gl, 150)); c.paint()
        g = cairo.RadialGradient(mx - mr * 0.3, my - mr * 0.3, mr * 0.1, mx, my, mr)
        g.add_color_stop_rgb(0, 0.97, 0.96, 0.90); g.add_color_stop_rgb(1, 0.80, 0.84, 0.84)
        c.set_source(g); c.arc(mx, my, mr, 0, TAU); c.fill()
        c.save(); c.arc(mx, my, mr, 0, TAU); c.clip()
        for dx, dy, rr, a in ((-0.3, -0.25, 0.26, 0.10), (0.25, 0.1, 0.34, 0.09), (-0.1, 0.42, 0.22, 0.08), (0.42, -0.4, 0.16, 0.07), (-0.5, 0.2, 0.14, 0.07)):
            pass
        mm_, mc = new(W, H); r2 = np.random.default_rng(seed + 5)
        for _ in range(9):
            mc.set_source_rgba(0.30, 0.38, 0.45, r2.uniform(0.10, 0.22)); mc.arc(mx + r2.uniform(-0.6, 0.6) * mr, my + r2.uniform(-0.6, 0.6) * mr, r2.uniform(0.15, 0.4) * mr, 0, TAU); mc.fill()
        c.set_source_surface(blurred(mm_, mr * 0.16)); c.paint()
        c.restore()
    return s

def make_clouds(seed, color=(120, 146, 166), amount=0.55, sig=260):
    n = noise(W * 2, 1500, sig, seed)
    a = np.clip((n - 0.50) * 3.2, 0, 1) ** 1.3 * amount
    a *= np.clip(np.sin(np.linspace(0, math.pi, 1500, dtype=np.float32)), 0, 1)[:, None] ** 1.2
    return mask_surface(a, color)

_seacache = {}; _seahold = [None]
def _tile_slope(n, sigma, seed):
    """A tileable field of wave slopes (smooth noise, differenced along the direction of travel)."""
    r = np.random.default_rng(seed).normal(0, 1, (n, n)); f = np.fft.fftfreq(n)
    hgt = np.real(np.fft.ifft2(np.fft.fft2(r) * np.exp(-2 * math.pi ** 2 * sigma ** 2 * (f[:, None] ** 2 + f[None, :] ** 2))))
    g = np.roll(hgt, -1, 0) - np.roll(hgt, 1, 0)
    return (g / g.std()).astype(np.float32)

SEA_LAYERS = [  # texels per unit of distance, amplitude, drift toward the viewer, sideways drift, seed
    (4.0, 0.9, 0.9, 0.3, 1), (11.0, 1.0, 2.2, -0.9, 2), (27.0, 0.9, 4.6, 1.6, 3), (70.0, 0.8, 9.0, -3.0, 4), (160.0, 0.6, 17.0, 5.0, 5), (380.0, 0.45, 30.0, -9.0, 6)]
def sea_surface(t, depth, moon_x, glitter=1.0, speed=1.0):
    """The sea as a lit height field: swell of several sizes in perspective, shaded, with the moon's road on it. Worked
    at quarter size (water is soft) and enlarged; the surface is (W + 480) wide, its top edge the horizon, its x=0 at x=-240."""
    Q = 2
    w4, h4 = (W + 480) // Q, int(depth) // Q + 2
    key = (w4, h4, moon_x)
    if "tex" not in _seacache: _seacache["tex"] = [_tile_slope(512, 5.0, 40 + L[4]) for L in SEA_LAYERS]
    if key not in _seacache:
        ys = ((np.arange(h4, dtype=np.float32) + 0.5) * Q)[:, None]; xs = ((np.arange(w4, dtype=np.float32) + 0.5) * Q - 240)[None, :]
        v = 9000.0 / (ys + 60.0); X = (xs - W / 2) * v / 600.0; dv = 9000.0 / (ys + 60.0) ** 2
        v = np.broadcast_to(v, X.shape).copy(); lods = []
        for (av, amp, _, _, _) in SEA_LAYERS:
            lam = (16.0 / av) / dv                                     # this layer's wavelength on screen, in pixels
            lods.append(np.broadcast_to(np.clip((lam - 5.0) / 9.0, 0, 1) * amp, X.shape).astype(np.float32))
        norm = np.sqrt(sum(l * l for l in lods)) + 0.35
        fade = np.exp(-ys / 560.0)
        base = np.stack([np.broadcast_to(c0 + c1 * fade, X.shape) for c0, c1 in ((0.024, 0.118), (0.040, 0.158), (0.062, 0.175))], -1).astype(np.float32)
        road = (np.exp(-((xs - moon_x) / (46.0 + 0.30 * ys)) ** 2) * (0.5 + 0.5 * np.exp(-ys / 1100.0))).astype(np.float32)
        sheen = (np.exp(-((xs - moon_x) / (420.0 + 0.9 * ys)) ** 2) * np.exp(-ys / 1500.0)).astype(np.float32)
        _seacache[key] = (v, X, lods, norm, base, road, sheen)
    v, X, lods, norm, base, road, sheen = _seacache[key]
    sl = np.zeros_like(X)
    for (av, amp, dz, dx, _), lod, tex in zip(SEA_LAYERS, lods, _seacache["tex"]):
        mu = (X * (av * 0.30) + t * dx * speed) % 512.0; mv = (v * av + t * dz * speed) % 512.0
        sl += lod * cv2.remap(tex, mu.astype(np.float32), mv.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)
    sl /= norm
    body = np.tanh(sl * 0.8)
    spec = np.clip((sl - 0.75) / 1.3, 0, 1) ** 1.5
    img = base * (0.86 + 0.34 * body[..., None]) + (sheen * 0.10)[..., None] * (0.6 + 0.4 * body[..., None])
    img += (spec * (road * 1.5 * glitter + 0.045))[..., None] * np.array([0.84, 0.91, 0.95], np.float32)
    out = np.empty((h4, w4, 4), np.uint8); c8 = np.clip(img * 255, 0, 255).astype(np.uint8)
    out[..., 0] = c8[..., 2]; out[..., 1] = c8[..., 1]; out[..., 2] = c8[..., 0]; out[..., 3] = 255
    big = cv2.resize(out, (w4 * Q, h4 * Q), interpolation=cv2.INTER_CUBIC); big[..., 3] = 255
    big = np.ascontiguousarray(big); _seahold[0] = big
    return cairo.ImageSurface.create_for_data(memoryview(big.reshape(-1)), cairo.FORMAT_ARGB32, big.shape[1], big.shape[0], big.shape[1] * 4)

def draw_sea(ctx, surf, horizon):
    ctx.set_source_surface(surf, -240, horizon); ctx.paint()

RIM = (0.80, 0.89, 0.95)
def _canvas(ctx, x_lit, x_dark, rim=True):
    """Fill the current path as backlit canvas: a little light coming through on the moon's side, dark away from it."""
    g = cairo.LinearGradient(x_lit, 0, x_dark, 0)
    g.add_color_stop_rgb(0, 0.30, 0.38, 0.45); g.add_color_stop_rgb(0.35, 0.17, 0.23, 0.29); g.add_color_stop_rgb(1, 0.075, 0.105, 0.14)
    ctx.set_source(g); ctx.fill_preserve()
    if rim:
        lg = cairo.LinearGradient(x_lit, 0, x_dark, 0); lg.add_color_stop_rgba(0, *RIM, 0.95); lg.add_color_stop_rgba(0.45, *RIM, 0.35); lg.add_color_stop_rgba(1, *RIM, 0.06)
        ctx.set_source(lg); ctx.set_line_width(2.0); ctx.stroke()
    else: ctx.new_path()

def draw_ship(ctx, t, detail=1.0):
    """A brigantine in silhouette against the moon, bow to the right; origin at the waterline amidships, about 600 units
    long. As she was found: jib and fore-topmast staysail set, fore lower topsail set, foresail blown out, the rest
    furled, the mainsail down on its boom. The moon is astern and to the left, so light only catches left-hand edges."""
    DARK = (0.030, 0.042, 0.058); fm, mm = 132, -112; FT, MT = -600, -664
    def line(x0, y0, x1, y1, w=1.3, a=0.6, col=(0.36, 0.45, 0.52)):
        ctx.set_source_rgba(*col, a * (1.0 if detail >= 1 else 0.75)); ctx.set_line_width(w if detail >= 1 else max(w, 1.8)); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    # standing rigging
    for (x, top) in ((fm, FT), (mm, MT)):
        for dx in (-34, -22, -10):
            line(x + dx * 1.5 - 4, -56, x, top * 0.62, 1.5, 0.75); line(x - dx * 1.5 + 4, -56, x, top * 0.62, 1.2, 0.4)
        if detail >= 1:
            for k in range(1, 10):
                yy = -56 + (top * 0.62 + 56) * k / 10; wv = 50 * (1 - k / 10)
                line(x - wv - 6 * (1 - k / 10), yy, x - 3, yy, 0.9, 0.5)
        line(x - 20, top * 0.62, x, top + 30, 1.0, 0.5); line(x + 20, top * 0.62, x, top + 30, 0.9, 0.3)
    line(fm, FT + 30, 455, -120, 1.3, 0.6); line(fm, -470, 395, -106, 1.2, 0.6); line(fm, -360, 322, -84, 1.1, 0.5)
    line(mm, MT + 10, fm, -430, 1.1, 0.5); line(mm, -470, fm, -250, 1.0, 0.45); line(mm, MT + 10, -330, -64, 1.0, 0.45); line(fm, FT, mm + 40, -60, 0.9, 0.3)
    # headsails, set and drawing a little; their luffs lie along the stays
    j = 10 + 5 * math.sin(t * 1.3 + 1)
    for (hx, hy, tx, ty, cx, cy) in ((fm + 4, -566, 452, -122, fm + 96, -150), (fm + 4, -466, 392, -108, fm + 70, -128)):
        ctx.move_to(hx, hy); ctx.line_to(tx, ty)
        ctx.curve_to((tx * 2 + cx) / 3, ty + 14 + j * 0.4, (tx + cx * 2) / 3, cy + 16 + j * 0.4, cx, cy)
        ctx.curve_to(cx - 10 - j, cy - (cy - hy) * 0.35, hx - 6 - j * 0.6, hy + (cy - hy) * 0.35, hx, hy); ctx.close_path()
        _canvas(ctx, hx - 20, tx)
        line(cx, cy, fm + 30, -62, 0.9, 0.5)
    # masts and spars
    for x, top, w in ((fm, FT, 11), (mm, MT, 12)):
        ctx.set_source_rgb(*DARK); ctx.move_to(x - w / 2, -50); ctx.line_to(x - w * 0.22, top); ctx.line_to(x + w * 0.22, top); ctx.line_to(x + w / 2, -50); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*RIM, 0.75); ctx.set_line_width(1.6); ctx.move_to(x - w / 2, -50); ctx.line_to(x - w * 0.22, top); ctx.stroke()
        ctx.set_source_rgb(*DARK); ctx.rectangle(x - 22, top * 0.62 - 5, 44, 9); ctx.fill(); ctx.set_source_rgba(*RIM, 0.6); ctx.rectangle(x - 22, top * 0.62 - 5, 22, 1.8); ctx.fill()
    line(288, -76, 474, -122, 8, 1.0, DARK); line(288, -80, 474, -126, 1.6, 0.6, RIM); line(372, -98, 356, -52, 1.6, 0.7); line(356, -52, 300, -40, 1.0, 0.5); line(356, -52, 470, -120, 1.0, 0.5)
    yards = [(-222, 152), (-350, 124), (-448, 100), (-532, 74)]
    for i, (yy, hw) in enumerate(yards):
        ctx.save(); ctx.translate(fm, yy); ctx.rotate(-(3 + i) * 0.006)
        ctx.set_source_rgb(*DARK); ctx.rectangle(-hw, -4.5, hw * 2, 9); ctx.fill()
        lg = cairo.LinearGradient(-hw, 0, hw, 0); lg.add_color_stop_rgba(0, *RIM, 0.9); lg.add_color_stop_rgba(1, *RIM, 0.15); ctx.set_source(lg); ctx.rectangle(-hw, -4.5, hw * 2, 1.8); ctx.fill()
        if i in (2, 3):                                        # furled on the yard
            ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(0.10, 0.14, 0.18); ctx.set_line_width(11)
            ctx.move_to(-hw * 0.92, 9); ctx.curve_to(-hw * 0.4, 12, hw * 0.4, 12, hw * 0.92, 9); ctx.stroke()
            lg = cairo.LinearGradient(-hw, 0, hw, 0); lg.add_color_stop_rgba(0, 0.5, 0.6, 0.68, 0.9); lg.add_color_stop_rgba(1, 0.5, 0.6, 0.68, 0.1)
            ctx.set_source(lg); ctx.set_line_width(2.2); ctx.move_to(-hw * 0.9, 5); ctx.curve_to(-hw * 0.4, 8, hw * 0.4, 8, hw * 0.9, 5); ctx.stroke(); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        ctx.restore()
        line(fm - hw, yy, fm, yy - 74, 0.9, 0.45); line(fm + hw, yy, fm, yy - 74, 0.9, 0.3)
    # fore lower topsail, set
    b = 22 + 7 * math.sin(t * 1.1) + 3 * math.sin(t * 2.7); x0, x1, yt, yb = fm - 120, fm + 120, -344, -228
    ctx.move_to(x0, yt); ctx.line_to(x1, yt - 3)
    ctx.curve_to(x1 + 10 + b * 0.4, (yt + yb) / 2, x1 + 26 + b * 0.5, (yt + yb) / 2, x1 + 28, yb)
    ctx.curve_to(fm + 60, yb - b, fm - 60, yb - b, x0 - 28, yb + 3)
    ctx.curve_to(x0 - 24 + b * 0.5, (yt + yb) / 2, x0 - 8 + b * 0.4, (yt + yb) / 2, x0, yt); ctx.close_path(); _canvas(ctx, x0 - 30, x1 + 30)
    for k in (0.25, 0.5, 0.75):
        xa = x0 + (x1 - x0) * k; ctx.move_to(xa, yt); ctx.curve_to(xa + b * 0.3, (yt + yb) / 2, xa + b * 0.3, (yt + yb) / 2, xa + (k - 0.5) * 28, yb - b * 0.7)
        ctx.set_source_rgba(0.02, 0.03, 0.04, 0.35); ctx.set_line_width(1.0); ctx.stroke()
    # the foresail blew out: rags still on the yard
    for k, (rx, wd, ln) in enumerate(((fm - 146, 64, 138), (fm - 56, 40, 88), (fm + 16, 80, 160), (fm + 110, 34, 76))):
        f = math.sin(t * (2.6 + k * 0.7) + k * 1.3); f2 = math.sin(t * (4.1 + k) + k); y0 = -216
        ctx.move_to(rx, y0); ctx.line_to(rx + wd, y0 - 1)
        ctx.curve_to(rx + wd + 10 * f, y0 + ln * 0.35, rx + wd * 0.9 + 22 * f, y0 + ln * 0.6, rx + wd * 0.72 + 30 * f + 6 * f2, y0 + ln * 0.82)
        ctx.line_to(rx + wd * 0.60 + 30 * f, y0 + ln * 0.70); ctx.line_to(rx + wd * 0.46 + 34 * f + 8 * f2, y0 + ln)
        ctx.line_to(rx + wd * 0.34 + 26 * f, y0 + ln * 0.74); ctx.line_to(rx + wd * 0.2 + 22 * f, y0 + ln * 0.86)
        ctx.curve_to(rx + wd * 0.1 + 14 * f, y0 + ln * 0.6, rx + 6 * f, y0 + ln * 0.3, rx, y0); ctx.close_path(); _canvas(ctx, fm - 180, fm + 170, rim=(k == 0))
    # mainmast: the sail is down, furled on the boom with the gaff lying on it
    line(mm, -94, -348, -86, 8, 1.0, DARK)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(0.10, 0.14, 0.18); ctx.set_line_width(15); ctx.move_to(mm - 10, -106); ctx.line_to(-330, -99); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_BUTT); line(mm - 4, -118, -318, -110, 5, 1.0, DARK); line(mm - 4, -121, -318, -113, 1.6, 0.8, RIM)
    if detail >= 1:
        for k in range(1, 10):
            xx = mm - 10 - k * 21; line(xx, -114, xx - 0.6, -94, 1.3, 0.8, (0.02, 0.03, 0.04))
        for k in range(1, 9): line(mm - 8, -340 + k * 28, mm + 8, -340 + k * 28, 1.2, 0.35)
    line(-348, -86, mm, MT * 0.62, 0.9, 0.4); line(-348, -86, -302, -62, 0.9, 0.45)
    # hull, with a clipper stem
    def hull_path():
        ctx.move_to(-304, -64); ctx.curve_to(-180, -50, 60, -46, 180, -58); ctx.curve_to(240, -64, 286, -74, 312, -84)
        ctx.curve_to(322, -70, 300, -30, 266, 24); ctx.line_to(-262, 24); ctx.curve_to(-292, 10, -308, -24, -304, -64); ctx.close_path()
    hull_path(); g = cairo.LinearGradient(0, -84, 0, 24); g.add_color_stop_rgb(0, 0.05, 0.065, 0.085); g.add_color_stop_rgb(0.3, *DARK); g.add_color_stop_rgb(1, 0.012, 0.018, 0.026); ctx.set_source(g); ctx.fill()
    ctx.save(); hull_path(); ctx.clip()
    for k in range(1, 7):
        ctx.move_to(-310, -64 + k * 11); ctx.curve_to(-180, -50 + k * 11, 60, -46 + k * 11, 316, -84 + k * 13)
        ctx.set_source_rgba(0.5, 0.58, 0.64, 0.07); ctx.set_line_width(0.9); ctx.stroke()
    ctx.move_to(-310, -53); ctx.curve_to(-180, -39, 60, -35, 316, -70)
    lg = cairo.LinearGradient(-310, 0, 316, 0); lg.add_color_stop_rgba(0, 0.6, 0.66, 0.68, 0.5); lg.add_color_stop_rgba(1, 0.6, 0.66, 0.68, 0.12); ctx.set_source(lg); ctx.set_line_width(3.4); ctx.stroke()
    g = cairo.LinearGradient(-306, 0, -200, 0); g.add_color_stop_rgba(0, *RIM, 0.30); g.add_color_stop_rgba(1, *RIM, 0.0); ctx.set_source(g); ctx.paint()    # moon on the quarter
    ctx.restore()
    ctx.move_to(-304, -64); ctx.curve_to(-180, -50, 60, -46, 180, -58); ctx.curve_to(240, -64, 286, -74, 312, -84)
    lg = cairo.LinearGradient(-304, 0, 312, 0); lg.add_color_stop_rgba(0, *RIM, 0.95); lg.add_color_stop_rgba(0.6, *RIM, 0.45); lg.add_color_stop_rgba(1, *RIM, 0.2)
    ctx.set_source(lg); ctx.set_line_width(2.2); ctx.stroke()
    for (hx0, hx1, top) in ((-204, -126, -76), (48, 106, -68)):          # cabin, galley, wheel box, windlass
        ctx.set_source_rgb(*DARK); ctx.rectangle(hx0, top, hx1 - hx0, -50 - top); ctx.fill()
        ctx.set_source_rgba(*RIM, 0.7); ctx.rectangle(hx0, top, 2.2, -52 - top); ctx.fill(); ctx.set_source_rgba(*RIM, 0.45); ctx.rectangle(hx0, top - 2, hx1 - hx0, 2); ctx.fill()

# ---------------------------------------------------------------- scene 1 and 5: the ship on the sea
class ShipAtSea:
    def __init__(self, horizon, ship_xy, ship_scale, moon, zoom, focus, letter, seed=3, cloud_y=None, sea_rows=50):
        self.h = horizon; self.sxy = ship_xy; self.ss = ship_scale; self.moon = moon; self.zoom = zoom; self.focus = focus
        self.sky = make_sky(horizon + 40, seed, moon); self.c1 = make_clouds(seed + 11); self.c2 = make_clouds(seed + 23, (70, 96, 118), 0.75, 380)
        self.cy = cloud_y if cloud_y is not None else horizon - 1050; self.rows = sea_rows
        hz, c = new(W, 700)
        g = cairo.LinearGradient(0, 0, 0, 700); g.add_color_stop_rgba(0, 0.5, 0.63, 0.72, 0); g.add_color_stop_rgba(0.5, 0.56, 0.68, 0.76, 0.36); g.add_color_stop_rgba(1, 0.5, 0.63, 0.72, 0)
        c.set_source(g); c.paint(); self.haze = hz
        self.letter = letter; self.nk = len(_keep)
    def draw(self, ctx, t, u):
        z = self.zoom[0] + (self.zoom[1] - self.zoom[0]) * ease(u); fx, fy = self.focus
        ctx.save(); ctx.translate(fx, fy); ctx.scale(z, z); ctx.translate(-fx, -fy)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint()
        ctx.set_source_surface(self.c2, -900 + t * 9, self.cy - 260); ctx.paint_with_alpha(0.9)
        ctx.set_source_surface(self.c1, -300 - t * 16, self.cy); ctx.paint_with_alpha(0.85)
        sx, sy = self.sxy; s = self.ss
        bob = math.sin(t * 0.9) * 7 * s; roll = math.sin(t * 0.62 + 0.4) * 0.028 + math.sin(t * 1.3) * 0.008
        sea = sea_surface(t, H + 140 - self.h, self.moon[0])
        draw_sea(ctx, sea, self.h)
        ctx.set_source_surface(self.haze, 0, self.h - 350); ctx.paint()
        # reflection, broken by the swell
        ctx.save(); ctx.rectangle(-200, sy, W + 400, 700 * s); ctx.clip()
        for k in range(int(46)):
            y0 = sy + k * 13 * s; off = math.sin(t * 2.0 + k * 0.9) * (3 + k * 0.9) * s
            ctx.save(); ctx.rectangle(-200, y0, W + 400, 13 * s + 1); ctx.clip()
            ctx.translate(sx + off, sy + bob); ctx.scale(s, -s * 0.72); ctx.rotate(-roll)
            ctx.push_group(); draw_ship(ctx, t, 0.5); ctx.pop_group_to_source(); ctx.paint_with_alpha(max(0, 0.62 - k * 0.0135))
            ctx.restore()
        ctx.restore()
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 1); g.add_color_stop_rgba(0, 0, 0.005, 0.01, 0.75); g.add_color_stop_rgba(0.6, 0, 0.005, 0.01, 0.45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        ctx.save(); ctx.translate(sx + 20 * s, sy + 30 * s); ctx.scale(400 * s, 80 * s); ctx.set_source(g); ctx.arc(0, 0, 1, 0, TAU); ctx.fill(); ctx.restore()
        ctx.save(); ctx.translate(sx, sy + bob); ctx.rotate(roll); ctx.scale(s, s); draw_ship(ctx, t, 1.0 if s >= 1 else 0.5); ctx.restore()
        # the sea in front of the hull: she sits in the water, not on it
        ctx.save(); ctx.move_to(-240, H + 200)
        pts = [(x, sy + 9 * s + s * (5 * math.sin(x * 0.011 / s + t * 1.7) + 3 * math.sin(x * 0.027 / s - t * 2.3))) for x in range(-240, W + 281, 20)]
        for x, y in pts: ctx.line_to(x, y)
        ctx.line_to(W + 280, H + 200); ctx.close_path(); ctx.clip(); draw_sea(ctx, sea, self.h); ctx.restore()
        ctx.set_line_width(2.2 * s)
        lg = cairo.LinearGradient(sx - 330 * s, 0, sx + 330 * s, 0)
        for pp, aa in ((0, 0), (0.1, 0.30), (0.5, 0.10), (1, 0)): lg.add_color_stop_rgba(pp, 0.80, 0.88, 0.92, aa)
        ctx.set_source(lg); first = True
        for x, y in pts:
            if sx - 330 * s <= x <= sx + 330 * s:
                (ctx.move_to if first else ctx.line_to)(x, y); first = False
        ctx.stroke()
        ctx.set_source_surface(self.haze, 0, sy - 250 * s); ctx.paint_with_alpha(0.10)
        ctx.restore()
        self.letter.draw(ctx, t)


# ---------------------------------------------------------------- scene 2: the hold
class Hold:
    R = 232
    def __init__(self, letter):
        self.letter = letter; R = self.R; r = np.random.default_rng(5)
        self.wall, c = new(W + 800, 2700); self.oy = 1640
        c.set_source_rgb(0.012, 0.012, 0.016); c.paint()
        rows = 6
        for j in range(rows):
            y = 2700 - 120 - j * R * 1.745 - R; off = R if j % 2 else 0
            for i in range(-1, 8):
                self.barrel(c, i * R * 2.02 + off + 60 + r.uniform(-5, 5), y + r.uniform(-4, 4), R * r.uniform(0.955, 1.0), r)
        # deck beams above the cargo
        self.beams, c = new(W + 800, 1500)
        for k, (y, hgt) in enumerate(((1130, 150), (760, 110), (470, 84), (250, 62))):
            g = cairo.LinearGradient(0, y, 0, y + hgt); g.add_color_stop_rgb(0, 0.10, 0.075, 0.05); g.add_color_stop_rgb(0.15, 0.20, 0.145, 0.095); g.add_color_stop_rgb(1, 0.035, 0.028, 0.022)
            c.set_source(g); c.rectangle(0, y, W + 800, hgt); c.fill()
            for _ in range(60):
                x = r.uniform(0, W + 800); c.set_source_rgba(0, 0, 0, r.uniform(0.05, 0.22)); c.set_line_width(r.uniform(1, 3))
                c.move_to(x, y + r.uniform(6, hgt - 6)); c.rel_line_to(r.uniform(60, 420), r.uniform(-3, 3)); c.stroke()
        sh, c = new(W, H)
        g = cairo.LinearGradient(1800, 0, 1100, 3300); g.add_color_stop_rgba(0, 0.55, 0.68, 0.80, 0.20); g.add_color_stop_rgba(0.75, 0.55, 0.68, 0.8, 0.10); g.add_color_stop_rgba(1, 0.5, 0.66, 0.8, 0.0)
        c.move_to(1560, -300); c.line_to(2160, -300); c.line_to(1560, 3400); c.line_to(640, 3400); c.close_path(); c.set_source(g); c.fill()
        self.shaft = blurred(sh, 130)
        self.motes = [(r.uniform(0, W), r.uniform(600, 3400), r.uniform(1.5, 5), r.uniform(0, TAU), r.uniform(0.2, 1)) for _ in range(170)]
    def barrel(self, c, x, y, R, r):
        c.set_source_rgb(0.0, 0.0, 0.0); c.arc(x, y + 10, R * 1.0, 0, TAU); c.fill()
        base = np.array([0.42, 0.285, 0.165]) * r.uniform(0.82, 1.12)
        g = cairo.RadialGradient(x - R * 0.2, y - R * 0.25, R * 0.1, x, y, R)
        g.add_color_stop_rgb(0, *(base * 1.18)); g.add_color_stop_rgb(0.8, *(base * 0.86)); g.add_color_stop_rgb(1, *(base * 0.42))
        c.set_source(g); c.arc(x, y, R * 0.97, 0, TAU); c.fill()
        # stave ends round the chime
        c.save(); c.arc(x, y, R * 0.97, 0, TAU); c.arc_negative(x, y, R * 0.84, TAU, 0); c.clip()
        c.set_source_rgba(*(base * 0.55), 1); c.paint()
        a0 = r.uniform(0, 1)
        for k in range(26):
            a = a0 + k * TAU / 26; c.move_to(x + math.cos(a) * R * 0.83, y + math.sin(a) * R * 0.83); c.line_to(x + math.cos(a) * R, y + math.sin(a) * R)
            c.set_source_rgba(0.03, 0.02, 0.01, 0.8); c.set_line_width(2.6); c.stroke()
        c.restore()
        # head boards and grain
        c.save(); c.arc(x, y, R * 0.84, 0, TAU); c.clip(); c.translate(x, y); c.rotate(r.uniform(-0.5, 0.5))
        for k in range(-3, 4):
            xx = k * R * 0.27 + r.uniform(-8, 8)
            c.set_source_rgba(0.04, 0.025, 0.012, 0.85); c.set_line_width(3.2); c.move_to(xx, -R); c.line_to(xx + r.uniform(-4, 4), R); c.stroke()
            c.set_source_rgba(1, 0.86, 0.62, 0.10); c.set_line_width(1.5); c.move_to(xx + 4, -R); c.line_to(xx + 4, R); c.stroke()
        for _ in range(90):
            xx = r.uniform(-R, R); yy = r.uniform(-R, R); ln = r.uniform(30, 170)
            c.set_source_rgba(0.05, 0.03, 0.015, r.uniform(0.08, 0.3)); c.set_line_width(r.uniform(0.8, 2.2))
            c.move_to(xx, yy); c.curve_to(xx + r.uniform(-3, 3), yy + ln * 0.3, xx + r.uniform(-4, 4), yy + ln * 0.7, xx + r.uniform(-3, 3), yy + ln); c.stroke()
        if r.uniform() < 0.5:
            bx, by = r.uniform(-0.3, 0.3) * R, r.uniform(0.2, 0.5) * R
            c.set_source_rgb(0.02, 0.015, 0.01); c.arc(bx, by, R * 0.06, 0, TAU); c.fill(); c.set_source_rgba(1, 0.85, 0.6, 0.25); c.arc(bx, by + 2, R * 0.06, 0.2, 2.6); c.set_line_width(2); c.stroke()
        c.restore()
        # iron hoop with a worn edge
        c.set_source_rgb(0.085, 0.09, 0.10); c.set_line_width(R * 0.045); c.arc(x, y, R * 0.975, 0, TAU); c.stroke()
        c.set_source_rgba(0.75, 0.8, 0.86, 0.38); c.set_line_width(2.4); c.arc(x, y, R * 0.995, math.pi * 1.08, math.pi * 1.86); c.stroke()
        c.set_source_rgba(0, 0, 0, 0.5); c.set_line_width(5); c.arc(x, y, R * 0.83, 0, TAU); c.stroke()
    def draw(self, ctx, t, u):
        z = 1.0 + 0.07 * ease(u); ctx.save(); ctx.translate(W / 2, 2500); ctx.scale(z, z); ctx.translate(-W / 2, -2500)
        ctx.set_source_rgb(0.012, 0.012, 0.016); ctx.paint()
        dx = -260 - 110 * u
        ctx.set_source_surface(self.wall, dx, self.oy); ctx.paint()
        # moonlight down the open hatch; as she rolls, the pool of light slides over the casks
        sw = math.sin(t * 0.85 + 0.3) * 150 + math.sin(t * 2.0) * 30; lx, ly = 1180 + sw, 2500
        ctx.set_operator(cairo.OPERATOR_MULTIPLY)
        g = cairo.RadialGradient(lx, ly, 120, lx - 80, ly + 150, 2000)
        g.add_color_stop_rgb(0, 1.0, 0.98, 0.93); g.add_color_stop_rgb(0.25, 0.80, 0.76, 0.70); g.add_color_stop_rgb(0.55, 0.30, 0.30, 0.33); g.add_color_stop_rgb(1, 0.07, 0.09, 0.13)
        ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_ADD)
        ctx.set_source_surface(self.shaft, sw * 0.6, 0); ctx.paint_with_alpha(0.85)
        for (mx, my, mr, ph, sp) in self.motes:
            x = (mx + 30 * math.sin(t * 0.5 * sp + ph) + t * 14 * sp) % W; y = (my - t * 22 * sp + 20 * math.sin(t * 0.7 + ph)) % 2900 + 600
            inshaft = clamp(1 - abs(x - (1820 + sw * 0.6 - y * 0.20)) / 380)
            a = (0.03 + 0.5 * inshaft) * (0.6 + 0.4 * math.sin(t * 2 * sp + ph))
            ctx.set_source_rgba(0.85, 0.9, 1.0, a); ctx.arc(x, y, mr, 0, TAU); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER); ctx.restore()
        self.letter.draw(ctx, t)


# ---------------------------------------------------------------- scene 3: the log
class Log:
    def __init__(self, letter):
        self.letter = letter; r = np.random.default_rng(9)
        self.s, c = new(W + 600, 3300)
        g = cairo.LinearGradient(0, 0, W + 600, 3300); g.add_color_stop_rgb(0, 0.20, 0.125, 0.07); g.add_color_stop_rgb(1, 0.11, 0.07, 0.04)
        c.set_source(g); c.paint()
        for k in range(8):
            y = k * 430 + 40; c.set_source_rgba(0, 0, 0, 0.55); c.set_line_width(5); c.move_to(0, y); c.line_to(W + 600, y + 30); c.stroke()
        for _ in range(900):
            x, y = r.uniform(0, W + 600), r.uniform(0, 3300); ln = r.uniform(80, 700)
            c.set_source_rgba(*((0.03, 0.015, 0.0) if r.uniform() < 0.7 else (0.5, 0.33, 0.18)), r.uniform(0.05, 0.22)); c.set_line_width(r.uniform(0.8, 3))
            c.move_to(x, y); c.curve_to(x + ln * 0.3, y + r.uniform(-6, 6) + ln * 0.01, x + ln * 0.7, y + r.uniform(-6, 6) + ln * 0.02, x + ln, y + ln * 0.03); c.stroke()
        # the open book
        c.save(); c.translate(1340, 1830); c.rotate(-0.085)
        PW, PH = 800, 1180
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(-PW - 40, -PH / 2 + 46, PW * 2 + 110, PH + 30); c.fill()
        c.set_source_rgb(0.16, 0.085, 0.05); c.rectangle(-PW - 34, -PH / 2 - 26, PW * 2 + 68, PH + 52); c.fill()
        for k in range(7):                                      # page edges
            c.set_source_rgb(*(np.array([0.80, 0.74, 0.60]) * (0.8 + 0.03 * k))); c.rectangle(-PW - 22 + k * 3, -PH / 2 - 12 + k * 1.5, PW * 2 + 44 - k * 6, PH + 24 - k * 3); c.fill()
        for side in (-1, 1):
            g = cairo.LinearGradient(0, 0, side * PW, 0)
            g.add_color_stop_rgb(0, 0.50, 0.44, 0.33); g.add_color_stop_rgb(0.07, 0.80, 0.74, 0.59); g.add_color_stop_rgb(0.5, 0.90, 0.85, 0.71); g.add_color_stop_rgb(1, 0.82, 0.76, 0.61)
            c.set_source(g); c.rectangle(0 if side > 0 else -PW, -PH / 2, PW, PH); c.fill()
        for _ in range(26):                                     # foxing
            x, y, rr = r.uniform(-PW, PW), r.uniform(-PH / 2, PH / 2), r.uniform(8, 44)
            c.set_source_rgba(0.55, 0.38, 0.2, r.uniform(0.03, 0.10)); c.arc(x, y, rr, 0, TAU); c.fill()
        ink = (0.11, 0.09, 0.12)
        def script(x0, y, x1, alpha=0.8):
            """One line of slanted cursive: words of joined letters with loops, ascenders and tails; it is not meant to be read."""
            x = x0
            while x < x1 - 50:
                n = int(r.integers(2, 9)); c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0, -0.42, 1, 0, 0)); c.move_to(0, 0); xx = 0.0
                for _ in range(n):
                    kind = r.choice(5, p=[0.42, 0.18, 0.14, 0.14, 0.12]); wl = r.uniform(11, 17)
                    if kind == 0: c.curve_to(xx + wl * 0.2, -15, xx + wl * 0.7, -15, xx + wl * 0.75, -2); c.curve_to(xx + wl * 0.8, 2, xx + wl * 0.95, 1, xx + wl, 0)      # n, m, u
                    elif kind == 1: c.curve_to(xx + wl * 0.6, -14, xx + wl * 0.5, -40, xx + wl * 0.25, -40); c.curve_to(xx, -38, xx + wl * 0.2, -6, xx + wl, 0)             # l, h, b
                    elif kind == 2: c.curve_to(xx + wl * 0.2, -14, xx + wl * 0.8, -14, xx + wl * 0.7, 2); c.curve_to(xx + wl * 0.6, 22, xx + wl * 0.1, 24, xx + wl * 0.2, 10); c.curve_to(xx + wl * 0.4, 2, xx + wl * 0.8, 0, xx + wl, 0)  # g, y
                    elif kind == 3: c.curve_to(xx - 2, -16, xx + wl * 0.9, -18, xx + wl * 0.8, -6); c.curve_to(xx + wl * 0.7, 3, xx + wl * 0.2, 3, xx + wl * 0.3, -8); c.curve_to(xx + wl * 0.5, -10, xx + wl * 0.8, -2, xx + wl, 0)  # o, a, e
                    else: c.curve_to(xx + wl * 0.3, -4, xx + wl * 0.4, -14, xx + wl * 0.45, -16); c.line_to(xx + wl * 0.55, -1); c.curve_to(xx + wl * 0.7, 1, xx + wl * 0.9, 0, xx + wl, 0)   # i, r, t
                    xx += wl
                c.restore()
                if x + xx * 1.0 > x1: c.new_path(); break
                c.set_source_rgba(*ink, alpha * r.uniform(0.7, 1)); c.set_line_width(r.uniform(1.7, 2.5)); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
                x += xx + r.uniform(16, 30)
        for side in (-1, 1):
            xa, xb = (-PW + 80, -70) if side < 0 else (70, PW - 80)
            c.set_source_rgba(0.45, 0.2, 0.15, 0.35); c.set_line_width(1.6); c.move_to(xa + 110, -PH / 2 + 30); c.line_to(xa + 110, PH / 2 - 30); c.stroke()
            for k in range(17):
                y = -PH / 2 + 110 + k * 60
                c.set_source_rgba(0.3, 0.4, 0.5, 0.16); c.set_line_width(1.2); c.move_to(xa, y + 10); c.line_to(xb, y + 10); c.stroke()
                if side < 0 or k < 8:
                    script(xa, y, xa + 92, 0.8); script(xa + 130, y, xb - (r.uniform(0, 260) if r.uniform() < 0.4 else 0))
            if side > 0: self.last = (xa + 130, -PH / 2 + 110 + 7 * 60 + 22, xb - 40)
        for side in (-1, 1):                                    # the pages rise from the gutter and fall away to the edge
            g = cairo.LinearGradient(0, 0, side * PW, 0)
            for pp, (cc, aa) in ((0, ((0.08, 0.05, 0.02), 0.72)), (0.05, ((0.08, 0.05, 0.02), 0.38)), (0.16, ((0, 0, 0), 0.0)), (0.34, ((1, 1, 0.92), 0.14)), (0.6, ((0, 0, 0), 0.0)), (1, ((0.1, 0.07, 0.03), 0.26))):
                g.add_color_stop_rgba(pp, *cc, aa)
            c.set_source(g); c.rectangle(0 if side > 0 else -PW, -PH / 2, PW, PH); c.fill()
        c.set_source_rgba(0.05, 0.03, 0.01, 0.9); c.set_line_width(3); c.move_to(0, -PH / 2); c.line_to(0, PH / 2); c.stroke()
        c.restore()
        self.tf = (1340, 1830, -0.085)
        # a steel pen, laid down beside the book
        c.save(); c.translate(1960, 2330); c.rotate(-0.92)
        c.set_source_rgba(0, 0, 0, 0.45); c.move_to(-430, 16); c.line_to(430, 30); c.line_to(430, 52); c.line_to(-430, 40); c.close_path(); c.fill()
        g = cairo.LinearGradient(0, -16, 0, 16); g.add_color_stop_rgb(0, 0.34, 0.20, 0.11); g.add_color_stop_rgb(0.45, 0.20, 0.11, 0.06); g.add_color_stop_rgb(1, 0.07, 0.04, 0.02)
        c.set_source(g); c.move_to(-440, -5); c.curve_to(-200, -17, 150, -17, 300, -11); c.line_to(300, 11); c.curve_to(150, 17, -200, 17, -440, 5); c.close_path(); c.fill()
        c.set_source_rgba(1, 0.86, 0.66, 0.30); c.set_line_width(2.4); c.move_to(-420, -6); c.curve_to(-200, -14, 150, -14, 296, -9); c.stroke()
        g = cairo.LinearGradient(0, -12, 0, 12); g.add_color_stop_rgb(0, 0.78, 0.80, 0.82); g.add_color_stop_rgb(0.5, 0.42, 0.44, 0.47); g.add_color_stop_rgb(1, 0.16, 0.17, 0.19)
        c.set_source(g); c.rectangle(296, -12, 46, 24); c.fill()
        c.move_to(342, -10); c.curve_to(400, -12, 440, -5, 474, 0); c.curve_to(440, 5, 400, 12, 342, 10); c.close_path(); c.fill()
        c.set_source_rgba(0.05, 0.05, 0.07, 0.9); c.set_line_width(1.6); c.move_to(392, 0); c.line_to(474, 0); c.stroke(); c.arc(390, 0, 3, 0, TAU); c.fill()
        c.restore()
    def draw(self, ctx, t, u):
        z = 1.0 + 0.09 * ease(u); ctx.save(); ctx.translate(1100, 2340); ctx.rotate(0.012 * u); ctx.scale(z, z); ctx.translate(-1100, -2340)
        ox, oy = -300 + 40 * u, 600
        ctx.set_source_surface(self.s, ox, oy); ctx.paint()
        # the last entry is marked as the words land
        k = ease((t - 1.25) / 0.7)
        if k > 0:
            bx, by, rot = self.tf; x0, y0, x1 = self.last
            ctx.save(); ctx.translate(ox + bx, oy + by); ctx.rotate(rot)
            ctx.set_source_rgba(*rgb(ACC, 0.9)); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x0, y0); ctx.line_to(x0 + (x1 - x0) * k, y0 + 3); ctx.stroke(); ctx.restore()
        fl = 0.95 + 0.04 * math.sin(t * 8.3) + 0.03 * math.sin(t * 13.1 + 1)
        ctx.set_operator(cairo.OPERATOR_MULTIPLY)
        g = cairo.RadialGradient(1500, 2290, 80, 1380, 2340, 2100)
        g.add_color_stop_rgb(0, 1.0 * fl, 0.93 * fl, 0.76 * fl); g.add_color_stop_rgb(0.38, 0.74 * fl, 0.60 * fl, 0.42 * fl); g.add_color_stop_rgb(0.72, 0.22, 0.17, 0.14); g.add_color_stop_rgb(1, 0.035, 0.035, 0.05)
        ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER); ctx.restore()
        self.letter.draw(ctx, t)


# ---------------------------------------------------------------- scene 4: the deck, the wheel
class Deck:
    def __init__(self, letter):
        self.letter = letter; self.h = 2260; self.sky = make_sky(self.h + 40, 21, (1700, 1960, 74)); self.c1 = make_clouds(41, amount=0.5)
        r = np.random.default_rng(13)
        # deck planks, running away from us
        self.deck, c = new(W + 600, 1500); vx = (W + 600) / 2
        g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, 0.060, 0.070, 0.082); g.add_color_stop_rgb(1, 0.15, 0.135, 0.115); c.set_source(g); c.paint()
        for k in range(-16, 17):
            c.set_source_rgba(0.0, 0.0, 0.0, 0.75); c.set_line_width(5); c.move_to(vx + k * 44, -40); c.line_to(vx + k * 190, 1500); c.stroke()
            c.set_source_rgba(0.6, 0.68, 0.74, 0.10); c.set_line_width(2); c.move_to(vx + k * 44 + 5, -40); c.line_to(vx + k * 190 + 12, 1500); c.stroke()
        for _ in range(240):
            k = r.uniform(-16, 16); y = r.uniform(0, 1500); ln = r.uniform(40, 240); x = vx + k * (44 + (190 - 44) * y / 1500)
            c.set_source_rgba(0, 0, 0, r.uniform(0.05, 0.2)); c.set_line_width(r.uniform(1, 3)); c.move_to(x, y); c.line_to(x + (k * 146 / 1500) * ln, y + ln); c.stroke()
        self.nk = None
    def wheel(self, ctx, ang):
        R = 470; WOOD = (0.16, 0.115, 0.085); LIT = (0.70, 0.80, 0.88)
        ctx.save(); ctx.rotate(ang)
        for k in range(8):
            ctx.save(); ctx.rotate(k * TAU / 8)
            g = cairo.LinearGradient(-16, 0, 16, 0); g.add_color_stop_rgb(0, 0.06, 0.05, 0.045); g.add_color_stop_rgb(0.6, *WOOD); g.add_color_stop_rgb(1, 0.24, 0.20, 0.17); ctx.set_source(g)
            ctx.move_to(-13, -70); ctx.line_to(-11, -R + 20); ctx.line_to(11, -R + 20); ctx.line_to(13, -70); ctx.close_path(); ctx.fill()
            # the turned handle beyond the rim
            ctx.move_to(-12, -R - 36); ctx.curve_to(-24, -R - 70, -22, -R - 120, -15, -R - 150); ctx.curve_to(-12, -R - 176, 12, -R - 176, 15, -R - 150)
            ctx.curve_to(22, -R - 120, 24, -R - 70, 12, -R - 36); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*LIT, 0.35); ctx.set_line_width(3); ctx.move_to(9, -R - 44); ctx.curve_to(18, -R - 80, 17, -R - 120, 11, -R - 150); ctx.stroke()
            ctx.arc(0, -R * 0.55, 15, 0, TAU); ctx.set_source_rgb(0.09, 0.07, 0.055); ctx.fill()
            ctx.restore()
        for (rr, wd, col) in ((R - 4, 78, (0.085, 0.065, 0.05)), (R - 4, 52, WOOD), (R * 0.30, 30, (0.11, 0.08, 0.06))):
            ctx.set_source_rgb(*col); ctx.set_line_width(wd); ctx.arc(0, 0, rr, 0, TAU); ctx.stroke()
        ctx.set_source_rgba(0.02, 0.01, 0.0, 0.8); ctx.set_line_width(3)
        for k in range(8):
            a = (k + 0.5) * TAU / 8; ctx.move_to(math.cos(a) * (R - 43), math.sin(a) * (R - 43)); ctx.line_to(math.cos(a) * (R + 35), math.sin(a) * (R + 35)); ctx.stroke()
        ctx.restore()
        # moonlight from the right, and it does not turn with the wheel
        ctx.set_source_rgba(*LIT, 0.75); ctx.set_line_width(6); ctx.arc(0, 0, R + 32, -math.pi * 0.36, math.pi * 0.06); ctx.stroke()
        ctx.set_source_rgba(*LIT, 0.30); ctx.set_line_width(4); ctx.arc(0, 0, R - 29, math.pi * 0.70, math.pi * 1.05); ctx.stroke()
        g = cairo.RadialGradient(30, -30, 6, 0, 0, 84); g.add_color_stop_rgb(0, 0.62, 0.60, 0.50); g.add_color_stop_rgb(0.45, 0.26, 0.22, 0.15); g.add_color_stop_rgb(1, 0.08, 0.07, 0.05)
        ctx.set_source(g); ctx.arc(0, 0, 84, 0, TAU); ctx.fill()
        ctx.set_source_rgba(0.03, 0.025, 0.02, 0.9); ctx.set_line_width(4); ctx.arc(0, 0, 84, 0, TAU); ctx.stroke(); ctx.arc(0, 0, 40, 0, TAU); ctx.stroke()
    def draw(self, ctx, t, u):
        roll = 0.030 * math.sin(t * 0.75 + 0.6) + 0.008 * math.sin(t * 1.9)
        z = 1.06 - 0.05 * ease(u)
        ctx.save(); ctx.translate(W / 2, 2500); ctx.scale(z, z); ctx.translate(-W / 2, -2500)
        # the world beyond the rail tilts as she rolls
        ctx.save(); ctx.translate(W / 2, self.h); ctx.rotate(-roll); ctx.scale(1.12, 1.12); ctx.translate(-W / 2, -self.h)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.c1, -500 - t * 14, self.h - 1150); ctx.paint_with_alpha(0.8)
        draw_sea(ctx, sea_surface(t, 900, 1700, 1.0), self.h)
        ctx.restore()
        # bulwark and rail
        ry = 2620
        g = cairo.LinearGradient(0, ry, 0, ry + 330); g.add_color_stop_rgb(0, 0.085, 0.095, 0.11); g.add_color_stop_rgb(1, 0.025, 0.03, 0.036)
        ctx.set_source(g); ctx.rectangle(-100, ry, W + 200, 340); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.6); ctx.set_line_width(4)
        for k in range(15): ctx.move_to(-60 + k * 165, ry + 30); ctx.line_to(-60 + k * 165, ry + 330); ctx.stroke()
        ctx.set_source_rgb(0.15, 0.115, 0.08); ctx.rectangle(-100, ry - 34, W + 200, 46); ctx.fill()
        ctx.set_source_rgba(0.76, 0.85, 0.92, 0.75); ctx.rectangle(-100, ry - 36, W + 200, 5); ctx.fill()
        ctx.set_source_surface(self.deck, -300, ry + 320); ctx.paint()
        g = cairo.LinearGradient(0, ry + 320, 0, ry + 520); g.add_color_stop_rgba(0, 0, 0, 0, 0.75); g.add_color_stop_rgba(1, 0, 0, 0, 0); ctx.set_source(g); ctx.rectangle(-100, ry + 320, W + 200, 200); ctx.fill()
        # the wheel, turning with no hand on it
        wx, wy = 1080, 2790
        ctx.set_source_rgba(0, 0, 0, 0.55); ctx.move_to(wx - 420, H + 60); ctx.line_to(wx - 150, wy + 380); ctx.line_to(wx + 150, wy + 380); ctx.line_to(wx + 420, H + 60); ctx.close_path(); ctx.fill()
        g = cairo.LinearGradient(wx - 150, 0, wx + 150, 0); g.add_color_stop_rgb(0, 0.03, 0.03, 0.03); g.add_color_stop_rgb(0.9, 0.06, 0.055, 0.05); g.add_color_stop_rgb(1, 0.16, 0.19, 0.22)
        ctx.set_source(g); ctx.move_to(wx - 110, wy); ctx.line_to(wx - 170, H + 80); ctx.line_to(wx + 170, H + 80); ctx.line_to(wx + 110, wy); ctx.close_path(); ctx.fill()
        ang = 0.42 * math.sin(t * 0.85) + 0.16 * math.sin(t * 2.1 + 1) - roll * 3
        ctx.save(); ctx.translate(wx, wy); self.wheel(ctx, ang); ctx.restore()
        ctx.restore()
        self.letter.draw(ctx, t)


# ---------------------------------------------------------------- the follow prompt (drawn at 4K, same wording as the engine's)
class Follow:
    def __init__(self, y):
        self.y = y; self.line = text_surface("A new mystery every weekday", "it", 74, (214, 206, 188)); self.btn = text_surface("FOLLOW", "monob", 50, (16, 20, 26), track=15)
    def draw(self, ctx, t):
        k = eout(t / 0.5)
        if k <= 0: return
        g = cairo.LinearGradient(0, self.y - 120, 0, self.y + 420)
        x = (W - self.line["w"]) / 2; yy = self.y - self.line["pad"] + 20
        ctx.set_source_surface(self.line["sh"], x, yy + 6); ctx.paint_with_alpha(k); ctx.set_source_surface(self.line["s"], x, yy); ctx.paint_with_alpha(k)
        kb = clamp((t - 0.35) / 0.4)
        if kb <= 0: return
        sc = 1 + 0.18 * math.sin(kb * math.pi) * (1 - kb) + (0 if kb < 1 else 0)
        sc = (0.6 + 0.4 * eout(kb)) * (1 + 0.10 * math.sin(kb * math.pi))
        press = clamp((t - 1.7) / 0.14) - clamp((t - 1.9) / 0.2); sc *= 1 - 0.07 * press
        bw, bh = 500, 132; cx, cy = W / 2, self.y + 250
        ctx.save(); ctx.translate(cx, cy); ctx.scale(sc, sc)
        ctx.set_source_rgba(0, 0, 0, 0.45 * kb); self._pill(ctx, bw, bh, 10); ctx.fill()
        ctx.set_source_rgba(*rgb((236, 178, 72) if press < 0.5 else (255, 208, 110), kb)); self._pill(ctx, bw, bh, 0); ctx.fill()
        ctx.set_source_surface(self.btn["s"], -self.btn["w"] / 2 + 4, -self.btn["h"] / 2 + 4); ctx.paint_with_alpha(kb); ctx.restore()
    def _pill(self, ctx, w, h, dy):
        r = h / 2; ctx.new_path(); ctx.arc(-w / 2 + r, dy, r, math.pi / 2, math.pi * 1.5); ctx.arc(w / 2 - r, dy, r, -math.pi / 2, math.pi / 2); ctx.close_path()


# ---------------------------------------------------------------- the film
def build():
    T = 760
    L1 = Lettering(T, [("label", "DECEMBER 1872", 52, DIM, -1), ("big", "MARY CELESTE", 210, INK, -1), ("it", "Found adrift. No one aboard.", 104, INK, 3.2)])
    L2 = Lettering(T, [("label", "IN THE HOLD", 52, DIM, 0.0), ("big", "CARGO", 196, INK, 0.25), ("big", "UNTOUCHED", 196, INK, 0.45), ("it", "Six months of food and water", 100, INK, 2.45)])
    L3 = Lettering(T, [("label", "THE LAST LOG ENTRY", 52, DIM, 0.0), ("big", "9 DAYS OLD", 290, ACC, 1.25)])
    L4 = Lettering(T, [("label", "ON DECK", 52, DIM, 0.0), ("big", "LIFEBOAT GONE", 196, INK, 0.5), ("gap", 60), ("big", "10 PEOPLE", 280, ACC, 2.5),
                       ("it", "left a sound ship in mid-ocean", 96, INK, 3.5)])
    L5 = Lettering(T + 120, [("big", "NEVER SEEN AGAIN", 166, INK, 0.4), ("gap", 70), ("it", "What do you think happened?", 132, INK, 2.1)])
    scenes = [
        ShipAtSea(2500, (1030, 2760), 2.1, (300, 2050, 92), (1.0, 1.075), (1080, 2600), L1),
        Hold(L2), Log(L3), Deck(L4),
        ShipAtSea(2260, (800, 2300), 0.42, (660, 2060, 60), (1.22, 1.0), (800, 2300), L5, seed=31, cloud_y=1080, sea_rows=60),
    ]
    return scenes, Follow(L5.bottom + 90)

_grain = None
def finish(buf, i):
    """Film grain and a vignette, so flat fills do not look like flat fills."""
    global _grain
    if _grain is None:
        r = np.random.default_rng(3); _grain = []
        yy, xx = np.mgrid[0:H // 8, 0:W // 8].astype(np.float32)
        v = np.clip(((xx - W / 16) / (W / 16)) ** 2 * 0.5 + ((yy - H / 16) / (H / 16)) ** 2 * 0.55 - 0.32, 0, 1) * 70
        vig = cv2.resize(v, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.uint8)
        for _ in range(4):
            n = r.normal(0, 5.0, (H, W)).astype(np.float32)
            pos = np.clip(n, 0, 255).astype(np.uint8); neg = (np.clip(-n, 0, 255) + vig).astype(np.uint8)
            _grain.append((cv2.merge([pos, pos, pos, np.zeros_like(pos)]), cv2.merge([neg, neg, neg, np.zeros_like(neg)])))
    pos, neg = _grain[i % 4]
    cv2.add(buf, pos, dst=buf); cv2.subtract(buf, neg, dst=buf)

XF = 0.2
class Film:
    def __init__(self):
        self.scenes, self.follow = build(); self.surf, self.ctx = new(W, H); self.buf = as_array(self.surf); self.b, self.bc = new(W, H)
    def scene(self, ctx, k, t):
        a = CUTS[k]; b = CUTS[k + 1] if k + 1 < len(CUTS) else DUR
        ctx.save(); ctx.set_operator(cairo.OPERATOR_OVER); self.scenes[k].draw(ctx, t - a, (t - a + XF) / (b - a + 2 * XF))
        if k == 4: self.follow.draw(ctx, t - (TIMES[-1][1] + 3.8))
        ctx.restore()
    def frame(self, i):
        t = i / FPS; k = max(j for j, c in enumerate(CUTS) if t >= c - 1e-6); ctx = self.ctx
        nxt = CUTS[k + 1] if k + 1 < len(CUTS) else None
        if nxt is not None and nxt - t < XF: self._mix(k, k + 1, t, 0.5 - (nxt - t) / (2 * XF))
        elif k > 0 and t - CUTS[k] < XF: self._mix(k - 1, k, t, 0.5 + (t - CUTS[k]) / (2 * XF))
        else: self.scene(ctx, k, t)
        header(ctx)
        if DUR - t < 0.5: ctx.set_source_rgba(0, 0, 0, 1 - (DUR - t) / 0.5); ctx.paint()
        self.surf.flush(); finish(self.buf, i)
        return self.buf
    def _mix(self, k0, k1, t, w):
        self.scene(self.ctx, k0, t); self.scene(self.bc, k1, t); self.b.flush()
        self.ctx.set_source_surface(self.b, 0, 0); self.ctx.paint_with_alpha(ease(w))


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        out = sys.argv[2]; os.makedirs(out, exist_ok=True); F = Film()
        ts = [float(x) for x in sys.argv[3:]] or [0.1, 4.5, 7.0, 9.8, 12.6, 14.6, 18.2, 20.5, 27.0]
        for t in ts:
            b = F.frame(int(t * FPS)); cv2.imwrite(os.path.join(out, f"t{t:05.2f}.jpg"), b[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
        sys.exit(0)
    out = sys.argv[1]; F = Film(); n = int(DUR * FPS); part = out.replace(".mp4", ".video.part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", part], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(F.frame(i).tobytes())
        if i % 60 == 0: print("frame", i, "/", n, flush=True)
    p.stdin.close()
    if p.wait() != 0: sys.exit("video encode failed")
    fc = (f"[1:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo,apad[v];[2:a]volume=0.14[m0];"
          f"[m0]aresample=44100,afade=t=in:st=0:d=0.5,afade=t=out:st={DUR - 2.4}:d=2.4[m];"
          f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]")
    tmp = out.replace(".mp4", ".part.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", part, "-i", VOICE, "-i", MUSIC, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-t", str(DUR), tmp])
    if r.returncode != 0: sys.exit("mux failed")
    os.replace(tmp, out); os.remove(part); print("done", out, DUR)
