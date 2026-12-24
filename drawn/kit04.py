"""Drawing kit for the drawn-style episode 4 (ember look): skies, a town skyline, people in silhouette, props.
Everything is vector drawing with cairo at 2160x3840; nothing is a photograph or a generated image.
Built on the helpers in beta/drawn_ep01/render.py (surfaces, lettering, grain)."""
import os, sys, math, importlib.util
import numpy as np, cv2
import cairocffi as cairo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location("drawn_base", os.path.join(ROOT, "beta", "drawn_ep01", "render.py"))
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)
B.FONTS.update(big="abril-fatface-latin-400-normal.woff", it="playfair-display-latin-400-italic.woff",
               mono="ibm-plex-mono-latin-400-normal.woff", monob="ibm-plex-mono-latin-600-normal.woff")
W, H, FPS, TAU = B.W, B.H, B.FPS, B.TAU
new, blurred, mask_surface, noise, clamp, ease, eout = B.new, B.blurred, B.mask_surface, B.noise, B.clamp, B.ease, B.eout
INK = (244, 230, 206); DIM = (206, 170, 140); ACC = (246, 190, 78); RED = (214, 44, 34)
BLACK = (0.045, 0.018, 0.014)


def lerp(a, b, k): return a + (b - a) * k
def mixc(c0, c1, k): return tuple(lerp(a, b, k) for a, b in zip(c0, c1))

# ---------------------------------------------------------------- skies
SKIES = dict(
    dusk=[(0, (0.070, 0.022, 0.030)), (0.30, (0.26, 0.055, 0.045)), (0.58, (0.66, 0.17, 0.06)), (0.80, (0.93, 0.42, 0.10)), (1, (0.99, 0.74, 0.30))],
    day=[(0, (0.36, 0.13, 0.07)), (0.35, (0.72, 0.30, 0.10)), (0.70, (0.95, 0.58, 0.22)), (1, (1.0, 0.86, 0.56))],
    night=[(0, (0.020, 0.016, 0.040)), (0.45, (0.060, 0.030, 0.070)), (0.80, (0.17, 0.05, 0.06)), (1, (0.36, 0.10, 0.06))],
    dawn=[(0, (0.20, 0.20, 0.30)), (0.40, (0.46, 0.38, 0.44)), (0.75, (0.86, 0.62, 0.52)), (1, (0.99, 0.86, 0.66))],
    dark=[(0, (0.035, 0.012, 0.012)), (0.6, (0.10, 0.028, 0.022)), (1, (0.22, 0.06, 0.035))],
)
def make_sky(kind, horizon, sun=None, stars=0, seed=1):
    """A graded sky down to the horizon, with an optional glowing sun or moon (x, y, radius, colour)."""
    s, c = new(W, H)
    g = cairo.LinearGradient(0, 0, 0, horizon)
    for p, col in SKIES[kind]: g.add_color_stop_rgb(p, *col)
    c.set_source(g); c.paint()
    r = np.random.default_rng(seed)
    for _ in range(stars):
        x, y = r.uniform(0, W), r.uniform(0, horizon * 0.6); m = r.uniform(0.2, 1) ** 2
        c.set_source_rgba(1, 0.92, 0.82, (0.2 + 0.7 * m) * (1 - y / (horizon * 0.6))); c.arc(x, y, 1.2 + 3 * m, 0, TAU); c.fill()
    if sun:
        sx, sy, sr, col = sun
        gl, gc = new(W, H)
        for rr, a in ((sr * 9, 0.10), (sr * 4.5, 0.18), (sr * 2.2, 0.35)):
            gc.set_source_rgba(*col, a); gc.arc(sx, sy, rr, 0, TAU); gc.fill()
        c.set_source_surface(blurred(gl, 170)); c.paint()
        g = cairo.RadialGradient(sx, sy, sr * 0.2, sx, sy, sr); g.add_color_stop_rgb(0, *mixc(col, (1, 1, 1), 0.55)); g.add_color_stop_rgb(1, *col)
        c.set_source(g); c.arc(sx, sy, sr, 0, TAU); c.fill()
    return s

def make_haze(seed, color, amount=0.5, sig=300, hgt=1500):
    n = noise(W * 2, hgt, sig, seed); a = np.clip((n - 0.46) * 3.0, 0, 1) ** 1.3 * amount
    a *= np.clip(np.sin(np.linspace(0, math.pi, hgt, dtype=np.float32)), 0, 1)[:, None] ** 1.2
    return mask_surface(a, color)

