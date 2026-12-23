#!/usr/bin/env python3
"""UNSOLVED episode engine. An episode is data (theme + scenes); this file turns it into a timed 1080x1920 video.

  engine.py stills  EPISODE.py OUTDIR            contact sheets using estimated timings (no audio needed)
  engine.py render  EPISODE.py VOICE MUSIC OUT   align sentences to the voice track, render, mix, write OUT.mp4

Episode file defines EP = dict(number=2, theme="timber", title="...", scenes=[ dict(say=[...], els=[...]), ... ])
Each element: dict(k=kind, s=sentence index in the scene, at=0..1 position inside that sentence, ...).
Kinds: label, big, italic, rule, gap, item, count, dots, motif.
"""
import sys, os, json, math, subprocess, importlib.util
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
CX = W // 2
FS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts") + os.sep
FONTS = {
    "playfair": FS + "playfair-display-latin-700-normal.woff",
    "playfair_i": FS + "playfair-display-latin-400-italic.woff",
    "dmserif": FS + "dm-serif-display-latin-400-normal.woff",
    "cormorant_i": FS + "cormorant-garamond-latin-500-italic.woff",
    "abril": FS + "abril-fatface-latin-400-normal.woff",
    "bebas": FS + "bebas-neue-latin-400-normal.woff",
    "plex": FS + "ibm-plex-mono-latin-400-normal.woff",
    "plex_b": FS + "ibm-plex-mono-latin-600-normal.woff",
    "dejavu": FS + "DejaVuSansMono.ttf",
    "dejavu_b": FS + "DejaVuSansMono-Bold.ttf",
}
# Rotating looks: palette, typefaces and alignment all change, so consecutive episodes do not look alike.
THEMES = {
    "atlantic": dict(top=(17, 28, 40), bot=(6, 10, 15), ink=(233, 221, 196), dim=(150, 150, 140), accent=(196, 58, 46), line=(90, 110, 128),
                     display="playfair", italic="playfair_i", mono="dejavu", mono_b="dejavu_b", align="center", dscale=1.0),
    "timber": dict(top=(22, 36, 27), bot=(7, 12, 9), ink=(238, 230, 208), dim=(150, 160, 140), accent=(226, 162, 50), line=(84, 112, 92),
                   display="dmserif", italic="cormorant_i", mono="plex", mono_b="plex_b", align="left", dscale=1.04, iscale=1.18),
    "ember": dict(top=(44, 18, 18), bot=(14, 6, 7), ink=(240, 226, 204), dim=(170, 140, 130), accent=(240, 190, 80), line=(130, 80, 74),
                  display="abril", italic="playfair_i", mono="plex", mono_b="plex_b", align="center", dscale=0.96),
    "frost": dict(top=(30, 36, 44), bot=(10, 12, 16), ink=(226, 234, 240), dim=(140, 152, 164), accent=(110, 200, 230), line=(90, 104, 120),
                  display="bebas", italic="cormorant_i", mono="plex", mono_b="plex_b", align="left", dscale=1.25, iscale=1.18, track=4),
    "sepia": dict(top=(46, 36, 24), bot=(16, 12, 8), ink=(240, 224, 190), dim=(170, 150, 120), accent=(200, 80, 50), line=(120, 100, 76),
                  display="playfair", italic="cormorant_i", mono="dejavu", mono_b="dejavu_b", align="left", dscale=1.0, iscale=1.18),
}

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return 1 - (1 - x) ** 3
def mix(c0, c1, k): return tuple(int(a + (b - a) * k) for a, b in zip(c0, c1))

_fonts, _text = {}, {}
def font(name, size):
    k = (name, size)
    if k not in _fonts: _fonts[k] = ImageFont.truetype(FONTS[name], size)
    return _fonts[k]

