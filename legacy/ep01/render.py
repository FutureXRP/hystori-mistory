#!/usr/bin/env python3
"""Mary Celeste - episode 1. Vertical 1080x1920 motion graphics, timed to the narration.
usage: render.py stills OUTDIR t1 t2 ...   |   render.py video OUT.mp4
"""
import sys, math, subprocess
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, DUR = 1080, 1920, 30, 80.0
CX = W // 2
F = "/usr/share/fonts/truetype/"
FD = "/home/claude/ep1/fonts/node_modules/@fontsource/playfair-display/files/"
BASK = FD + "playfair-display-latin-700-normal.woff"
SERIF_B = F + "liberation/LiberationSerif-Bold.ttf"
SERIF_I = FD + "playfair-display-latin-400-italic.woff"
MONO = F + "dejavu/DejaVuSansMono.ttf"
MONO_B = F + "dejavu/DejaVuSansMono-Bold.ttf"

# colours are RGB here; frames are kept RGB and piped as rgb24
CREAM = (233, 221, 196)
DIM = (150, 150, 140)
RED = (196, 58, 46)
BLUE = (92, 124, 150)
INK = (10, 15, 22)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x):
    x = clamp(x); return 1 - (1 - x) ** 3
def ramp(t, t0, d=0.5): return ease((t - t0) / d)

_fonts = {}
def font(path, size):
    k = (path, size)
    if k not in _fonts: _fonts[k] = ImageFont.truetype(path, size)
    return _fonts[k]