class Embers:
    """Sparks and dust rising through the frame."""
    def __init__(self, n=120, seed=2, color=(1.0, 0.62, 0.22), y0=900, y1=3900, size=(1.5, 6), speed=1.0):
        r = np.random.default_rng(seed); self.col = color; self.y0, self.y1 = y0, y1; self.sp = speed
        self.p = [(r.uniform(0, W), r.uniform(0, 1), r.uniform(*size), r.uniform(0, TAU), r.uniform(0.3, 1)) for _ in range(n)]
    def draw(self, ctx, t, alpha=1.0):
        ctx.set_operator(cairo.OPERATOR_ADD)
        for (x, ph0, rad, ph, sp) in self.p:
            k = (ph0 + t * 0.045 * sp * self.sp) % 1.0; y = self.y1 - (self.y1 - self.y0) * k
            xx = (x + 70 * math.sin(t * 0.6 * sp + ph) + t * 22 * sp) % W
            a = math.sin(k * math.pi) * (0.55 + 0.45 * math.sin(t * 3 * sp + ph)) * alpha
            ctx.set_source_rgba(*self.col, max(0, a) * 0.8); ctx.arc(xx, y, rad, 0, TAU); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_OVER)


# ---------------------------------------------------------------- the town
def house(c, x, base, w, wall, roof, col, r, frame=None, lit=None, jetty=0):
    """One gabled house, front on. frame: colour of the timber framing drawn on the wall; lit: colour of lit windows."""
    c.set_source_rgb(*col)
    c.rectangle(x, base - wall, w, wall + 4); c.fill()
    if jetty:
        c.rectangle(x - jetty, base - wall, w + 2 * jetty, wall * 0.52); c.fill()
    ex = jetty + w * 0.04
    c.move_to(x - ex, base - wall); c.line_to(x + w / 2, base - wall - roof); c.line_to(x + w + ex, base - wall); c.close_path(); c.fill()
    if r.uniform() < 0.7:
        cx = x + w * r.uniform(0.15, 0.8); ch = roof * r.uniform(0.45, 0.8); c.rectangle(cx, base - wall - ch - w * 0.1, w * 0.09, ch); c.fill()
    if frame:
        c.set_source_rgba(*frame); lw = max(3.0, w * 0.018); c.set_line_width(lw)
        x0, x1 = x - jetty, x + w + jetty; top = base - wall
        for yy in (top + 4, top + wall * 0.26, top + wall * 0.52):
            c.move_to(x0, yy); c.line_to(x1, yy); c.stroke()
        c.move_to(x, base - wall * 0.24); c.line_to(x + w, base - wall * 0.24); c.stroke()
        n = max(3, int(w / 150))
        for k in range(n + 1):
            xx = x0 + (x1 - x0) * k / n; c.move_to(xx, top); c.line_to(xx, top + wall * 0.52); c.stroke()
            xx = x + w * k / n; c.move_to(xx, top + wall * 0.52); c.line_to(xx, base); c.stroke()
        for k in range(n):                                   # braces
            xa = x0 + (x1 - x0) * k / n; xb = x0 + (x1 - x0) * (k + 1) / n
            if k % 2 == 0: c.move_to(xa, top + wall * 0.26); c.line_to(xb, top + 4)
            else: c.move_to(xb, top + wall * 0.52); c.line_to(xa, top + wall * 0.26)
            c.stroke()
        c.move_to(x - ex, top); c.line_to(x + w / 2, top - roof); c.line_to(x + w + ex, top); c.stroke()
        for k in (0.3, 0.55, 0.78):
            hw = (w / 2 + ex) * (1 - k); c.move_to(x + w / 2 - hw, top - roof * k); c.line_to(x + w / 2 + hw, top - roof * k); c.stroke()
        c.move_to(x + w / 2, top - roof); c.line_to(x + w / 2, top); c.stroke()
    if lit is not None:
        n = max(2, int(w / 170)); ww, wh = w * 0.11, wall * 0.13
        for row, yy in enumerate((base - wall * 0.90, base - wall * 0.44)):
            for k in range(n):
                if r.uniform() < 0.25: continue
                xx = x + w * (k + 0.5) / n - ww / 2
                if row == 1 and x + w * 0.4 - ww * 1.2 < xx < x + w * 0.6 + ww * 0.2: continue
                on = lit[1] if (r.uniform() < lit[2] and not (lit[0] == "low" and row == 0)) else (0.0, 0.0, 0.0, 0.55)
                c.set_source_rgba(*on); c.rectangle(xx, yy, ww, wh); c.fill()
                c.set_source_rgba(*col, 1); c.set_line_width(max(2, ww * 0.08)); c.move_to(xx + ww / 2, yy); c.line_to(xx + ww / 2, yy + wh); c.move_to(xx, yy + wh / 2); c.line_to(xx + ww, yy + wh / 2); c.stroke()
        gw = w * 0.2; c.set_source_rgba(0, 0, 0, 0.5); c.move_to(x + w * 0.4, base); c.line_to(x + w * 0.4, base - wall * 0.2)
        c.arc(x + w * 0.4 + gw / 2, base - wall * 0.2, gw / 2, math.pi, TAU); c.line_to(x + w * 0.4 + gw, base); c.fill()