def T(s, size, color, fname, track=0, maxw=900):
    k = (s, size, color, fname, track, maxw)
    if k in _text: return _text[k]
    f = font(fname, size); asc, desc = f.getmetrics()
    widths = [f.getlength(c) for c in s]
    w = int(sum(widths) + track * max(0, len(s) - 1)) + 8 if track else int(f.getlength(s)) + 8
    im = Image.new("RGBA", (max(w, 4), asc + desc + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if track:
        x = 4
        for c, cw in zip(s, widths):
            d.text((x, 4), c, font=f, fill=color + (255,)); x += cw + track
    else:
        d.text((4, 4), s, font=f, fill=color + (255,))
    a = np.array(im)
    if a.shape[1] > maxw:
        sc = maxw / a.shape[1]; a = cv2.resize(a, (maxw, max(1, int(a.shape[0] * sc))), interpolation=cv2.INTER_AREA)
    _text[k] = a
    return a

def blit(fr, img, x, y, op=1.0):
    if op <= 0.003: return
    h, w = img.shape[:2]; x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    src = img[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (src[:, :, 3:4].astype(np.uint16) * int(clamp(op) * 256)) >> 8
    roi = fr[y0:y1, x0:x1].astype(np.uint16)
    fr[y0:y1, x0:x1] = ((roi * (255 - a) + src[:, :, :3].astype(np.uint16) * a) // 255).astype(np.uint8)

def line(fr, p0, p1, color, th=2, op=1.0):
    if op <= 0.003: return
    p0 = (int(p0[0]), int(p0[1])); p1 = (int(p1[0]), int(p1[1]))
    if op >= 0.995: cv2.line(fr, p0, p1, color, th, cv2.LINE_AA); return
    x0, y0 = max(min(p0[0], p1[0]) - th - 2, 0), max(min(p0[1], p1[1]) - th - 2, 0)
    x1, y1 = min(max(p0[0], p1[0]) + th + 2, W), min(max(p0[1], p1[1]) + th + 2, H)
    if x1 <= x0 or y1 <= y0: return
    roi = fr[y0:y1, x0:x1]; tmp = roi.copy()
    cv2.line(tmp, (p0[0] - x0, p0[1] - y0), (p1[0] - x0, p1[1] - y0), color, th, cv2.LINE_AA)
    cv2.addWeighted(tmp, op, roi, 1 - op, 0, roi)

def dashed(fr, p0, p1, color, th=3, op=1.0, dash=22, k=1.0):
    p0 = np.array(p0, float); p1 = np.array(p1, float); L = np.linalg.norm(p1 - p0)
    n = max(1, int(L / dash))
    for j in range(int(n * clamp(k))):
        line(fr, p0 + (p1 - p0) * (j / n), p0 + (p1 - p0) * ((j + 0.55) / n), color, th, op)

def poly(fr, pts, color, op=1.0):
    if op <= 0.003: return
    pts = np.array(pts, np.int32)
    if op >= 0.995: cv2.fillPoly(fr, [pts], color, cv2.LINE_AA); return
    ov = fr.copy(); cv2.fillPoly(ov, [pts], color, cv2.LINE_AA); cv2.addWeighted(ov, op, fr, 1 - op, 0, fr)

def make_bg(th):
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]; xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
    top, bot = np.array(th["top"], np.float32), np.array(th["bot"], np.float32)
    g = np.repeat(top[None, None, :] * (1 - yy[..., None]) + bot[None, None, :] * yy[..., None], W, axis=1)
    g = g * (1 - 0.42 * (xx ** 2 * 0.9 + (yy * 2 - 1) ** 2 * 0.55))[..., None]
    grain = cv2.GaussianBlur(np.random.default_rng(7).normal(0, 5.0, (H, W)).astype(np.float32), (0, 0), 0.8)
    return np.clip(g + grain[..., None], 0, 255).astype(np.uint8)

def make_ship(scale, color):
    S = 3; w, h = 760, 720
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = color + (255,); dimc = tuple(int(v * 0.62) for v in color) + (255,)
    P = lambda pts: [(x * S, y * S) for x, y in pts]
    d.polygon(P([(110, 560), (640, 548), (668, 520), (700, 516), (660, 600), (628, 628), (170, 632), (128, 604)]), fill=c)
    d.line(P([(660, 524), (752, 470)]), fill=c, width=5 * S); d.line(P([(110, 560), (86, 536)]), fill=c, width=4 * S)
    d.line(P([(470, 556), (470, 96)]), fill=c, width=7 * S); d.line(P([(270, 558), (270, 130)]), fill=c, width=7 * S)
    d.polygon(P([(392, 150), (548, 150), (560, 250), (380, 250)]), fill=c)
    d.polygon(P([(372, 268), (568, 268), (584, 392), (356, 392)]), fill=c)
    d.polygon(P([(356, 410), (584, 410), (596, 540), (344, 540)]), fill=dimc)
    d.line(P([(270, 250), (120, 196)]), fill=c, width=5 * S); d.line(P([(270, 520), (96, 512)]), fill=c, width=5 * S)
    d.polygon(P([(262, 262), (128, 212), (104, 500), (262, 508)]), fill=dimc)
    d.polygon(P([(486, 250), (640, 484), (486, 500)]), fill=dimc)
    for a, b in [((470, 96), (752, 470)), ((270, 130), (470, 96)), ((270, 130), (86, 536)), ((470, 96), (640, 548))]:
        d.line(P([a, b]), fill=c, width=2 * S)
    return np.array(im.resize((int(w * scale), int(h * scale)), Image.LANCZOS))

# ------------------------------------------------------------------ motifs
# each motif: fn(fr, t, y, h, env) ; env has th (theme), on (appear time), ev (list of event times), opts
def waves(fr, t, y0, rows, gap, amp, color):
    xs = np.arange(-20, W + 40, 20)
    for i in range(rows):
        ph = t * (0.9 + 0.13 * i) + i * 1.7
        ys = y0 + i * gap + amp * np.sin(xs / (95.0 + 9 * i) + ph) + 3 * np.sin(xs / 31.0 - ph * 1.3)
        cv2.polylines(fr, [np.stack([xs, ys], 1).astype(np.int32).reshape(-1, 1, 2)], False, tuple(int(v * (1 - 0.09 * i)) for v in color), 2, cv2.LINE_AA)

_ships = {}
def m_ship(fr, t, y, h, env):
    th = env["th"]; k = ease((t - env["on"]) / 0.9); o = env["opts"]
    storm = o.get("storm", False)
    wc = mix(th["bot"], th["line"], 0.75)
    base = y + h - 150
    waves(fr, t * (1.8 if storm else 1), base - 20, 6, 40, 22 if storm else 9, wc)
    key = (o.get("scale", 0.62), th["ink"])
    if key not in _ships: _ships[key] = make_ship(*key)
    img = _ships[key]; ih, iw = img.shape[:2]
    amp = 7.0 if storm else 2.2
    ang = amp * math.sin(t * (1.9 if storm else 1.15)) + 0.8 * math.sin(t * 0.47 + 1)
    M = cv2.getRotationMatrix2D((iw / 2, ih * 0.85), ang, 1.0)
    rot = cv2.warpAffine(img, M, (iw, ih), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    drift = o.get("drift", 12) * (t - env["on"])
    if o.get("flip"): rot = np.ascontiguousarray(rot[:, ::-1]); drift = -drift
    blit(fr, rot, CX - iw / 2 + o.get("x", 0) + drift, base - ih * 0.86 + (16 if storm else 7) * math.sin(t * 1.15 + 0.9), k * o.get("op", 0.9))
    if storm:
        rng = np.random.default_rng(int(t * 30))
        for _ in range(70):
            x = rng.integers(-100, W + 100); yy = rng.integers(y, y + h)
            line(fr, (x, yy), (x - 26, yy + 60), mix(th["bot"], th["ink"], 0.35), 2, 0.7 * k)

def pines(fr, y_base, th, k=1.0, seed=3, n=9, hmin=180, hmax=360):
    rng = np.random.default_rng(seed); col = mix(th["bot"], th["line"], 0.55)
    xs = np.linspace(-40, W + 40, n) + rng.uniform(-40, 40, n)
    for x in xs:
        hh = rng.uniform(hmin, hmax); ww = hh * 0.36
        for j in range(3):
            yb = y_base - hh * (0.12 + 0.27 * j); yt = y_base - hh * (0.52 + 0.24 * j); wj = ww * (1 - 0.22 * j)
            poly(fr, [(x - wj, yb), (x + wj, yb), (x, yt)], col, k)
        poly(fr, [(x - 9, y_base), (x + 9, y_base), (x + 9, y_base - hh * 0.14), (x - 9, y_base - hh * 0.14)], col, k)

def m_pines(fr, t, y, h, env):
    pines(fr, y + h, env["th"], ease((t - env["on"]) / 0.8), env["opts"].get("seed", 3))

def m_palisade(fr, t, y, h, env):
    """Log fence; letters are carved one per post starting at ev[0]."""
    th = env["th"]; k = ease((t - env["on"]) / 0.8); letters = env["opts"].get("letters", ""); ev = env["ev"][0] if env["ev"] else 1e9
    n = max(10, len(letters) + 2); pw = (W - 120) / n; wood = mix(th["bot"], th["ink"], 0.24); edge = mix(th["bot"], th["ink"], 0.42)
    rng = np.random.default_rng(11)
    pines(fr, y + h - 40, th, k * 0.8, seed=5, n=7, hmin=h * 0.7, hmax=h * 0.95)
    for i in range(n):
        x0 = 60 + i * pw; top = y + 40 + rng.uniform(0, 36); rise = clamp((t - env["on"] - i * 0.04) / 0.5)
        yb = y + h; yt = yb - (yb - top) * ease(rise)
        poly(fr, [(x0 + 4, yb), (x0 + pw - 4, yb), (x0 + pw - 4, yt + 40), (x0 + pw / 2, yt), (x0 + 4, yt + 40)], wood, k)
        line(fr, (x0 + 4, yb), (x0 + 4, yt + 40), edge, 2, k); line(fr, (x0 + pw * 0.62, yb), (x0 + pw * 0.62, yt + 70), mix(th["bot"], th["ink"], 0.16), 2, k)
    first = (n - len(letters)) // 2
    for j, ch in enumerate(letters):
        kk = ease((t - ev - j * 0.07) / 0.3)
        if kk <= 0: continue
        g = T(ch, int(pw * 0.86), th["accent"], th["display"])
        blit(fr, g, 60 + (first + j) * pw + pw / 2 - g.shape[1] / 2, y + h * 0.46 - g.shape[0] / 2, kk)

def m_tree(fr, t, y, h, env):
    """A trunk with letters cut into it at ev[0]."""
    th = env["th"]; k = ease((t - env["on"]) / 0.8); letters = env["opts"].get("letters", "CRO"); ev = env["ev"][0] if env["ev"] else 1e9
    pines(fr, y + h, th, k * 0.8, seed=8, n=8, hmin=h * 0.55, hmax=h * 0.9)
    x0, x1 = CX - 150, CX + 150; wood = mix(th["bot"], th["ink"], 0.24)
    poly(fr, [(x0 - 30, y + h), (x1 + 30, y + h), (x1, y + h * 0.55), (x1 - 10, y), (x0 + 10, y), (x0, y + h * 0.55)], wood, k)
    rng = np.random.default_rng(4)
    for _ in range(14):
        xx = rng.uniform(x0 + 20, x1 - 20); ya = rng.uniform(y, y + h * 0.8)
        line(fr, (xx, ya), (xx + rng.uniform(-8, 8), ya + rng.uniform(40, 120)), mix(th["bot"], th["ink"], 0.14), 2, k)
    for j, ch in enumerate(letters):
        kk = ease((t - ev - j * 0.28) / 0.3)
        if kk <= 0: continue
        g = T(ch, 150, th["accent"], th["display"])
        blit(fr, g, CX - g.shape[1] / 2, y + 40 + j * (h - 80) / len(letters), kk)

def m_houses(fr, t, y, h, env):
    """Dashed outlines of houses that fade when 'taken down' at ev[0]."""
    th = env["th"]; k = clamp((t - env["on"]) / 0.9); ev = env["ev"][0] if env["ev"] else 1e9
    gone = clamp((t - ev) / 0.8); op = 1 - 0.75 * gone
    pines(fr, y + h, th, ease(k) * 0.7, seed=6, n=8, hmin=h * 0.5, hmax=h * 0.9)
    for i, (cx, w, hh) in enumerate([(250, 230, 220), (540, 280, 270), (830, 220, 200)]):
        yb = y + h - 6 + gone * 10; pts = [(cx - w / 2, yb), (cx - w / 2, yb - hh * 0.6), (cx, yb - hh), (cx + w / 2, yb - hh * 0.6), (cx + w / 2, yb)]
        for a, b in zip(pts, pts[1:]): dashed(fr, a, b, th["ink"], 4, op, 24, k)

def m_cross(fr, t, y, h, env):
    """The distress mark: drawn at on, struck out at ev[0]."""
    th = env["th"]; k = ease((t - env["on"]) / 0.5); ev = env["ev"][0] if env["ev"] else 1e9
    gone = clamp((t - ev) / 0.5); cy = y + h / 2; r = h * 0.42; cx = env["opts"].get("cx", CX)
    col = mix(th["accent"], mix(th["bot"], th["ink"], 0.3), gone)
    for a in range(4):
        ca, sa = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
        tip = (cx + ca * r * 0.12, cy + sa * r * 0.12); b1 = (cx + ca * r - sa * r * 0.42, cy + sa * r + ca * r * 0.42); b2 = (cx + ca * r + sa * r * 0.42, cy + sa * r - ca * r * 0.42)
        if gone < 0.5: poly(fr, [tip, b1, b2], col, k * (1 - gone))
        for p, q in [(tip, b1), (b1, b2), (b2, tip)]: dashed(fr, p, q, col, 4, k, 18)
    if gone > 0:
        g = ease(gone); line(fr, (cx - r * 1.1, cy + r * 1.1), (cx - r * 1.1 + 2.2 * r * g, cy + r * 1.1 - 2.2 * r * g), th["ink"], 9)

def m_paths(fr, t, y, h, env):
    """Origin dot with labelled arrows that grow at their event times: opts routes=[(label, angle_deg), ...]."""
    th = env["th"]; k = ease((t - env["on"]) / 0.6); cy = y + h / 2; cx = CX
    routes = env["opts"].get("routes", []); L = h * 0.44
    for (label, ang), ev in zip(routes, env["ev"]):
        g = ease((t - ev) / 0.8)
        if g <= 0: continue
        a = math.radians(ang); ex, ey = cx + math.cos(a) * L * g, cy - math.sin(a) * L * g
        dashed(fr, (cx, cy), (ex, ey), th["accent"], 5, 1.0, 26)
        for da in (2.6, -2.6): line(fr, (ex, ey), (ex + math.cos(a + da) * 30, ey - math.sin(a + da) * 30), th["accent"], 5)
        lab = T(label, 34, th["ink"], th["mono_b"], 4)
        lx = cx + math.cos(a) * (L + 30) - lab.shape[1] / 2; ly = cy - math.sin(a) * (L + 46) - lab.shape[0] / 2
        blit(fr, lab, clamp(lx, 40, W - 40 - lab.shape[1]), ly, g)
    cv2.circle(fr, (int(cx), int(cy)), int(18 * k), th["ink"], -1, cv2.LINE_AA)
    lab = T(env["opts"].get("origin", ""), 30, th["dim"], th["mono_b"], 4)
    blit(fr, lab, cx + 34, cy - lab.shape[0] / 2, k)

MOTIFS = dict(ship=m_ship, pines=m_pines, palisade=m_palisade, tree=m_tree, houses=m_houses, cross=m_cross, paths=m_paths)

# ------------------------------------------------------------------ layout + drawing
X0 = 116  # left margin for left-aligned themes
def el_height(e, th):
    k = e["k"]; ds = th.get("dscale", 1.0)
    if k == "label": return 66
    if k == "big": return int(e.get("size", 120) * ds * 1.16) * len(e["t"].split("\n")) + 10
    if k == "italic": return int(e.get("size", 58) * th.get("iscale", 1.0) * 1.32) * len(e["t"].split("\n")) + 6
    if k == "rule": return 56
    if k == "gap": return e.get("h", 40)
    if k == "item": return 236
    if k == "count": return int(e.get("size", 300) * ds * 1.12)
    if k == "dots": return (math.ceil(e["n"] / e.get("cols", 23))) * e.get("pitch", 38) + 30
    if k == "motif": return e["h"]
    raise ValueError(k)

# ------------------------------------------------------------------ image scenes
IMG_OVER = 1.2  # images are prepared 20% larger than the frame so they can drift and zoom

def prep_image(path):
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    if im is None: raise FileNotFoundError(path)
    im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB); h, w = im.shape[:2]
    bw, bh = int(W * IMG_OVER), int(H * IMG_OVER); k = max(bw / w, bh / h)
    im = cv2.resize(im, (int(w * k + 0.5), int(h * k + 0.5)), interpolation=cv2.INTER_LANCZOS4 if k > 1 else cv2.INTER_AREA)
    y0, x0 = (im.shape[0] - bh) // 2, (im.shape[1] - bw) // 2
    im = im[y0:y0 + bh, x0:x0 + bw]
    if k > 1.05: im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 1.6), -0.35, 0)  # recover edge after upscaling
    return np.ascontiguousarray(im)

def make_scrim(bottom, dim, bright=0.96):
    """Brightness map: `dim` behind the header and the text stack, easing up to `bright` below it, with a soft vignette."""
    yy = np.arange(H, dtype=np.float32)[:, None]; xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
    k = np.clip((yy - bottom) / 340.0, 0, 1); k = k * k * (3 - 2 * k)
    b = dim + (bright - dim) * k
    b = np.minimum(b, 0.42 + 0.58 * np.clip((yy - 250) / 170.0, 0, 1))  # keep the header readable
    b = b * (1 - 0.20 * xx ** 2) * (1 - 0.30 * np.clip((yy - (H - 420)) / 420.0, 0, 1) ** 2)
    m = np.clip(b * 255, 0, 255).astype(np.uint8)
    return cv2.merge([m, m, m])

# ------------------------------------------------------------------ photo scenes at full size (2160x3840)
OW, OH = 2 * W, 2 * H
_G = {}; _PHOTOS = {}

def _grids(ow, oh):
    """Pixel grids for one output size and an eighth-size grid for the water ripple, built once per size."""
    if (ow, oh) not in _G:
        g = {}
        g["xn"] = np.tile((np.arange(ow, dtype=np.float32) + 0.5 - ow / 2)[None, :], (oh, 1))
        g["yn"] = np.tile((np.arange(oh, dtype=np.float32) + 0.5 - oh / 2)[:, None], (1, ow))
        sw, sh = ow // 8, oh // 8
        g["xs"] = np.tile(((np.arange(sw, dtype=np.float32) + 0.5) * 8 - ow / 2)[None, :], (sh, 1))
        g["ys"] = np.tile(((np.arange(sh, dtype=np.float32) + 0.5) * 8 - oh / 2)[:, None], (1, sw))
        r = np.random.default_rng(11); f = ow / OW
        g["n1"] = cv2.GaussianBlur(r.normal(0, 1, (sh, sw)).astype(np.float32), (0, 0), 9 * f) * 9
        g["n2"] = cv2.GaussianBlur(r.normal(0, 1, (sh, sw)).astype(np.float32), (0, 0), 5 * f) * 6
        g["mx"] = np.empty((oh, ow), np.float32); g["my"] = np.empty((oh, ow), np.float32)
        _G[(ow, oh)] = g
    return _G[(ow, oh)]

def _sstep(x, a, b):
    k = np.clip((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k)

def load_photo(path, sat=1.0, gain=None, cold=False):
    """The image at its own size, graded once: `sat` 0..1 pulls it toward black and white, `gain` darkens, `cold` adds a blue cast."""
    key = (path, sat, gain, cold)
    if key not in _PHOTOS:
        im = cv2.imread(path, cv2.IMREAD_COLOR)
        if im is None: raise FileNotFoundError(path)
        im = cv2.cvtColor(im, cv2.COLOR_BGR2RGB)
        if sat < 1.0:
            g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY); im = cv2.addWeighted(im, sat, cv2.merge([g, g, g]), 1 - sat, 0)
        if cold: im = cv2.transform(im, np.float32([[0.95, 0, 0], [0, 0.99, 0], [0, 0, 1.05]]))
        if gain: im = cv2.convertScaleAbs(im, alpha=gain)
        _PHOTOS[key] = np.ascontiguousarray(im)
    return _PHOTOS[key]

FOLLOW_AT = 3.8     # the prompt appears this long after the last word, once the closing question has had the screen to itself
FOLLOW_TAIL = FOLLOW_AT + 3.5   # seconds the closing scene stays after the last word when the follow prompt is on (2.4 without it)
FOLLOW_LINE = "A new mystery every weekday"

def pill(w, h, fill, edge, label, lab_color, fname, check=False):
    """Rounded button sprite (RGBA), drawn at 3x and reduced."""
    S = 3; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((3 * S, 3 * S, w * S - 3 * S, h * S - 3 * S), radius=h * S // 2, fill=fill, outline=edge + (255,), width=3 * S)
    f = font(fname, 40 * S); tw = f.getlength(label) + 7 * S * (len(label) - 1); cw = 58 * S if check else 0
    x = (w * S - tw - cw) / 2; y = h * S / 2
    if check:
        d.line([(x, y + 2 * S), (x + 13 * S, y + 15 * S), (x + 38 * S, y - 15 * S)], fill=lab_color + (255,), width=6 * S, joint="curve"); x += cw
    for c in label:
        d.text((x, y), c, font=f, fill=lab_color + (255,), anchor="lm"); x += f.getlength(c) + 7 * S
    return np.array(im.resize((w, h), Image.LANCZOS))

class Episode:
    def __init__(self, ep, times, dur):
        self.ep = ep; self.th = dict(THEMES[ep["theme"]]); self.dur = dur
        self.bg = make_bg(self.th); self.root = os.path.dirname(os.path.abspath(__file__))
        self.th["carve"] = (52, 36, 24)
        self.follow = ep.get("follow", True); self.card_t = times[-1][1] + FOLLOW_AT
        if self.follow:
            th = self.th
            self.pill_a = pill(380, 104, th["accent"] + (255,), th["accent"], "FOLLOW", th["bot"], th["mono_b"])
            self.pill_b = pill(380, 104, th["bot"] + (255,), th["accent"], "FOLLOWING", th["accent"], th["mono_b"], check=True)
        self.scenes = []; i = 0
        for sc in ep["scenes"]:
            n = len(sc["say"]); tt = times[i:i + n]; i += n
            self.scenes.append(dict(spec=sc, times=tt))
        for j, s in enumerate(self.scenes):
            s["a"] = 0.0 if j == 0 else (self.scenes[j - 1]["times"][-1][1] + s["times"][0][0]) / 2
            s["b"] = dur if j == len(self.scenes) - 1 else (s["times"][-1][1] + self.scenes[j + 1]["times"][0][0]) / 2
            y = s["spec"].get("top", 380)
            for e in s["spec"]["els"]:
                e["_y"] = y; y += el_height(e, self.th)
                e["_t"] = self.when(s, e.get("s", 0), e.get("at", 0.0))
                if "strike" in e: e["_strike"] = self.when(s, *e["strike"])
                if "out" in e: e["_out"] = self.when(s, *e["out"])
                if "ev" in e: e["_ev"] = [self.when(s, *x) for x in e["ev"]]
            s["bottom"] = y
            sp = s["spec"]
            if sp.get("img"):
                path = sp["img"] if os.path.isabs(sp["img"]) else os.path.join(self.root, sp["img"])
                s["img"] = path
                s["scrim"] = make_scrim(sp.get("img_bottom", y), sp.get("img_dim", 0.40))
                s["scrim4"] = cv2.resize(s["scrim"], (OW, OH), interpolation=cv2.INTER_LINEAR)

    @staticmethod
    def when(s, si, at):
        rs, re = s["times"][min(si, len(s["times"]) - 1)]
        return rs + at * (re - rs)

    def chrome(self, fr, t):
        th = self.th; k = ease((t - 0.15) / 0.8)
        lab = T(f"{self.ep.get('header', 'UNSOLVED')}  ·  CASE FILE No. {self.ep['number']:02d}", 26, th["dim"], th["mono"], 5)
        if th["align"] == "left":
            blit(fr, lab, X0, 196, 0.9 * k); line(fr, (X0, 252), (X0 + 520 * k, 252), mix(th["bot"], th["line"], 0.8), 1)
        else:
            blit(fr, lab, CX - lab.shape[1] / 2, 196, 0.9 * k); line(fr, (CX - 260 * k, 250), (CX + 260 * k, 250), mix(th["bot"], th["line"], 0.8), 1)

    def place(self, fr, img, y, op, rise, indent=0):
        x = X0 + indent if self.th["align"] == "left" else CX - img.shape[1] / 2
        blit(fr, img, x, y + rise, op)

    def draw(self, fr, s, t):
        th = self.th; left = th["align"] == "left"; ds = th.get("dscale", 1.0)
        col = lambda e, d="ink": th[e.get("c", d)]
        shown_bottom = None
        for e in s["spec"]["els"]:
            k = ease((t - e["_t"]) / e.get("fade", 0.45)); rise = (1 - k) * 30; y = e["_y"]; kind = e["k"]
            if s is self.scenes[0] and e["_t"] < 0.35 and kind != "motif": k, rise = 1.0, 0   # the opening text is on the very first frame
            if kind == "motif":
                if t >= e["_t"] - 0.01:
                    MOTIFS[e["name"]](fr, t, y, e["h"], dict(th=th, on=e["_t"], ev=e.get("_ev", []), opts=e))
                continue
            if k <= 0: continue
            shown_bottom = y + el_height(e, th)
            if kind == "label":
                self.place(fr, T(e["t"], 34, col(e, "dim"), th["mono"], 8), y, k, rise)
            elif kind == "big":
                size = int(e.get("size", 120) * ds); lh = int(size * 1.16)
                for i, ln in enumerate(e["t"].split("\n")):
                    img = T(ln, size, col(e), th["display"], th.get("track", 0) + e.get("track", 3))
                    if "cx" in e: blit(fr, img, e["cx"] - img.shape[1] / 2, y + i * lh + rise, k * e.get("op", 1.0))
                    else: self.place(fr, img, y + i * lh, k, rise)
                    if "_strike" in e:
                        ks = ease((t - e["_strike"]) / 0.4)
                        if ks > 0:
                            x = X0 - 14 if left else CX - img.shape[1] / 2 - 20; w = img.shape[1] + 34
                            yy = y + i * lh + img.shape[0] * 0.56
                            line(fr, (x, yy), (x + w * ks, yy), th["accent"], 8)
            elif kind == "italic":
                size = int(e.get("size", 58) * th.get("iscale", 1.0)); lh = int(size * 1.32)
                for i, ln in enumerate(e["t"].split("\n")):
                    self.place(fr, T(ln, size, col(e), th["italic"]), y + i * lh, k, rise)
            elif kind == "rule":
                c = mix(th["bot"], th["line"], 0.95)
                if left: line(fr, (X0, y + 26), (X0 + 760 * k, y + 26), c, 2)
                else: line(fr, (CX - 380 * k, y + 26), (CX + 380 * k, y + 26), c, 2)
            elif kind == "item":
                bx = X0 + 110 if left else 250; mx = X0 if left else 120
                blit(fr, T(e["t"], int(e.get("size", 104) * ds), col(e), th["display"], 3, 760), bx, y + rise, k)
                blit(fr, T(e.get("sub", ""), 33, th["dim"], th["mono"], 3, 780), bx + 4, y + int(e.get("size", 104) * ds * 1.16) + 12 + rise, k)
                km = clamp((t - e["_t"] - 0.4) / 0.4); m = e.get("mark", "check"); my = y + 44
                if m == "check" and km > 0:
                    a, b = clamp(km * 2), clamp(km * 2 - 1)
                    line(fr, (mx, my + 26), (mx + 22 * a, my + 26 + 24 * a), th["ink"], 7)
                    if b > 0: line(fr, (mx + 22, my + 50), (mx + 22 + 42 * b, my + 50 - 50 * b), th["ink"], 7)
                elif m == "cross" and km > 0:
                    a, b = clamp(km * 2), clamp(km * 2 - 1)
                    line(fr, (mx, my), (mx + 54 * a, my + 54 * a), th["accent"], 7)
                    if b > 0: line(fr, (mx + 54, my), (mx + 54 - 54 * b, my + 54 * b), th["accent"], 7)
            elif kind == "count":
                p = ease((t - e["_t"]) / e.get("dur", 1.2)); v = int(round(e["a"] + (e["b"] - e["a"]) * p))
                self.place(fr, T(str(v), int(e.get("size", 300) * ds), col(e), th["display"], 4), y, k, rise)
            elif kind == "dots":
                cols = e.get("cols", 23); pitch = e.get("pitch", 38); r = e.get("r", 11); n = e["n"]
                x0 = X0 + r if left else CX - (cols - 1) * pitch / 2
                for i in range(n):
                    kd = clamp((t - e["_t"] - i * 0.008) / 0.25)
                    if kd <= 0: continue
                    out = clamp((t - e.get("_out", 1e9) - i * e.get("out_step", 0.018)) / 0.3)
                    c = mix(th["ink"], mix(th["bot"], th["ink"], 0.14), out)
                    cv2.circle(fr, (int(x0 + (i % cols) * pitch), int(y + 20 + (i // cols) * pitch)), max(1, int(r * kd)), c, -1, cv2.LINE_AA)
        if left and shown_bottom:
            top = s["spec"].get("top", 380); line(fr, (X0 - 46, top + 8), (X0 - 46, shown_bottom - 14), th["accent"], 6)

    def base(self, s, t):
        if "img" not in s: return self.bg.copy()
        return self.back(s, t, W, H)

    def back(self, s, t, ow, oh):
        """An image scene's picture at ow x oh for time t: the camera window moves across the full-size file, the sea
        ripples where the scene has `sea`, and the scrim dims it behind the text."""
        sp = s["spec"]; g = _grids(ow, oh); im = load_photo(s["img"], sp.get("sat", 1.0), sp.get("gain"), sp.get("cold", False))
        ih, iw = im.shape[:2]; u = clamp((t - s["a"]) / (s["b"] - s["a"]))
        if "win" in sp:
            (x0, y0, w0), (x1, y1, w1) = sp["win"]; cx = x0 + (x1 - x0) * u; cy = y0 + (y1 - y0) * u; w = w0 + (w1 - w0) * u
        else:
            z0, z1, dx, dy = sp.get("img_move", (1.00, 1.10, 0.0, -0.3)); wmax = min(iw, ih * W / H) * 0.985
            w = wmax / max(1.0, z0 + (z1 - z0) * u); fx, fy = iw - w, ih - w * H / W
            cx = iw / 2 + dx * (u - 0.5) * fx; cy = ih / 2 + dy * (u - 0.5) * fy
        k = w / ow; mx, my = g["mx"], g["my"]
        np.multiply(g["xn"], k, out=mx); mx += cx; np.multiply(g["yn"], k, out=my); my += cy
        sea = sp.get("sea")
        if sea:
            sx = g["xs"] * k + cx; sy = g["ys"] * k + cy; tt = t - s["a"]; hz = sea["horizon"]
            near = np.clip((sy - hz) / sea.get("depth", 1500.0), 0, 1); m = _sstep(sy, hz + 4, hz + 70) * (0.30 + 0.70 * near) * sea.get("amp", 3.4)
            if "hull" in sea:   # (left, right, bottom) of a boat sitting on the water: leave it still
                hx0, hx1, hy = sea["hull"]; m = m * (1 - _sstep(sx, hx0 - 50, hx0) * (1 - _sstep(sx, hx1, hx1 + 50)) * (1 - _sstep(sy, hy - 30, hy + 30)))
            p1 = 6.2832 * (sy / 74.0 - 0.34 * tt) + g["n1"]; p2 = 6.2832 * (sy / 43.0 + sx / 270.0 + 0.47 * tt) + g["n2"]
            dy_ = m * (np.sin(p1) + 0.6 * np.sin(p2)); dx_ = 0.6 * m * (np.cos(p1 * 0.8 + 1.0) + 0.5 * np.cos(p2)) + sea.get("par", 44) * (u - 0.5) * near
            mx += cv2.resize(dx_.astype(np.float32), (ow, oh), interpolation=cv2.INTER_LINEAR)
            my += cv2.resize(dy_.astype(np.float32), (ow, oh), interpolation=cv2.INTER_LINEAR)
        fr = cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        return cv2.multiply(fr, s["scrim4"] if ow == OW else s["scrim"], scale=1 / 255.0)

    def frame4(self, t):
        """The frame at 2160x3840. Pictures are drawn at full size; the lettering is the 1080 layer enlarged and laid over them."""
        t = min(t, self.dur - 1e-3); s = next((x for x in self.scenes if x["a"] <= t < x["b"]), None)
        if s is None or "img" not in s: return cv2.resize(self.frame(t), (OW, OH), interpolation=cv2.INTER_CUBIC)
        if not hasattr(self, "bg4"): self.bg4 = cv2.resize(self.bg, (OW, OH), interpolation=cv2.INTER_CUBIC)
        b4 = self.back(s, t, OW, OH); ref = cv2.resize(b4, (W, H), interpolation=cv2.INTER_AREA); fr = ref.copy(); self.draw(fr, s, t)
        k = min(clamp((t - s["a"]) / 0.22) if s["a"] > 0 else 1.0, clamp((s["b"] - t) / 0.22) if s["b"] < self.dur else 1.0)
        if k < 1:
            fr = cv2.addWeighted(fr, k, self.bg, 1 - k, 0); ref = cv2.addWeighted(ref, k, self.bg, 1 - k, 0); b4 = cv2.addWeighted(b4, k, self.bg4, 1 - k, 0)
        z = 1.0 + 0.035 * (t - s["a"]) / (s["b"] - s["a"])
        A = lambda w, h: np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]])
        fr = cv2.warpAffine(fr, A(W, H), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ref = cv2.warpAffine(ref, A(W, H), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        b4 = cv2.warpAffine(b4, A(OW, OH), (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if self.follow and s is self.scenes[-1]: self.follow_prompt(fr, s, t)
        self.chrome(fr, t)
        if t > self.dur - 0.7: fr = cv2.addWeighted(fr, clamp((self.dur - t) / 0.7), np.zeros_like(fr), 0, 0)
        d = cv2.absdiff(fr, ref).max(axis=2); m = cv2.dilate((d > 4).astype(np.uint8) * 255, np.ones((9, 9), np.uint8)); m = cv2.GaussianBlur(m, (0, 0), 3)
        m4 = cv2.resize(m, (OW, OH), interpolation=cv2.INTER_LINEAR); m4 = cv2.merge([m4, m4, m4])
        up = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_CUBIC)
        return cv2.add(cv2.multiply(up, m4, scale=1 / 255.0), cv2.multiply(b4, cv2.bitwise_not(m4), scale=1 / 255.0))

    def follow_prompt(self, fr, s, t):
        """Follow line and button under the closing question, on the closing scene itself (no separate card)."""
        th = self.th; u = t - self.card_t
        if u <= 0: return
        top = int(min(max(s["bottom"] + 56, 1180), 1452)); k = ease(u / 0.6)
        y0, y1 = max(top - 90, 0), min(top + 290, H)                       # soft dark band so it reads over an image
        yy = np.arange(y0, y1, dtype=np.float32); edge = np.minimum((yy - y0) / 90.0, (y1 - yy) / 90.0).clip(0, 1)
        fr[y0:y1] = (fr[y0:y1] * (1 - 0.62 * k * edge)[:, None, None]).astype(np.uint8)
        left = th["align"] == "left"
        sub = T(FOLLOW_LINE, int(46 * th.get("iscale", 1.0)), th["ink"], th["italic"], 0, 860)
        blit(fr, sub, X0 if left else CX - sub.shape[1] / 2, top + 16 * (1 - k), k)
        k3 = clamp((u - 0.35) / 0.35)
        if k3 > 0:
            sp = self.pill_b if u >= 2.05 else self.pill_a
            pop = 1 + 0.10 * np.sin(np.pi * k3) if k3 < 1 else 1.0                      # overshoot on entry
            dip = 1 - 0.07 * np.sin(np.pi * clamp((u - 1.90) / 0.30))                  # the press
            z = (0.6 + 0.4 * ease(k3)) * pop * dip
            im = cv2.resize(sp, (max(2, int(sp.shape[1] * z)), max(2, int(sp.shape[0] * z))), interpolation=cv2.INTER_AREA if z < 1 else cv2.INTER_LINEAR)
            cx = X0 + sp.shape[1] / 2 if left else CX
            blit(fr, im, cx - im.shape[1] / 2, top + 84 + sp.shape[0] / 2 - im.shape[0] / 2, ease(k3))

    DISSOLVE = 0.20   # seconds either side of a scene change over which the two scenes cross-dissolve

    def scene_frame(self, j, t):
        """Scene j complete (picture, lettering, slow push) at time t, which may run a moment past either end."""
        s = self.scenes[j]; fr = self.base(s, t); self.draw(fr, s, t)
        z = 1.0 + 0.035 * clamp((t - s["a"]) / (s["b"] - s["a"]), -0.1, 1.1)
        return cv2.warpAffine(fr, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

    def frame(self, t):
        t = min(t, self.dur - 1e-3)
        for j, s in enumerate(self.scenes):
            if s["a"] <= t < s["b"]:
                fr = self.scene_frame(j, t); D = self.DISSOLVE
                if j > 0 and t - s["a"] < D:
                    k = 0.5 + 0.5 * (t - s["a"]) / D; fr = cv2.addWeighted(fr, k, self.scene_frame(j - 1, t), 1 - k, 0)
                elif j < len(self.scenes) - 1 and s["b"] - t < D:
                    k = 0.5 + 0.5 * (s["b"] - t) / D; fr = cv2.addWeighted(fr, k, self.scene_frame(j + 1, t), 1 - k, 0)
                if self.follow and s is self.scenes[-1]: self.follow_prompt(fr, s, t)
                self.chrome(fr, t)
                if t > self.dur - 0.7: fr = cv2.addWeighted(fr, clamp((self.dur - t) / 0.7), np.zeros_like(fr), 0, 0)
                return fr
        return self.bg.copy()

# ------------------------------------------------------------------ timing
def sentences(ep): return [x for sc in ep["scenes"] for x in sc["say"]]

def estimate(ep):
    out = []; t = 0.0
    for sx in sentences(ep):
        d = max(0.8, len(sx) / 17.5); out.append((t, t + d)); t += d + 0.55
    return out, t - 0.55 + (FOLLOW_TAIL if ep.get("follow", True) else 2.4)

def silences(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "silencedetect=n=-40dB:d=0.16", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x.split("silence_start: ")[1].split()[0]) for x in r.splitlines() if "silence_start" in x]
    en = [float(x.split("silence_end: ")[1].split()[0]) for x in r.splitlines() if "silence_end" in x]
    return list(zip(st, en))

def duration(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)

def align(sents, sil, total):
    """Choose len(sents)-1 pauses as sentence boundaries: fit durations to text length and prefer the longer pauses."""
    sil = [s for s in sil if s[0] > 0.05]; K, M = len(sents), len(sil)
    if M < K - 1: raise SystemExit(f"only {M} pauses for {K} sentences")
    chars = np.array([len(s) for s in sents], float); rate = (total - sum(e - s for s, e in sil)) / chars.sum()
    pre = np.concatenate([[0.0], np.cumsum([e - s for s, e in sil])])
    def seg(i, j):
        st = 0.0 if i < 0 else sil[i][1]; en = total if j == M else sil[j][0]
        return en - st - (pre[j] - pre[i + 1]) * 0.6
    INF = 1e18; cost = np.full((K, M + 1), INF); back = np.zeros((K, M + 1), int)
    bonus = lambda j: 0.0 if j == M else 0.8 * (sil[j][1] - sil[j][0])
    for j in range(M + 1): cost[0, j] = (seg(-1, j) - rate * chars[0]) ** 2 - bonus(j)
    for k in range(1, K):
        for j in range(k, M + 1):
            best, bi = INF, 0
            for i in range(k - 1, j):
                c = cost[k - 1, i]
                if c >= INF: continue
                c += (seg(i, j) - rate * chars[k]) ** 2
                if c < best: best, bi = c, i
            cost[k, j] = best - bonus(j); back[k, j] = bi
    j = M; cuts = []
    for k in range(K - 1, 0, -1): j = back[k, j]; cuts.append(j)
    cuts = cuts[::-1]; out = []; st = 0.0
    for k in range(K):
        en = total if k == K - 1 else sil[cuts[k]][0]; out.append((round(st, 3), round(en, 3)))
        if k < K - 1: st = sil[cuts[k]][1]
    return out

def load(path):
    spec = importlib.util.spec_from_file_location("episode", path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m.EP

if __name__ == "__main__":
    mode, epfile = sys.argv[1], sys.argv[2]; ep = load(epfile)
    if mode == "stills":
        out = sys.argv[3]; os.makedirs(out, exist_ok=True); times, dur = estimate(ep); E = Episode(ep, times, dur)
        shots = [Image.fromarray(E.frame(s["b"] - 0.9)).resize((360, 640), Image.LANCZOS) for s in E.scenes]
        for n in range(0, len(shots), 6):
            g = shots[n:n + 6]; im = Image.new("RGB", (360 * len(g), 640))
            for i, f in enumerate(g): im.paste(f, (360 * i, 0))
            im.save(f"{out}/sheet{n // 6 + 1}.jpg", quality=86)
        print(len(shots), "scenes; overflow:", [(i, s["bottom"]) for i, s in enumerate(E.scenes) if s["bottom"] > 1640])
        if E.follow and E.scenes[-1]["bottom"] > 1400: print("last scene ends at", E.scenes[-1]["bottom"], "- keep it above 1400 so the follow prompt fits under the question")
        print("words:", sum(len(x.split()) for x in sentences(ep)))
        # craft checks (runbook "Craft rules"): pacing, sparse lettering, one picture per scene
        last = len(E.scenes) - 1; imgs = [s["spec"].get("img") for s in E.scenes]
        for i, s in enumerate(E.scenes):
            hold = (s["times"][-1][1] - s["times"][0][0]) if i == last else s["b"] - s["a"]
            lines = sum(len(e.get("t", "x").split("\n")) for e in s["spec"]["els"] if e["k"] in ("label", "big", "italic", "item", "count"))
            if hold > 9.0: print(f"CRAFT: scene {i + 1} holds one picture for about {hold:.0f} s; split it (aim for 4 to 8 s)")
            if s["spec"].get("img") and lines > 4: print(f"CRAFT: scene {i + 1} has {lines} lines of lettering over a photo; keep it to 4 or fewer")
        rep = sorted({x for x in imgs if x and imgs.count(x) > 1})
        if len(rep) > 1 or any(imgs.count(x) > 2 for x in rep): print("CRAFT: pictures used more than once:", rep, "- one deliberate return per episode at most")
        print(f"shots: {len(E.scenes)} ({sum(1 for x in imgs if x)} on pictures); aim for 18 to 24")
    else:
        voice, music, out = sys.argv[3], sys.argv[4], sys.argv[5]
        total = duration(voice); dur = round(total + (FOLLOW_TAIL if ep.get("follow", True) else 2.4), 2); times = align(sentences(ep), silences(voice), total)
        for (a, b), sx in zip(times, sentences(ep)): print(f"{a:7.2f}-{b:7.2f} {len(sx) / (b - a):5.1f}c/s  {sx[:64]}")
        json.dump(dict(dur=dur, times=times), open(out.replace(".mp4", ".timing.json"), "w"))
        E = Episode(ep, times, dur); silent = out.replace(".mp4", ".silent.part.mp4")
        # 1080x1920 is the standard (Matt, 2026-12-22). "4k" as a sixth argument also writes a 2160x3840 file.
        big = len(sys.argv) > 6 and sys.argv[6] == "4k"; n = int(dur * FPS)
        cap = int(min(9000, 88 * 8000 / dur - 200)) if big else int(min(6000, 60 * 8000 / dur - 200))
        size = f"{OW}x{OH}" if big else f"{W}x{H}"
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", size, "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "19", "-maxrate", f"{cap}k", "-bufsize", f"{2 * cap}k", "-preset", "veryfast" if big else "medium",
                              "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write((E.frame4(i / FPS) if big else E.frame(i / FPS)).tobytes())
            if i % 300 == 0: print(f"frame {i}/{n}", flush=True)
        p.stdin.close()
        if p.wait() != 0: sys.exit("video encode failed")
        # music bed: loop with a crossfade when the episode outlasts it, then duck under the voice
        md = duration(music); loops = 1 if md >= dur else 2
        chain = "[2:a]volume=0.14[m0];" if loops == 1 else f"[2:a]asplit[ma][mb];[ma]atrim=0:{md - 2.2},asetpts=N/SR/TB[m1];[mb]atrim=1.0:{md},asetpts=N/SR/TB[m2];[m1][m2]acrossfade=d=4:c1=tri:c2=tri,volume=0.14[m0];"
        fc = (f"[1:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo,apad[v];{chain}"
              f"[m0]aresample=44100,afade=t=in:st=0:d=0.5,afade=t=out:st={dur - 2.4}:d=2.4[m];"
              f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{dur},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]")
        tmp = out.replace(".mp4", ".part.mp4")
        r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", voice, "-i", music, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                            "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-shortest", tmp])
        if r.returncode != 0: sys.exit("mix failed")
        if big:
            m4 = out.replace(".mp4", ".4k.mp4"); os.replace(tmp, m4); os.remove(silent)
            tmp = out.replace(".mp4", ".part.mp4")
            r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", m4, "-vf", "scale=1080:1920:flags=lanczos", "-c:v", "libx264", "-crf", "21", "-maxrate", "3700k", "-bufsize", "7400k",
                                "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp])
            if r.returncode != 0: sys.exit("1080 copy failed")
            os.replace(tmp, out); print("done", out, m4, dur)
        else:
            os.replace(tmp, out); os.remove(silent); print("done", out, dur)