_text = {}
def T(s, size, color=CREAM, path=BASK, track=0):
    """Render text once to an RGBA uint8 array (with optional letter spacing)."""
    k = (s, size, color, path, track)
    if k in _text: return _text[k]
    f = font(path, size)
    asc, desc = f.getmetrics()
    widths = [f.getlength(c) for c in s]
    w = int(sum(widths) + track * max(0, len(s) - 1)) + 8 if track else int(f.getlength(s)) + 8
    im = Image.new("RGBA", (max(w, 4), asc + desc + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if track:
        x = 4
        for c, cw in zip(s, widths):
            d.text((x, 4), c, font=f, fill=color + (255,)); x += cw + track
    else:
        d.text((4, 4), s, font=f, fill=color + (255,))
    a = np.array(im)
    if a.shape[1] > 940:  # never run past the safe width
        sc = 940 / a.shape[1]
        a = cv2.resize(a, (940, int(a.shape[0] * sc)), interpolation=cv2.INTER_AREA)
    _text[k] = a
    return a

def blit(fr, img, x, y, op=1.0):
    """Alpha-composite RGBA img onto RGB frame at top-left x,y with opacity."""
    if op <= 0.003: return
    h, w = img.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(x, 0), max(y, 0), min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return
    src = img[y0 - y:y1 - y, x0 - x:x1 - x]
    a = (src[:, :, 3:4].astype(np.uint16) * int(op * 256)) >> 8
    roi = fr[y0:y1, x0:x1].astype(np.uint16)
    fr[y0:y1, x0:x1] = ((roi * (255 - a) + src[:, :, :3].astype(np.uint16) * a) // 255).astype(np.uint8)

def put(fr, img, y, op=1.0, cx=CX, rise=0.0):
    blit(fr, img, cx - img.shape[1] / 2, y + rise, op)

def appear(fr, img, y, t, t0, d=0.6, cx=CX, rise=36):
    k = ramp(t, t0, d)
    put(fr, img, y, k, cx, (1 - k) * rise)

def line(fr, p0, p1, color, th=2, op=1.0):
    if op <= 0.003: return
    if op >= 0.995:
        cv2.line(fr, (int(p0[0]), int(p0[1])), (int(p1[0]), int(p1[1])), color, th, cv2.LINE_AA); return
    x0, y0 = int(min(p0[0], p1[0])) - th - 2, int(min(p0[1], p1[1])) - th - 2
    x1, y1 = int(max(p0[0], p1[0])) + th + 2, int(max(p0[1], p1[1])) + th + 2
    x0, y0, x1, y1 = max(x0, 0), max(y0, 0), min(x1, W), min(y1, H)
    roi = fr[y0:y1, x0:x1]; tmp = roi.copy()
    cv2.line(tmp, (int(p0[0]) - x0, int(p0[1]) - y0), (int(p1[0]) - x0, int(p1[1]) - y0), color, th, cv2.LINE_AA)
    cv2.addWeighted(tmp, op, roi, 1 - op, 0, roi)

# ---------------------------------------------------------------- background
def make_bg():
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
    top, bot = np.array([17, 28, 40], np.float32), np.array([6, 10, 15], np.float32)
    g = top[None, None, :] * (1 - yy[..., None]) + bot[None, None, :] * yy[..., None]
    g = np.repeat(g, W, axis=1)
    vig = 1 - 0.42 * (xx ** 2 * 0.9 + (yy * 2 - 1) ** 2 * 0.55)
    g = g * vig[..., None]
    rng = np.random.default_rng(7)
    grain = cv2.GaussianBlur(rng.normal(0, 5.0, (H, W)).astype(np.float32), (0, 0), 0.8)
    g = g + grain[..., None]
    return np.clip(g, 0, 255).astype(np.uint8)

BG = make_bg()

def chrome(fr, t):
    """Persistent header: case-file label and a hairline."""
    k = ramp(t, 0.2, 0.8)
    put(fr, T("UNSOLVED  ·  CASE FILE No. 01", 26, DIM, MONO, 5), 196, 0.9 * k)
    line(fr, (CX - 260 * k, 250), (CX + 260 * k, 250), (70, 80, 90), 1)

def waves(fr, t, y0, rows=6, gap=46, amp=9, color=(38, 56, 74), speed=1.0):
    xs = np.arange(-20, W + 40, 20)
    for i in range(rows):
        ph = t * (0.9 + 0.13 * i) * speed + i * 1.7
        ys = y0 + i * gap + amp * np.sin(xs / (95.0 + 9 * i) + ph) + 3 * np.sin(xs / 31.0 - ph * 1.3)
        pts = np.stack([xs, ys], 1).astype(np.int32).reshape(-1, 1, 2)
        c = tuple(int(v * (1 - 0.09 * i)) for v in color)
        cv2.polylines(fr, [pts], False, c, 2, cv2.LINE_AA)

# ---------------------------------------------------------------- ship asset
def make_ship(scale=1.0, color=CREAM):
    """Brigantine silhouette: square-rigged foremast, gaff mainsail. Drawn 3x, downsampled once."""
    S = 3; w, h = 760, 720
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = color + (255,); dimc = tuple(int(v * 0.62) for v in color) + (255,)
    P = lambda pts: [(x * S, y * S) for x, y in pts]
    # hull
    d.polygon(P([(110, 560), (640, 548), (668, 520), (700, 516), (660, 600), (628, 628), (170, 632), (128, 604)]), fill=c)
    d.line(P([(660, 524), (752, 470)]), fill=c, width=5 * S)          # bowsprit
    d.line(P([(110, 560), (86, 536)]), fill=c, width=4 * S)           # stern rail
    # masts
    d.line(P([(470, 556), (470, 96)]), fill=c, width=7 * S)           # foremast
    d.line(P([(270, 558), (270, 130)]), fill=c, width=7 * S)          # mainmast
    # fore square sails: lower one furled (partial sail), two set
    d.polygon(P([(392, 150), (548, 150), (560, 250), (380, 250)]), fill=c)
    d.polygon(P([(372, 268), (568, 268), (584, 392), (356, 392)]), fill=c)
    d.line(P([(350, 420), (590, 420)]), fill=c, width=6 * S)          # bare yard
    d.polygon(P([(356, 424), (584, 424), (578, 446), (362, 446)]), fill=dimc)  # furled canvas
    # main gaff sail + boom
    d.line(P([(270, 250), (120, 196)]), fill=c, width=5 * S)
    d.line(P([(270, 520), (96, 512)]), fill=c, width=5 * S)
    d.polygon(P([(262, 262), (128, 212), (104, 500), (262, 508)]), fill=dimc)
    # staysail / jib
    d.polygon(P([(486, 150), (742, 470), (486, 500)]), outline=c, width=3 * S)
    d.polygon(P([(486, 250), (640, 484), (486, 500)]), fill=dimc)
    # rigging
    for a, b in [((470, 96), (752, 470)), ((270, 130), (470, 96)), ((270, 130), (86, 536)), ((470, 96), (640, 548)), ((270, 130), (388, 552))]:
        d.line(P([a, b]), fill=c, width=2 * S)
    im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
    return np.array(im)

SHIP = make_ship(1.0)
SHIP_SM = make_ship(0.62)

def ship(fr, img, t, cx, base_y, op=1.0, drift=0.0):
    """Bobbing ship: small rotation and heave. base_y = waterline in the frame."""
    h, w = img.shape[:2]
    ang = 2.2 * math.sin(t * 1.15) + 0.8 * math.sin(t * 0.47 + 1)
    heave = 7 * math.sin(t * 1.15 + 0.9)
    M = cv2.getRotationMatrix2D((w / 2, h * 0.85), ang, 1.0)
    rot = cv2.warpAffine(img, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    blit(fr, rot, cx - w / 2 + drift, base_y - h * 0.86 + heave, op)

# ---------------------------------------------------------------- scenes
def s_date(fr, t):
    # "December fourth, 1872."  0.1 / 2.4
    full = "DECEMBER 4"
    n = int(clamp((t - 0.15) / 0.9) * len(full) + 0.001)
    if n:
        ref = T(full, 104, CREAM, BASK, 10)
        part = T(full[:n], 104, CREAM, BASK, 10)
        blit(fr, part, CX - ref.shape[1] / 2, 690)
    k = ramp(t, 2.35, 0.7)
    yr = T("1872", 330, CREAM, BASK, 6)
    put(fr, yr, 800, k, rise=(1 - k) * 50)
    kl = ramp(t, 2.9, 0.8)
    line(fr, (CX - 300 * kl, 1290), (CX + 300 * kl, 1290), RED, 3)
    appear(fr, T("THE NORTH ATLANTIC", 34, DIM, MONO, 9), 1330, t, 3.2, 0.7)

# map projection for the chart panel
LON0, LON1, LAT1 = -31.8, -5.0, 44.2
PXLON = W / (LON1 - LON0); PXLAT = PXLON / math.cos(math.radians(38.5)); MAPY = 640
def geo(lat, lon): return ((lon - LON0) * PXLON, MAPY + (LAT1 - lat) * PXLAT)
MAPH = int((LAT1 - 33.2) * PXLAT)
AZORES = [(39.45, -31.2, 5), (38.6, -28.7, 6), (38.47, -28.3, 8), (38.65, -28.0, 6), (39.05, -28.0, 4), (38.72, -27.2, 8), (37.8, -25.5, 11), (36.97, -25.1, 5)]
FOUND = (38.33, -17.25)

def make_map():
    """Static chart layer (RGBA): graticule, Azores, Iberian coast. Schematic, not survey-grade."""
    S = 2
    im = Image.new("RGBA", (W * S, (MAPH + 40) * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    g = lambda la, lo: ((geo(la, lo)[0]) * S, (geo(la, lo)[1] - MAPY + 20) * S)
    for lo in range(-30, -6, 5):
        d.line([g(LAT1, lo), g(33.2, lo)], fill=(60, 84, 106, 150), width=S)
    for la in range(34, 45, 2):
        d.line([g(la, LON0), g(la, LON1)], fill=(60, 84, 106, 150), width=S)
    coast = [(44.2, -7.0), (43.7, -7.6), (43.4, -8.3), (43.0, -9.3), (42.1, -8.9), (41.1, -8.7), (40.2, -8.9), (39.4, -9.4),
             (38.7, -9.5), (38.4, -8.8), (37.0, -9.0), (37.0, -7.4), (37.2, -7.0)]
    d.polygon([g(la, lo) for la, lo in coast] + [g(37.2, -4.0), g(44.2, -4.0)], fill=(58, 70, 78, 255), outline=CREAM + (255,))
    d.line([g(la, lo) for la, lo in coast], fill=CREAM + (255,), width=2 * S)
    for la, lo, r in AZORES:
        x, y = g(la, lo); d.ellipse([x - r * S, y - r * S * 0.7, x + r * S, y + r * S * 0.7], fill=CREAM + (255,))
    im = im.resize((W, MAPH + 40), Image.LANCZOS)
    return np.array(im)
MAP = make_map()

def s_map(fr, t):
    # 4.98 "Four hundred miles east of the Azores" 6.77 Azores, 8.5 a ship is drifting under partial sail (10.2)
    k = ramp(t, 4.75, 0.8)
    blit(fr, MAP, 0, MAPY - 20, k)
    line(fr, (0, MAPY - 20), (W * k, MAPY - 20), (90, 110, 128), 1); line(fr, (0, MAPY + MAPH + 20), (W * k, MAPY + MAPH + 20), (90, 110, 128), 1)
    appear(fr, T("400 MILES", 150, CREAM, BASK, 6), 330, t, 4.95, 0.6)
    appear(fr, T("EAST OF THE AZORES", 44, CREAM, MONO, 8), 510, t, 6.0, 0.6)
    ax, ay = geo(38.2, -27.6)
    ka = ramp(t, 6.7, 0.5)
    put(fr, T("AZORES", 30, CREAM, MONO_B, 6), ay + 78, ka, cx=ax + 30)
    px_, py_ = geo(40.3, -6.9)
    put(fr, T("PORTUGAL", 22, CREAM, MONO_B, 2), py_, ka, cx=px_)
    # dashed track east from Santa Maria to where she was found
    sx, sy = geo(36.97, -25.1); fx, fy = geo(*FOUND)
    kr = clamp((t - 7.3) / 1.6)
    segs = 22
    for i in range(int(segs * kr)):
        a, b = i / segs, (i + 0.55) / segs
        line(fr, (sx + (fx - sx) * a, sy + (fy - sy) * a), (sx + (fx - sx) * b, sy + (fy - sy) * b), RED, 4)
    kx = ramp(t, 8.8, 0.35)
    if kx > 0:
        r = 22 + (1 - kx) * 40
        line(fr, (fx - r, fy - r), (fx + r, fy + r), RED, 6, kx); line(fr, (fx - r, fy + r), (fx + r, fy - r), RED, 6, kx)
        pulse = (t - 8.8) % 1.6 / 1.6
        ov = fr.copy(); cv2.circle(ov, (int(fx), int(fy)), int(30 + 70 * pulse), RED, 2, cv2.LINE_AA)
        cv2.addWeighted(ov, (1 - pulse) * 0.8 * kx, fr, 1 - (1 - pulse) * 0.8 * kx, 0, fr)
    appear(fr, T("38°20′ N   17°15′ W", 40, CREAM, MONO, 4), MAPY + MAPH + 70, t, 9.2, 0.6)
    appear(fr, T("Drifting under partial sail", 54, DIM, SERIF_I), MAPY + MAPH + 150, t, 9.6, 0.7)

def s_name(fr, t):
    # 12.47 "Her name is" 13.69 "Mary Celeste"
    k = ramp(t, 12.2, 0.9)
    waves(fr, t, 1090, rows=7, gap=44, color=(46, 68, 90))
    ship(fr, SHIP, t, CX, 1110, k, drift=(t - 14) * 14)
    waves(fr, t + 5, 1150, rows=3, gap=52, amp=12, color=(30, 46, 62))
    appear(fr, T("Her name is", 54, DIM, SERIF_I), 1370, t, 12.45, 0.5)
    k2 = ramp(t, 13.6, 0.7)
    put(fr, T("MARY", 170, CREAM, BASK, 14), 1440, k2, rise=(1 - k2) * 40)
    k3 = ramp(t, 14.0, 0.7)
    put(fr, T("CELESTE", 170, CREAM, BASK, 14), 1610, k3, rise=(1 - k3) * 40)

def s_noone(fr, t):
    # 16.08 The men who board her find (18.27) no one (18.55)
    waves(fr, t, 1330, rows=6, gap=44, color=(40, 58, 78))
    ship(fr, SHIP_SM, t, CX, 1345, 0.55, drift=(t - 18) * 10)
    appear(fr, T("The men who board her find", 58, CREAM, SERIF_I), 520, t, 16.1, 0.6)
    k = ramp(t, 18.5, 0.45)
    im = T("NO ONE.", 210, CREAM, BASK, 8)
    put(fr, im, 630, k, rise=(1 - k) * 30)
    kl = ramp(t, 19.1, 0.6)
    line(fr, (CX - 330 * kl, 900), (CX + 330 * kl, 900), RED, 4)

MISSING = [(20.64, "THE CAPTAIN", "Benjamin Briggs"), (22.87, "HIS WIFE", "Sarah Briggs"),
           (24.87, "THEIR DAUGHTER", "Sophia, age two"), (27.85, "SEVEN SAILORS", "the entire crew")]
def s_missing(fr, t):
    appear(fr, T("ABOARD WHEN SHE SAILED", 34, DIM, MONO, 7), 400, t, 20.3, 0.5)
    for i, (t0, big, small) in enumerate(MISSING):
        y = 520 + i * 270
        k = ramp(t, t0 + 0.15, 0.45)
        if k <= 0: continue
        b = T(big, 104, CREAM, BASK, 5); s = T(small, 46, DIM, SERIF_I)
        put(fr, b, y, k, rise=(1 - k) * 28)
        put(fr, s, y + 132, k * 0.95, rise=(1 - k) * 28)
        ks = ramp(t, t0 + 0.75, 0.4)
        if ks > 0:
            w = b.shape[1] + 50
            line(fr, (CX - w / 2, y + 74), (CX - w / 2 + w * ks, y + 74), RED, 7)

STOCK = [(36.72, "1,700", "BARRELS OF ALCOHOL"), (39.76, "6 MONTHS", "OF FOOD AND WATER"), (43.53, "THE CREW'S", "BELONGINGS, IN THEIR BUNKS")]
def check(fr, x, y, k):
    if k <= 0: return
    p = [(x, y + 26), (x + 22, y + 50), (x + 64, y)]
    a = clamp(k * 2); b = clamp(k * 2 - 1)
    line(fr, p[0], (p[0][0] + (p[1][0] - p[0][0]) * a, p[0][1] + (p[1][1] - p[0][1]) * a), CREAM, 7)
    if b > 0: line(fr, p[1], (p[1][0] + (p[2][0] - p[1][0]) * b, p[1][1] + (p[2][1] - p[1][1]) * b), CREAM, 7)
def s_stock(fr, t):
    # 30.88 The cargo is still in the hold (34.5)
    appear(fr, T("STILL ABOARD", 34, DIM, MONO, 9), 400, t, 30.7, 0.5)
    appear(fr, T("The cargo is still", 76, CREAM, SERIF_I), 470, t, 30.9, 0.6)
    appear(fr, T("in the hold.", 76, CREAM, SERIF_I), 560, t, 32.6, 0.6)
    kl = ramp(t, 34.4, 0.7)
    line(fr, (CX - 380 * kl, 690), (CX + 380 * kl, 690), (90, 110, 128), 2)
    for i, (t0, big, small) in enumerate(STOCK):
        y = 760 + i * 280
        k = ramp(t, t0 + 0.05, 0.5)
        if k <= 0: continue
        b = T(big, 128 if i < 2 else 96, CREAM, BASK, 4); s = T(small, 36, DIM, MONO, 4)
        x0 = 250
        blit(fr, b, x0, y + (1 - k) * 28 + (0 if i < 2 else 26), k)
        blit(fr, s, x0 + 4, y + 164 + (1 - k) * 28, k)
        check(fr, 120, y + 60, clamp((t - t0 - 0.5) / 0.45))

def stamp_img(txt, size=92):
    t = T(txt, size, RED, MONO_B, 10)
    pad = 34; h, w = t.shape[0] + pad * 2, t.shape[1] + pad * 2
    im = np.zeros((h, w, 4), np.uint8); im[pad:pad + t.shape[0], pad:pad + t.shape[1]] = t
    cv2.rectangle(im, (6, 6), (w - 7, h - 7), RED + (255,), 8, cv2.LINE_AA)
    M = cv2.getRotationMatrix2D((w / 2, h / 2), 8, 1.0)
    cos, sin = abs(M[0, 0]), abs(M[0, 1]); nw, nh = int(h * sin + w * cos), int(h * cos + w * sin)
    M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
    return cv2.warpAffine(im, M, (nw, nh), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
STAMP = stamp_img("GONE")

def boat(fr, cx, cy, op, color=CREAM):
    """Small open boat outline (the yawl), dashed when it is the missing one."""
    pts = np.array([[cx - 360, cy - 70], [cx + 360, cy - 70], [cx + 290, cy + 80], [cx - 290, cy + 80]], np.int32)
    n = len(pts)
    for i in range(n):
        a, b = pts[i].astype(float), pts[(i + 1) % n].astype(float)
        L = np.linalg.norm(b - a); k = max(2, int(L / 26))
        for j in range(k):
            p, q = a + (b - a) * (j / k), a + (b - a) * ((j + 0.55) / k)
            line(fr, p, q, color, 4, op)

def s_boat(fr, t):
    # 48.07 Only (49.30) the lifeboat is gone (50.17)
    appear(fr, T("And the only", 84, DIM, SERIF_I), 560, t, 48.05, 0.5)
    appear(fr, T("LIFEBOAT", 150, CREAM, BASK, 6), 670, t, 49.25, 0.5)
    kb = ramp(t, 49.3, 0.6)
    boat(fr, CX, 1040, kb * 0.9)
    k = clamp((t - 50.15) / 0.22)
    if k > 0:
        sc = 1.9 - 0.9 * ease(k)
        im = cv2.resize(STAMP, None, fx=sc, fy=sc, interpolation=cv2.INTER_LINEAR)
        blit(fr, im, CX - im.shape[1] / 2, 1040 - im.shape[0] / 2, ease(k))
    waves(fr, t, 1360, rows=5, gap=44, color=(34, 50, 68))

def s_log(fr, t):
    # 52.83 The final log entry (53.6) is nine (56.09) days old (58.2)
    appear(fr, T("SHIP'S LOG", 34, DIM, MONO, 9), 400, t, 52.6, 0.5)
    appear(fr, T("FINAL ENTRY", 112, CREAM, BASK, 6), 460, t, 52.9, 0.6)
    x0, x1 = 150, W - 150
    dates = ["Nov. 23", "Nov. 24", "Nov. 25"] + [""] * 4
    for i, dtxt in enumerate(dates):
        y = 660 + i * 76
        k = ramp(t, 53.3 + i * 0.07, 0.5)
        line(fr, (x0, y + 60), (x0 + (x1 - x0) * k, y + 60), (70, 86, 100), 1)
        if dtxt:
            blit(fr, T(dtxt, 44, CREAM if i == 2 else DIM, SERIF_I), x0 + 6, y, k)
            # handwriting stand-in: a wavering stroke
            xs = np.arange(x0 + 230, x1 - (90 if i < 2 else 330), 8)
            ys = y + 34 + 5 * np.sin(xs / 9.0 + i) + 3 * np.sin(xs / 3.7)
            n = int(len(xs) * k)
            if n > 2: cv2.polylines(fr, [np.stack([xs[:n], ys[:n]], 1).astype(np.int32).reshape(-1, 1, 2)], False, CREAM if i == 2 else DIM, 2, cv2.LINE_AA)
    # nine empty days tick off
    for j in range(4):
        kk = ramp(t, 54.3 + j * 0.22, 0.3)
        put(fr, T("—", 44, (90, 100, 108), MONO), 660 + (3 + j) * 76 + 2, kk * 0.8, cx=x0 + 60)
    k9 = ramp(t, 56.0, 0.45)
    put(fr, T("9", 300, RED, BASK), 1190, k9, cx=CX - 250, rise=(1 - k9) * 40)
    appear(fr, T("DAYS OLD", 96, CREAM, BASK, 6), 1300, t, 57.9, 0.5, cx=CX + 150)
    appear(fr, T("Last written November 25", 44, DIM, SERIF_I), 1430, t, 58.3, 0.6, cx=CX + 150)

def s_ten(fr, t):
    # 59.88 Ten people left a sound ship (63.1) in the middle of the Atlantic (65.2). None of them (66.96) was ever seen again (69.07)
    k = ramp(t, 59.85, 0.5)
    put(fr, T("10", 430, CREAM, BASK), 330, k, rise=(1 - k) * 40)
    appear(fr, T("PEOPLE", 96, CREAM, BASK, 16), 880, t, 60.15, 0.5)
    # ten figures as dots that go out one by one from 66.96
    for i in range(10):
        x = CX - 4.5 * 84 + i * 84; y = 1070
        kd = ramp(t, 60.5 + i * 0.07, 0.3)
        out = clamp((t - (66.96 + i * 0.2)) / 0.3)
        col = tuple(int(c * (1 - 0.82 * out)) for c in CREAM)
        if kd > 0: cv2.circle(fr, (int(x), int(y)), int(20 * kd), col, -1, cv2.LINE_AA)
    appear(fr, T("left a sound ship", 66, CREAM, SERIF_I), 1140, t, 62.4, 0.6)
    appear(fr, T("in the middle of the Atlantic.", 66, CREAM, SERIF_I), 1230, t, 64.4, 0.6)
    waves(fr, t, 1640, rows=4, gap=44, color=(34, 50, 68))
    k2 = ramp(t, 66.9, 0.6)
    put(fr, T("NONE WAS EVER", 92, RED, BASK, 6), 1370, k2, rise=(1 - k2) * 30)
    k3 = ramp(t, 68.4, 0.6)
    put(fr, T("SEEN AGAIN.", 92, RED, BASK, 6), 1480, k3, rise=(1 - k3) * 30)

def s_why(fr, t):
    # 71.40 So why (71.65) would you abandon a ship (74.6) that wasn't sinking? (77.07)
    waves(fr, t, 1400, rows=4, gap=44, color=(40, 58, 78))
    ship(fr, SHIP_SM, t, CX, 1420, 0.5 * ramp(t, 71.2, 1.0), drift=(t - 75) * 8)
    k = ramp(t, 71.6, 0.5)
    put(fr, T("WHY", 300, CREAM, BASK, 10), 330, k, rise=(1 - k) * 40)
    appear(fr, T("would you abandon a ship", 70, CREAM, SERIF_I), 690, t, 73.6, 0.6)
    k2 = ramp(t, 76.7, 0.6)
    put(fr, T("THAT WASN'T", 104, CREAM, BASK, 6), 800, k2, rise=(1 - k2) * 30)
    put(fr, T("SINKING?", 136, RED, BASK, 6), 912, ramp(t, 77.05, 0.5))
    appear(fr, T("What do you think happened?", 50, CREAM, SERIF_I), 1500, t, 78.3, 0.7)

SCENES = [(0.0, 4.7, s_date), (4.7, 12.2, s_map), (12.2, 15.9, s_name), (15.9, 20.3, s_noone), (20.3, 30.6, s_missing),
          (30.6, 47.75, s_stock), (47.75, 52.55, s_boat), (52.55, 59.65, s_log), (59.65, 71.1, s_ten), (71.1, DUR, s_why)]
XF = 0.3  # fade each scene in/out against the background

def frame_at(t):
    for a, b, fn in SCENES:
        if a <= t < b or (b == DUR and a <= t <= DUR + 0.01):
            fr = BG.copy()
            fn(fr, t)
            k = min(clamp((t - a) / XF) if a > 0 else 1.0, clamp((b - t) / XF) if b != DUR else clamp((DUR - t) / 0.6))
            if k < 1: fr = cv2.addWeighted(fr, k, BG, 1 - k, 0)
            # slow push-in per scene keeps every held card alive
            z = 1.0 + 0.035 * (t - a) / (b - a)
            M = np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H / 2]])
            fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            chrome(fr, t)
            if DUR - 0.6 < t <= DUR + 0.01: fr = cv2.addWeighted(fr, clamp((DUR - t) / 0.6), np.zeros_like(fr), 0, 0)
            return fr
    return BG.copy()

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        out = sys.argv[2]
        for s in sys.argv[3:]:
            t = float(s); Image.fromarray(frame_at(t)).resize((540, 960), Image.LANCZOS).save(f"{out}/f_{t:05.2f}.jpg", quality=85)
    else:
        out = sys.argv[2]; tmp = out.replace(".mp4", ".part.mp4")
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
        n = int(DUR * FPS); tm = lambda t: t
        if len(sys.argv) > 3:  # time map: play the take-2 timeline against another take's word timings
            import json
            mp = json.load(open(sys.argv[3])); xs = [q[0] for q in mp["pts"]]; ys = [q[1] for q in mp["pts"]]
            n = int(mp["dur"] * FPS); tm = lambda t: float(np.interp(t, xs, ys))
        for i in range(n):
            p.stdin.write(frame_at(tm(i / FPS)).tobytes())
            if i % 300 == 0: print(i, n, flush=True)
        p.stdin.close()
        if p.wait() == 0:
            import os; os.replace(tmp, out); print("done", out)
        else:
            sys.exit("ffmpeg failed")