def cathedral(c, x, base, s, col, glow=None):
    """Strasbourg's west front in silhouette: the twin-tower block with its one spire on the north tower, the nave behind."""
    c.set_source_rgb(*col)
    c.rectangle(x + 330 * s, base - 520 * s, 900 * s, 524 * s); c.fill()                                         # nave
    c.move_to(x + 330 * s, base - 520 * s); c.line_to(x + 400 * s, base - 690 * s); c.line_to(x + 1230 * s, base - 690 * s); c.line_to(x + 1230 * s, base - 520 * s); c.fill()
    for k in range(8):                                                                                             # buttress pinnacles
        px = x + (420 + k * 100) * s; c.move_to(px - 12 * s, base - 520 * s); c.line_to(px, base - 610 * s); c.line_to(px + 12 * s, base - 520 * s); c.fill()
    c.rectangle(x, base - 860 * s, 420 * s, 864 * s); c.fill()                                                     # west block
    c.rectangle(x - 8 * s, base - 880 * s, 436 * s, 24 * s); c.fill()
    for k in range(9):
        px = x + k * 52 * s; c.move_to(px - 9 * s, base - 880 * s); c.line_to(px, base - 940 * s); c.line_to(px + 9 * s, base - 880 * s); c.fill()
    c.rectangle(x + 18 * s, base - 1290 * s, 168 * s, 430 * s); c.fill()                                           # the octagon
    for dx in (18, 186):
        c.move_to(x + (dx - 16) * s, base - 1290 * s); c.line_to(x + dx * s, base - 1390 * s); c.line_to(x + (dx + 16) * s, base - 1290 * s); c.fill()
    for i in range(7):                                                                                             # the stepped spire
        w0 = (150 - i * 20) * s; y0 = base - (1290 + i * 62) * s
        c.rectangle(x + 102 * s - w0 / 2, y0 - 62 * s, w0, 64 * s); c.fill()
        for sx in (-1, 1):
            px = x + 102 * s + sx * w0 / 2; c.move_to(px - 7 * s, y0 - 60 * s); c.line_to(px, y0 - 104 * s); c.line_to(px + 7 * s, y0 - 60 * s); c.fill()
    c.move_to(x + 82 * s, base - 1722 * s); c.line_to(x + 102 * s, base - 1900 * s); c.line_to(x + 122 * s, base - 1722 * s); c.fill()
    c.set_line_width(5 * s); c.move_to(x + 102 * s, base - 1900 * s); c.line_to(x + 102 * s, base - 1950 * s); c.move_to(x + 88 * s, base - 1930 * s); c.line_to(x + 116 * s, base - 1930 * s); c.stroke()
    if glow:
        c.set_source_rgba(*glow)
        for k in range(4):
            px = x + 102 * s; yy = base - (960 + k * 100) * s; c.rectangle(px - 40 * s, yy, 18 * s, 70 * s); c.fill(); c.rectangle(px + 22 * s, yy, 18 * s, 70 * s); c.fill()

def make_town(base, seed, col, wmin=170, wmax=330, hmin=260, hmax=520, frame=None, lit=None, width=None, gaps=0.0, jetty=0):
    """A row of houses as one wide surface (so it can drift for parallax). Returns (surface, width)."""
    width = width or int(W * 1.5); s, c = new(width, H); r = np.random.default_rng(seed); x = -r.uniform(0, 120)
    while x < width:
        w = r.uniform(wmin, wmax); wall = r.uniform(hmin, hmax); roof = w * r.uniform(0.62, 0.95)
        house(c, x, base, w, wall, roof, col, r, frame, lit, jetty)
        x += w * (1.0 + (r.uniform(0, gaps) if gaps else -r.uniform(0.0, 0.05)))
    c.set_source_rgb(*col); c.rectangle(0, base - 2, width, H - base + 2); c.fill()
    return s

def cobbles(base, col_far, col_near, seed=4, line=(0, 0, 0, 0.28), light=None):
    """The square: a ground plane with courses of setts closing up toward the horizon."""
    s, c = new(W + 600, H - base + 40)
    g = cairo.LinearGradient(0, 0, 0, H - base); g.add_color_stop_rgb(0, *col_far); g.add_color_stop_rgb(1, *col_near); c.set_source(g); c.paint()
    r = np.random.default_rng(seed); y = 6.0; i = 0
    while y < H - base + 40:
        p = y / (H - base); gap = 10 + 120 * p ** 1.25; cw = gap * 2.1
        c.set_source_rgba(*line[:3], line[3] * (0.35 + 0.65 * p)); c.set_line_width(1.5 + 5 * p)
        c.move_to(0, y); c.line_to(W + 600, y); c.stroke()
        x = -r.uniform(0, cw) + (cw / 2 if i % 2 else 0)
        while x < W + 600:
            c.move_to(x, y); c.line_to((W + 600) / 2 + (x - (W + 600) / 2) * (y + gap + 70) / (y + 70), y + gap); c.stroke(); x += cw * r.uniform(0.85, 1.15)
        if light:
            c.set_source_rgba(*light[:3], light[3] * 0.45 * (1 - p) ** 1.5); c.set_line_width(1.2 + 3 * p); c.move_to(0, y + 3 + 4 * p); c.line_to(W + 600, y + 3 + 4 * p); c.stroke()
        y += gap; i += 1
    return s


# ---------------------------------------------------------------- people, in silhouette
def dance_pose(t, seed, energy=1.0, tired=0.0):
    """Joint angles for a frantic, jerky dance. Angles in radians; 0 is hanging straight down."""
    r = np.random.default_rng(seed); f = r.uniform(1.2, 1.8); ph = r.uniform(0, TAU, 8); am = r.uniform(0.7, 1.1, 6) * energy
    upL, upR = r.choice([2.45, 1.9, 1.35, 0.8], p=[0.3, 0.3, 0.25, 0.15]), r.choice([2.45, 1.9, 1.35, 0.8], p=[0.3, 0.3, 0.25, 0.15])
    s1 = math.sin(TAU * f * t + ph[0]); s2 = math.sin(TAU * f * t * 2 + ph[1]); s3 = math.sin(TAU * f * 0.5 * t + ph[2])
    jerk = math.sin(TAU * f * 3.1 * t + ph[3]) * 0.10
    return dict(
        thL=0.36 * am[0] * s1 + 0.07, knL=max(0, -s1) * 0.85 * am[0] + 0.08, thR=-0.36 * am[1] * s1 - 0.07, knR=max(0, s1) * 0.85 * am[1] + 0.08,
        shL=lerp(-upL + 0.5 * am[2] * s3 + 0.3 * s2 + jerk, -0.45 + 0.25 * s2, tired), elL=lerp(-0.7 - 0.5 * s2 * am[3], -0.4, tired),
        shR=lerp(upR + 0.5 * am[4] * math.sin(TAU * f * 0.5 * t + ph[4]) - 0.3 * s2, 0.45 - 0.25 * s2, tired), elR=lerp(0.7 + 0.5 * am[5] * math.sin(TAU * f * t + ph[5]), 0.4, tired),
        lean=0.13 * s3 * am[0] + 0.04 * s2 + 0.22 * tired, sway=0.03 * s1, bounce=abs(math.sin(TAU * f * t + ph[0])) * 0.03 * energy,
        head=0.22 * math.sin(TAU * f * t + ph[6]) + 0.3 * tired, swing=0.10 * math.sin(TAU * f * t + ph[0] - 0.9))

STAND = dict(thL=0.05, knL=0.04, thR=-0.05, knR=0.04, shL=-0.10, elL=-0.12, shR=0.10, elR=0.12, lean=0.0, sway=0.0, bounce=0.0, head=0.0, swing=0.0)

def _limb(ctx, x0, y0, x1, y1, w0, w1):
    """A tapered limb with rounded ends."""
    dx, dy = x1 - x0, y1 - y0; ln = math.hypot(dx, dy) or 1e-6; nx, ny = -dy / ln, dx / ln; a = math.atan2(dy, dx)
    ctx.move_to(x0 + nx * w0, y0 + ny * w0); ctx.line_to(x1 + nx * w1, y1 + ny * w1); ctx.arc(x1, y1, w1, a + math.pi / 2, a - math.pi / 2 + TAU * 0, ) if False else None
    ctx.new_path(); ctx.arc(x0, y0, w0, a + math.pi / 2, a + math.pi * 1.5); ctx.arc(x1, y1, w1, a - math.pi / 2, a + math.pi / 2); ctx.close_path(); ctx.fill()

def figure(ctx, x, y, h, pose, woman=True, col=BLACK, hat=0, prop=None, t=0.0):
    """A person in silhouette, feet at (x, y), h tall. Clothes of the early 1500s: a long gown and coif, or a tunic, hose and cap."""
    ctx.save(); ctx.translate(x + pose["sway"] * h, y - pose["bounce"] * h); ctx.scale(h, h)
    if len(col) == 3: ctx.set_source_rgb(*col)
    else: ctx.set_source_rgba(*col)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    hipy = -0.50; lean = pose["lean"]
    def pt(x0, y0, ang, ln): return x0 + math.sin(ang) * ln, y0 + math.cos(ang) * ln
    feet = []
    for (hx, hy), th, kn in (((-0.045, hipy), pose["thL"], pose["knL"]), ((0.045, hipy), pose["thR"], pose["knR"])):
        kx, ky = pt(hx, hy, th, 0.245); ax, ay = pt(kx, ky, th - kn, 0.245); ay = min(ay, -0.014)
        _limb(ctx, hx, hy, kx, ky, 0.044, 0.030); _limb(ctx, kx, ky, ax, ay, 0.030, 0.019)
        d = 1 if (th - kn * 0.3) >= 0 else -1
        ctx.move_to(ax - 0.018 * d, ay - 0.016); ctx.curve_to(ax + 0.03 * d, ay - 0.016, ax + 0.07 * d, ay + 0.0, ax + 0.088 * d, ay + 0.016)
        ctx.line_to(ax - 0.026 * d, ay + 0.016); ctx.close_path(); ctx.fill()
        feet.append((ax, ay))
    shx, shy = pt(0, hipy, math.pi + lean, 0.295); hw = 0.088 if woman else 0.098
    sL, sR = (shx - hw, shy + 0.02), (shx + hw, shy + 0.02); wy = hipy - 0.10; ww = 0.058 if woman else 0.072
    wx = (shx) * 0.35
    ctx.move_to(sL[0], sL[1]); ctx.curve_to(sL[0] + 0.02, shy - 0.012, sR[0] - 0.02, shy - 0.012, sR[0], sR[1])
    ctx.curve_to(sR[0] + 0.004, shy + 0.10, wx + ww, wy - 0.06, wx + ww, wy); ctx.curve_to(wx + ww, wy + 0.05, 0.082, hipy - 0.03, 0.084, hipy + 0.04)
    ctx.line_to(-0.084, hipy + 0.04); ctx.curve_to(-0.082, hipy - 0.03, wx - ww, wy + 0.05, wx - ww, wy)
    ctx.curve_to(wx - ww, wy - 0.06, sL[0] - 0.004, shy + 0.10, sL[0], sL[1]); ctx.close_path(); ctx.fill()
    if woman:                                                   # the gown follows the legs and swings behind the step
        mid = (feet[0][0] + feet[1][0]) / 2; spread = abs(feet[0][0] - feet[1][0]); half = 0.135 + 0.22 * spread; sw = pose.get("swing", 0.0)
        hemL, hemR = mid - half + sw, mid + half + sw; hy = -0.06 - pose["bounce"] * 0.5
        ctx.move_to(wx - ww, wy - 0.01); ctx.line_to(wx + ww, wy - 0.01)
        ctx.curve_to(0.115, hipy + 0.06, hemR - 0.03, hy - 0.26, hemR, hy - 0.008)
        ctx.curve_to(mid + half * 0.5 + sw, hy + 0.03, mid - half * 0.5 + sw, hy - 0.012, hemL, hy + 0.01)
        ctx.curve_to(hemL + 0.03, hy - 0.26, -0.115, hipy + 0.06, wx - ww, wy - 0.01); ctx.close_path(); ctx.fill()
    else:                                                       # a belted tunic to mid-thigh
        sw = pose.get("swing", 0.0) * 0.5
        ctx.move_to(wx - ww, wy); ctx.line_to(wx + ww, wy); ctx.curve_to(0.10, hipy, 0.118 + sw, hipy + 0.07, 0.122 + sw, hipy + 0.125)
        ctx.curve_to(0.04 + sw, hipy + 0.14, -0.04 + sw, hipy + 0.13, -0.122 + sw, hipy + 0.122); ctx.curve_to(-0.118 + sw, hipy + 0.07, -0.10, hipy, wx - ww, wy); ctx.close_path(); ctx.fill()
    hands = []
    for (ax0, ay0), sh, el, sd in ((sL, pose["shL"], pose["elL"], -1), (sR, pose["shR"], pose["elR"], 1)):
        ax0 -= sd * 0.018; ex, ey = pt(ax0, ay0, sh + lean, 0.158); hx, hy_ = pt(ex, ey, sh + el + lean, 0.148)
        _limb(ctx, ax0, ay0, ex, ey, 0.030 if woman else 0.028, 0.021); _limb(ctx, ex, ey, hx, hy_, 0.021, 0.014)
        fx, fy = pt(hx, hy_, sh + el + lean, 0.030); _limb(ctx, hx, hy_, fx, fy, 0.017, 0.012)
        hands.append((fx, fy))
    cx, cy = pt(shx, shy, math.pi + lean + pose["head"] * 0.5, 0.120)
    _limb(ctx, shx, shy + 0.012, cx, cy, 0.023, 0.019)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(-(lean + pose["head"]) * 0.7)
    ctx.save(); ctx.scale(0.050, 0.062); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.fill()
    if woman:                                                   # coif and veil
        ctx.save(); ctx.translate(-0.008, -0.026); ctx.rotate(-0.2); ctx.scale(0.064, 0.050); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.fill()
    elif hat == 1:                                              # flat cap with a brim
        ctx.save(); ctx.translate(0, -0.046); ctx.scale(0.082, 0.020); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.fill()
        ctx.save(); ctx.translate(-0.006, -0.062); ctx.scale(0.058, 0.028); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.fill()
    elif hat == 2:                                              # a hood
        ctx.move_to(-0.056, 0.03); ctx.curve_to(-0.07, -0.085, 0.05, -0.095, 0.058, -0.01); ctx.line_to(0.054, 0.05); ctx.curve_to(0.02, 0.09, -0.03, 0.09, -0.056, 0.03); ctx.fill()
    else:                                                       # cropped hair
        ctx.save(); ctx.translate(0, -0.012); ctx.scale(0.056, 0.058); ctx.arc(0, 0, 1, math.pi, TAU); ctx.restore(); ctx.fill()
    ctx.restore()
    if prop == "pipe":
        ctx.set_line_width(0.017); ctx.move_to(cx, cy + 0.05); ctx.line_to(cx + 0.012, cy + 0.30); ctx.stroke()
        ctx.move_to(cx + 0.012, cy + 0.25); ctx.line_to(cx + 0.047, cy + 0.325); ctx.line_to(cx - 0.023, cy + 0.325); ctx.close_path(); ctx.fill()
    elif prop == "fiddle":
        fx, fy = sL[0] + 0.02, sL[1] + 0.0
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(-1.15)
        ctx.save(); ctx.scale(0.046, 0.062); ctx.arc(0, -1.2, 1, 0, TAU); ctx.restore(); ctx.fill(); ctx.save(); ctx.scale(0.038, 0.05); ctx.arc(0, -3.0, 1, 0, TAU); ctx.restore(); ctx.fill()
        ctx.set_line_width(0.016); ctx.move_to(0, -0.18); ctx.line_to(0, -0.33); ctx.stroke(); ctx.restore()
        ctx.set_line_width(0.008); bx, by = hands[1]; ctx.move_to(bx + 0.04, by + 0.03); ctx.line_to(bx - 0.26, by - 0.12); ctx.stroke()
    elif prop == "drum":
        ctx.save(); ctx.translate(0.03, hipy + 0.03); ctx.rotate(0.25); ctx.rectangle(-0.10, -0.07, 0.20, 0.14); ctx.fill()
        for yy in (-0.07, 0.07): ctx.save(); ctx.translate(0, yy); ctx.scale(0.10, 0.026); ctx.arc(0, 0, 1, 0, TAU); ctx.restore(); ctx.fill()
        ctx.restore(); ctx.set_line_width(0.011)
        for (hx, hy_) in hands: ctx.move_to(hx, hy_); ctx.line_to(hx * 0.3 + 0.02, hipy - 0.055); ctx.stroke()
    ctx.restore()

def soft_shadows(ctx, items, alpha=0.4, length=1.5, sun_x=None, div=1400.0, q=8):
    """Cast shadows for (x, y, h, pose, woman, hat) figures: drawn small, blurred, laid on the ground away from the sun."""
    w, h = W // q, H // q
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(s); c.scale(1.0 / q, 1.0 / q)
    for (x, y, hh, pose, woman, hat) in items:
        sk = 0.0 if sun_x is None else -max(-0.9, min(0.9, (x - sun_x) / div))
        c.save(); c.translate(x, y); c.transform(cairo.Matrix(1, 0, sk, -length, 0, 0)); c.translate(-x, -y)
        figure(c, x, y, hh, dict(pose, bounce=0), woman, (0.03, 0.01, 0.01), hat); c.restore()
    s.flush(); a = np.ndarray((h, w, 4), np.uint8, s.get_data()); cv2.GaussianBlur(a, (0, 0), 1.3, dst=a); s.mark_dirty()
    ctx.save(); ctx.scale(q, q); ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_BILINEAR); ctx.paint_with_alpha(alpha); ctx.restore()

def shadow(ctx, x, y, h, pose, woman, length=1.5, skew=0.0, alpha=0.38, hat=0):
    """The figure's shadow, thrown toward us by a low sun behind."""
    ctx.save(); ctx.translate(x, y); ctx.transform(cairo.Matrix(1, 0, skew, -length, 0, 0)); ctx.translate(-x, -y)
    ctx.push_group(); figure(ctx, x, y, h, dict(pose, bounce=0), woman, (0.03, 0.01, 0.01), hat); ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha); ctx.restore()


class Crowd:
    """Dancers set out in depth; nearer ones are larger and lower in the frame."""
    def __init__(self, n, seed, y_far, y_near, h_far, h_near, x0=-100, x1=W + 100, col_far=None, col_near=BLACK, energy=1.0):
        r = np.random.default_rng(seed); self.f = []
        for i in range(n):
            d = (i + r.uniform(0, 1)) / n; x = r.uniform(x0, x1)
            self.f.append(dict(x=x, y=lerp(y_far, y_near, d ** 1.3), h=lerp(h_far, h_near, d ** 1.3) * r.uniform(0.9, 1.08), seed=int(r.integers(1, 10 ** 6)),
                               woman=r.uniform() < 0.55, hat=int(r.integers(0, 3)), col=mixc(col_far or col_near, col_near, d), en=energy * r.uniform(0.75, 1.15), born=i))
        self.f.sort(key=lambda a: a["y"])
    def draw(self, ctx, t, shadows=True, count=None, pop=None, sh_alpha=0.34, sh_len=1.5, skew=0.0, sun_x=None, sun_div=1400.0):
        vis = []
        for a in self.f:
            k = 1.0
            if pop is not None:
                k = clamp((t - pop(a["born"])) / 0.25)
                if k <= 0: continue
            vis.append((a, k, dance_pose(t, a["seed"], a["en"])))
        if shadows and sh_alpha > 0:
            soft_shadows(ctx, [(a["x"], a["y"], a["h"] * k, p, a["woman"], a["hat"]) for a, k, p in vis], sh_alpha, sh_len, sun_x, sun_div)
        for a, k, p in vis:
            figure(ctx, a["x"], a["y"], a["h"] * (0.6 + 0.4 * k), p, a["woman"], a["col"], a["hat"])
