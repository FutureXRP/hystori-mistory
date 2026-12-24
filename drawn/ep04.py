#!/usr/bin/env python3
"""Episode 4, The Dancing Plague of Strasbourg, in the drawn style: every picture is vector drawing done here
(no photographs, no generated images), 2160x3840, lit and animated per frame. Silhouettes against an ember sky.

  python3 drawn/ep04.py OUT.mp4                 full render (4K master)
  python3 drawn/ep04.py stills DIR [t ...]      full-size frames to look at (default: one per shot)
"""
import os, sys, math, json, subprocess, importlib.util
import numpy as np, cv2
import cairocffi as cairo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit04 as K
from kit04 import B, W, H, FPS, TAU, new, blurred, clamp, ease, eout, lerp, mixc, INK, DIM, ACC, RED, BLACK, figure, shadow, dance_pose, STAND

ROOT = K.ROOT
_s = importlib.util.spec_from_file_location("ep04data", os.path.join(ROOT, "episodes", "ep04_dancing_plague_drawn.py")); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
TM = json.load(open(os.path.join(ROOT, "episodes", "ep04_timing.json"))); TIMES = TM["times"]; VOICE_DUR = TM["dur"]
VOICE = os.path.join(ROOT, "audio", "ep04_voice.mp3"); MUSIC = os.path.join(ROOT, "audio", "bed_cello.mp3")
TAIL = 7.3; DUR = round(VOICE_DUR + TAIL, 2); LAST = TIMES[-1][1]
SH = []; _i = 0
for name, ss in D.SHOTS:
    SH.append(dict(name=name, a=TIMES[_i][0] if _i else 0.0, st=[TIMES[_i + k][0] for k in range(len(ss))], en=[TIMES[_i + k][1] for k in range(len(ss))])); _i += len(ss)
CUTS = [s["a"] for s in SH]


def letter(shot, top, items):
    """Lettering for a shot. Times are (sentence index, fraction through that sentence); text too wide for the safe
    area (x 180 to 1920 at 4K) is set smaller until it fits."""
    out = []
    for it in items:
        if it[0] == "gap": out.append(it); continue
        kind, text, size, col, when = it
        fk = dict(label="mono", big="big", it="it")[kind]
        while True:
            f = B.font(fk, size); wd = (sum(f.getlength(ch) + size * 0.34 for ch in text) if kind == "label" else f.getlength(text, features=B.FEAT))
            if wd <= 1700 or size < 40: break
            size = int(size * 0.95)
        if when is None: at = -1
        else:
            k, fr = when; at = shot["st"][k] + (shot["en"][k] - shot["st"][k]) * fr - shot["a"]
        out.append((kind, text, size, col, at))
    return B.Lettering(top, out)

_HD = None
def header(ctx):
    global _HD
    if _HD is None: _HD = B.text_surface("HYSTORI MISTORY   \u00b7   CASE FILE No. 04", "mono", 42, DIM, track=11)
    x = (W - _HD["w"]) / 2; y = 590 - _HD["pad"]
    ctx.set_source_surface(_HD["sh"], x, y + 4); ctx.paint_with_alpha(0.8); ctx.set_source_surface(_HD["s"], x, y); ctx.paint_with_alpha(0.9)

def cam(ctx, z, fx, fy, dx=0.0, dy=0.0):
    ctx.translate(fx + dx, fy + dy); ctx.scale(z, z); ctx.translate(-fx, -fy)

def scrim(ctx, top=0.62, y1=1900):
    if top <= 0: return
    """A soft darkening behind the lettering at the top of the frame."""
    g = cairo.LinearGradient(0, 0, 0, y1); g.add_color_stop_rgba(0, 0.03, 0.008, 0.008, top); g.add_color_stop_rgba(0.6, 0.03, 0.008, 0.008, top * 0.55); g.add_color_stop_rgba(1, 0.03, 0.008, 0.008, 0)
    ctx.set_source(g); ctx.rectangle(0, 0, W, y1); ctx.fill()


# ---------------------------------------------------------------- the square, in four lights
PAL = dict(
    dusk=dict(sky="dusk", sun=(760, 2180, 150, (1.0, 0.80, 0.42)), cath=(0.42, 0.10, 0.05), glow=(1.0, 0.72, 0.34, 0.9), far=(0.24, 0.055, 0.035), near=(0.11, 0.03, 0.022),
              lit=(1.0, 0.75, 0.35, 0.9), litp=0.25, g0=(0.42, 0.12, 0.05), g1=(0.06, 0.02, 0.015), gl=(1.0, 0.7, 0.35, 0.5), haze=(240, 120, 50), fig0=(0.16, 0.04, 0.03)),
    day=dict(sky="day", sun=(1500, 1500, 120, (1.0, 0.93, 0.70)), cath=(0.62, 0.30, 0.14), glow=None, far=(0.44, 0.17, 0.08), near=(0.20, 0.07, 0.04),
             lit=(0.0, 0.0, 0.0, 0.5), litp=0, g0=(0.72, 0.38, 0.16), g1=(0.20, 0.08, 0.04), gl=(1.0, 0.85, 0.6, 0.45), haze=(255, 190, 120), fig0=(0.26, 0.09, 0.05)),
    night=dict(sky="night", sun=(1740, 1780, 70, (0.93, 0.90, 0.80)), cath=(0.15, 0.075, 0.12), glow=(1.0, 0.66, 0.30, 0.75), far=(0.060, 0.028, 0.045), near=(0.030, 0.014, 0.022),
               lit=(1.0, 0.70, 0.30, 0.95), litp=0.55, g0=(0.16, 0.05, 0.04), g1=(0.03, 0.012, 0.014), gl=(1.0, 0.6, 0.3, 0.25), haze=(90, 50, 70), fig0=(0.05, 0.02, 0.02)),
    dawn=dict(sky="dawn", sun=(1380, 2330, 110, (1.0, 0.90, 0.72)), cath=(0.50, 0.38, 0.42), glow=None, far=(0.36, 0.25, 0.29), near=(0.19, 0.12, 0.14),
              lit=(0.0, 0.0, 0.0, 0.4), litp=0, g0=(0.66, 0.50, 0.44), g1=(0.17, 0.11, 0.12), gl=(1.0, 0.9, 0.8, 0.4), haze=(250, 220, 200), fig0=(0.3, 0.2, 0.2)),
)
HZ = 2450
_sq = {}
def square(kind):
    """The shared set: sky, haze, cathedral, two rows of houses, the cobbled square. Built once per light."""
    if kind in _sq: return _sq[kind]
    p = PAL[kind]; d = dict(p=p)
    d["sky"] = K.make_sky(p["sky"], HZ + 30, p["sun"], stars=(260 if kind == "night" else 0))
    d["haze"] = K.make_haze(7, p["haze"], 0.45)
    cs, cc = new(1500, 2100); K.cathedral(cc, 80, 2060, 1.0, p["cath"], p["glow"]); d["cath"] = cs
    def town(seed, col, wmin, wmax, hmin, hmax, gaps, lit):
        s, c = new(int(W * 1.6), 1300); r = np.random.default_rng(seed); x = -r.uniform(0, 120)
        while x < W * 1.6:
            w = r.uniform(wmin, wmax); wall = r.uniform(hmin, hmax)
            K.house(c, x, 1240, w, wall, w * r.uniform(0.62, 0.95), col, r, None, (None, p["lit"], p["litp"]) if (lit and p["lit"]) else None)
            x += w * (1.0 + (r.uniform(0, gaps) if gaps else -r.uniform(0.0, 0.05)))
        c.set_source_rgb(*col); c.rectangle(0, 1238, W * 1.6, 70); c.fill()
        return s
    d["far"] = town(5, p["far"], 150, 260, 140, 260, 0, False); d["near"] = town(9, p["near"], 200, 340, 200, 360, 2.2, True)
    d["ground"] = K.cobbles(HZ + 30, p["g0"], p["g1"], light=p["gl"])
    _sq[kind] = d; return d

def draw_square(ctx, kind, t, pan=0.0, cath=(120, 0.68), towns=True):
    d = square(kind)
    ctx.set_source_surface(d["sky"], 0, 0); ctx.paint()
    ctx.set_source_surface(d["haze"], -700 + t * 12, HZ - 1250); ctx.paint_with_alpha(0.8)
    cx, cs = cath
    ctx.save(); ctx.translate(cx - 80 * cs + pan * 0.25, HZ + 10 - 2060 * cs); ctx.scale(cs, cs); ctx.set_source_surface(d["cath"], 0, 0); ctx.paint(); ctx.restore()
    if towns:
        ctx.set_source_surface(d["far"], -260 + pan * 0.45, HZ + 10 - 1240); ctx.paint()
        ctx.set_source_surface(d["near"], -560 + pan * 0.8, HZ + 40 - 1240); ctx.paint()
    ctx.set_source_surface(d["ground"], -300 + pan, HZ + 30); ctx.paint()

def birds(ctx, t, n=7, cx=900, cy=1500, col=(0.06, 0.02, 0.02)):
    r = np.random.default_rng(3); ctx.set_source_rgb(*col); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        ph, rad, sp, sz = r.uniform(0, TAU), r.uniform(120, 520), r.uniform(0.25, 0.5), r.uniform(18, 34)
        x = cx + math.cos(t * sp + ph) * rad * 1.4; y = cy + math.sin(t * sp * 1.3 + ph) * rad * 0.45 + i * 30
        fl = math.sin(t * 7 + ph) * 0.5
        ctx.move_to(x - sz, y - sz * fl); ctx.curve_to(x - sz * 0.5, y - sz * (0.5 + fl * 0.3), x - sz * 0.2, y, x, y)
        ctx.curve_to(x + sz * 0.2, y, x + sz * 0.5, y - sz * (0.5 + fl * 0.3), x + sz, y - sz * fl); ctx.stroke()


class Sq:
    """A shot on the square. cam0/cam1: (zoom, focus x, focus y); crowd: a K.Crowd or None; extra(ctx, t, u) draws on top."""
    def __init__(self, shot, kind, cam0, cam1, letter_, crowd=None, extra=None, pan=(0, 0), embers=None, scrim_=0.5, cath=(120, 0.68), pre=None, pop=None, sh=(0.30, 1.3), dy=0):
        self.kind, self.c0, self.c1, self.letter, self.crowd, self.extra, self.pan, self.em, self.scr, self.cath, self.pre, self.pop, self.sh = kind, cam0, cam1, letter_, crowd, extra, pan, embers, scrim_, cath, pre, pop, sh
        self.dy = dy; square(kind)
    def draw(self, ctx, t, u):
        k = ease(u); z = lerp(self.c0[0], self.c1[0], k); fx = lerp(self.c0[1], self.c1[1], k); fy = lerp(self.c0[2], self.c1[2], k)
        ctx.save(); cam(ctx, z, fx, fy, W / 2 - fx, self.dy)
        draw_square(ctx, self.kind, t, lerp(self.pan[0], self.pan[1], k), self.cath)
        if self.pre: self.pre(ctx, t, u)
        if self.crowd: self.crowd.draw(ctx, t, pop=self.pop, sh_alpha=self.sh[0], sh_len=self.sh[1], sun_x=PAL[self.kind]["sun"][0])
        if self.extra: self.extra(ctx, t, u)
        ctx.restore()
        if self.em: self.em.draw(ctx, t)
        scrim(ctx, self.scr); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- the narrow street
class Street:
    def __init__(self, shot, letter_, close=False):
        self.letter = letter_; self.close = close; r = np.random.default_rng(21)
        self.sky = K.make_sky("day", 2700, (1080, 2050, 150, (1.0, 0.92, 0.66)))
        self.haze = K.make_haze(31, (255, 200, 130), 0.5)
        cs, cc = new(1500, 2100); K.cathedral(cc, 80, 2060, 1.0, (0.66, 0.34, 0.16)); self.cath = cs
        # the far end of the street, then the houses that wall it in, each row nearer and darker
        self.rows = []
        for i, (col, sc, frame) in enumerate((((0.50, 0.21, 0.10), 0.42, None), ((0.33, 0.12, 0.06), 0.62, (0.50, 0.22, 0.10, 0.8)), ((0.16, 0.05, 0.03), 1.0, (0.33, 0.12, 0.06, 0.9)))):
            s, c = new(W, H)
            for side in (-1, 1):
                w = 900 * sc + 140; x = (W / 2 - 360 * sc - w) if side < 0 else (W / 2 + 360 * sc)
                base = 2700 + 600 * sc ** 1.6
                K.house(c, x, base, w, 1500 * sc + 200, 620 * sc, col, r, frame, (None, (0.05, 0.02, 0.02, 0.85), 0.0) if frame else None, jetty=int(46 * sc))
                c.set_source_rgb(*col); c.rectangle(x - 400 if side < 0 else x, base - 4, w + 400, H); c.fill()
                if side < 0: c.rectangle(-10, base - (1500 * sc + 200), x + 10, H); c.fill()
                else: c.rectangle(x + w - 4, base - (1500 * sc + 200), W, H); c.fill()
            self.rows.append((s, sc))
        g, c = new(W, 1400)
        gr = cairo.LinearGradient(0, 0, 0, 1400); gr.add_color_stop_rgb(0, 0.86, 0.50, 0.22); gr.add_color_stop_rgb(1, 0.20, 0.07, 0.035); c.set_source(gr); c.paint()
        y = 4.0
        while y < 1400:
            p = y / 1400; gap = 8 + 110 * p ** 1.3; c.set_source_rgba(0.1, 0.03, 0.02, 0.10 + 0.25 * p); c.set_line_width(1.5 + 4 * p); c.move_to(0, y); c.line_to(W, y); c.stroke()
            x = -r.uniform(0, gap * 2)
            while x < W: c.move_to(x, y); c.line_to(W / 2 + (x - W / 2) * (y + gap + 90) / (y + 90), y + gap); c.stroke(); x += gap * 2.1 * r.uniform(0.85, 1.15)
            y += gap
        self.ground = g; self.dust = K.Embers(70, 5, (1.0, 0.86, 0.6), 1500, 3800, (1.5, 5))
    def draw(self, ctx, t, u):
        k = ease(u); ctx.save()
        if self.close: cam(ctx, lerp(5.2, 5.6, k), 1080, 3120, 0, -420)
        else: cam(ctx, lerp(1.0, 1.10, k), 1080, 2700)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.haze, -600 + t * 10, 1500); ctx.paint_with_alpha(0.7)
        ctx.save(); ctx.translate(960, 2700 - 2060 * 0.46); ctx.scale(0.46, 0.46); ctx.set_source_surface(self.cath, 0, 0); ctx.paint(); ctx.restore()
        ctx.set_source_surface(self.ground, 0, 2690); ctx.paint()
        for s, sc in self.rows:
            ctx.set_source_surface(s, 0, 0); ctx.paint()
        fy = 3120; pose = dance_pose(t + 3, 11, 0.9)
        K.soft_shadows(ctx, [(1080, fy, 640, pose, True, 0)], 0.5, 1.4)
        figure(ctx, 1080, fy, 640, pose, True, (0.09, 0.028, 0.02) if self.close else (0.05, 0.016, 0.012))
        ctx.restore()
        self.dust.draw(ctx, t, 0.6)
        scrim(ctx, 0.58); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- four to six days: the sun and moon go round her
class Days:
    def __init__(self, shot, letter_):
        self.letter = letter_; self.shot = shot; self.nums = [B.text_surface(f"DAY {n}", "big", 250, ACC) for n in range(1, 7)]
        self.stars = K.make_sky("night", 2900, None, 300, 4)
    def draw(self, ctx, t, u):
        ph = clamp(u) * 5.5; day = 0.5 + 0.5 * math.cos(ph * TAU); n = min(5, int(ph + 0.5))      # day brightness; which day
        top = mixc((0.02, 0.016, 0.04), (0.42, 0.13, 0.06), day); bot = mixc((0.20, 0.06, 0.05), (1.0, 0.72, 0.34), day)
        g = cairo.LinearGradient(0, 0, 0, 2900); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot); ctx.set_source(g); ctx.paint()
        ctx.set_source_surface(self.stars, 0, 0); ctx.set_operator(cairo.OPERATOR_ADD); ctx.paint_with_alpha(0.0 + 0.9 * (1 - day)); ctx.set_operator(cairo.OPERATOR_OVER)
        cx, cy, R = 1080, 2900, 1150
        for body, off, col, rad in (("sun", 0.0, (1.0, 0.86, 0.50), 120), ("moon", 0.5, (0.92, 0.90, 0.84), 90)):
            a = (ph + off) * TAU + math.pi / 2; x = cx + math.cos(a) * R * 0.86; y = cy - math.sin(a) * R
            if y < 2800:
                gg = cairo.RadialGradient(x, y, rad * 0.5, x, y, rad * 5); gg.add_color_stop_rgba(0, *col, 0.45); gg.add_color_stop_rgba(1, *col, 0)
                ctx.set_source(gg); ctx.arc(x, y, rad * 5, 0, TAU); ctx.fill(); ctx.set_source_rgb(*col); ctx.arc(x, y, rad, 0, TAU); ctx.fill()
        ctx.set_source_rgb(0.045, 0.016, 0.014); ctx.move_to(-10, 2905); ctx.curve_to(600, 2860, 1500, 2860, W + 10, 2905); ctx.line_to(W + 10, H); ctx.line_to(-10, H); ctx.close_path(); ctx.fill()
        tired = 0.55 * clamp(u * 1.2) ** 1.5; fall = clamp((t - (self.shot["st"][0] - self.shot["a"]) - 1.1) / 0.5) - clamp((t - (self.shot["st"][0] - self.shot["a"]) - 2.2) / 0.6)
        pose = dance_pose(t, 11, 1.0 - 0.35 * tired, tired)
        ctx.save(); ctx.translate(1080, 2880); ctx.rotate(fall * 0.9); ctx.translate(-1080, -2880)
        figure(ctx, 1080, 2880, 760 * (1 - 0.12 * fall), pose, True, (0.045, 0.016, 0.014)); ctx.restore()
        scrim(ctx, 0.35); self.letter.draw(ctx, t)
        k = eout((t - (self.shot["st"][1] - self.shot["a"]) + 3.2) / 0.5)
        if k > 0:
            ts = self.nums[n]; ctx.set_source_surface(ts["sh"], (W - ts["w"]) / 2, 880 - ts["pad"] + 26); ctx.paint_with_alpha(k); ctx.set_source_surface(ts["s"], (W - ts["w"]) / 2, 880 - ts["pad"] + 20); ctx.paint_with_alpha(k)


# ---------------------------------------------------------------- graphic shots on an ember ground
class Graphic:
    def __init__(self, shot, letter_, extra=None, kind="dark", seed=3):
        self.letter, self.extra = letter_, extra; self.bg = K.make_sky(kind, H, None); self.em = K.Embers(150, seed, (1.0, 0.55, 0.18), 600, 3900, (2, 7), 1.6)
        g, c = new(W, H); gr = cairo.RadialGradient(W / 2, 3500, 100, W / 2, 3500, 2300); gr.add_color_stop_rgba(0, 1.0, 0.45, 0.12, 0.55); gr.add_color_stop_rgba(1, 1.0, 0.3, 0.05, 0); c.set_source(gr); c.paint(); self.glow = g
    def draw(self, ctx, t, u):
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint(); ctx.set_source_surface(self.glow, 0, 0); ctx.paint_with_alpha(0.8 + 0.2 * math.sin(t * 1.3))
        if self.extra: self.extra(ctx, t, u)
        self.em.draw(ctx, t); self.letter.draw(ctx, t)

class Count:
    """A number counting up, drawn at 4K."""
    def __init__(self, a, b, size, col, y, t0, dur):
        self.a, self.b, self.y, self.t0, self.dur = a, b, y, t0, dur; self.cache = {}; self.size, self.col = size, col
    def draw(self, ctx, t):
        k = eout((t - self.t0) / self.dur); n = int(round(lerp(self.a, self.b, k)))
        if t < self.t0: return
        if n not in self.cache:
            if len(self.cache) > 40: self.cache.clear()
            self.cache[n] = B.text_surface(str(n), "big", self.size, self.col)
        ts = self.cache[n]; a = eout((t - self.t0) / 0.3)
        ctx.set_source_surface(ts["sh"], (W - ts["w"]) / 2, self.y - ts["pad"] + 26); ctx.paint_with_alpha(a); ctx.set_source_surface(ts["s"], (W - ts["w"]) / 2, self.y - ts["pad"] + 20); ctx.paint_with_alpha(a)


# ---------------------------------------------------------------- the physicians: a flask of blood by candlelight
class Flask:
    def __init__(self, shot, letter_):
        self.letter = letter_; self.shot = shot; s, c = new(W, H)
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.03, 0.012, 0.012); g.add_color_stop_rgb(1, 0.075, 0.03, 0.02); c.set_source(g); c.paint()
        # a leaded window behind
        wx, wy, ww, wh = 560, 1500, 1040, 1500
        def arch():
            c.move_to(wx, wy + wh); c.line_to(wx, wy + ww * 0.5); c.arc(wx + ww / 2, wy + ww * 0.5, ww / 2, math.pi, TAU); c.line_to(wx + ww, wy + wh); c.close_path()
        arch(); g = cairo.LinearGradient(0, wy, 0, wy + wh); g.add_color_stop_rgb(0, 0.30, 0.10, 0.06); g.add_color_stop_rgb(1, 0.62, 0.25, 0.09); c.set_source(g); c.fill()
        c.save(); arch(); c.clip(); c.set_source_rgba(0.03, 0.012, 0.012, 0.95); c.set_line_width(7)
        for k in range(-14, 26):
            c.move_to(wx + k * 86, wy); c.line_to(wx + k * 86 + wh * 0.6, wy + wh); c.move_to(wx + k * 86, wy); c.line_to(wx + k * 86 - wh * 0.6, wy + wh)
        c.stroke(); c.set_line_width(26); c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.stroke(); c.restore()
        c.set_source_rgb(0.03, 0.012, 0.012); c.set_line_width(46); arch(); c.stroke()
        # the table
        g = cairo.LinearGradient(0, 2960, 0, H); g.add_color_stop_rgb(0, 0.20, 0.085, 0.045); g.add_color_stop_rgb(0.08, 0.10, 0.04, 0.025); g.add_color_stop_rgb(1, 0.03, 0.012, 0.01)
        c.set_source(g); c.rectangle(0, 2960, W, H - 2960); c.fill(); c.set_source_rgba(1.0, 0.7, 0.4, 0.35); c.rectangle(0, 2960, W, 5); c.fill()
        # a closed book, and a stand of small jars
        c.set_source_rgb(0.035, 0.014, 0.012); c.rectangle(1380, 2860, 560, 104); c.fill(); c.rectangle(1420, 2770, 500, 92); c.fill()
        c.set_source_rgba(1.0, 0.7, 0.4, 0.4); c.rectangle(1380, 2860, 560, 4); c.fill(); c.rectangle(1420, 2770, 500, 4); c.fill()
        for k in range(4):
            c.set_source_rgba(1.0, 0.7, 0.4, 0.25); c.rectangle(1420 + 30 + k * 6, 2786 + k * 18, 440, 3); c.fill()
        self.bg = s; self.em = K.Embers(40, 8, (1.0, 0.8, 0.5), 1400, 3000, (1.5, 4), 0.6)
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.0, 1.08, ease(u)), 900, 2700)
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint()
        fl = 0.9 + 0.07 * math.sin(t * 9.3) + 0.04 * math.sin(t * 15.1)
        # the candle and its light
        cx, cy = 420, 2960
        ctx.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(cx, cy - 560, 20, cx, cy - 560, 1500)
        g.add_color_stop_rgba(0, 1.0, 0.72, 0.36, 0.60 * fl); g.add_color_stop_rgba(0.35, 1.0, 0.5, 0.2, 0.17 * fl); g.add_color_stop_rgba(1, 1, 0.4, 0.1, 0); ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_source_rgb(0.05, 0.02, 0.014); ctx.rectangle(cx - 130, cy - 40, 260, 44); ctx.fill(); ctx.rectangle(cx - 30, cy - 120, 60, 84); ctx.fill()
        g = cairo.LinearGradient(cx - 46, 0, cx + 46, 0); g.add_color_stop_rgb(0, 0.42, 0.24, 0.12); g.add_color_stop_rgb(0.6, 0.92, 0.74, 0.50); g.add_color_stop_rgb(1, 0.55, 0.32, 0.16)
        ctx.set_source(g); ctx.rectangle(cx - 46, cy - 470, 92, 356); ctx.fill()
        sw = 10 * math.sin(t * 6.1) + 5 * math.sin(t * 11.3)
        ctx.set_source_rgba(1.0, 0.80, 0.36, 1); ctx.move_to(cx - 30, cy - 480); ctx.curve_to(cx - 44, cy - 560, cx - 6 + sw, cy - 640, cx + sw, cy - 700); ctx.curve_to(cx + 10 + sw, cy - 640, cx + 44, cy - 560, cx + 30, cy - 480); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(1.0, 0.97, 0.86, 1); ctx.move_to(cx - 14, cy - 484); ctx.curve_to(cx - 20, cy - 530, cx + sw * 0.5, cy - 580, cx + sw * 0.6, cy - 610); ctx.curve_to(cx + 6 + sw * 0.5, cy - 580, cx + 20, cy - 530, cx + 14, cy - 484); ctx.close_path(); ctx.fill()
        # the flask: glass, the blood inside it warm and moving
        fx, fy, R = 1000, 2620, 330
        heat = ease((t - (self.shot["st"][1] - self.shot["a"])) / 1.0)
        def glass():
            ctx.new_path(); ctx.move_to(fx - 78, fy - R - 420); ctx.line_to(fx - 78, fy - R * 0.86); ctx.arc_negative(fx, fy, R, -math.pi / 2 - 0.24, -math.pi / 2 + 0.24 - TAU * 0 + 0.0001 - TAU + TAU) if False else None
            ctx.new_path(); ctx.arc(fx, fy, R, -math.pi / 2 + 0.24, -math.pi / 2 - 0.24 + TAU); ctx.line_to(fx - 78, fy - R - 290); ctx.curve_to(fx - 82, fy - R - 380, fx - 130, fy - R - 410, fx - 165, fy - R - 430)
            ctx.line_to(fx + 165, fy - R - 430); ctx.curve_to(fx + 130, fy - R - 410, fx + 82, fy - R - 380, fx + 78, fy - R - 290); ctx.close_path()
        glass(); ctx.set_source_rgba(0.9, 0.6, 0.4, 0.10); ctx.fill()
        ctx.save(); glass(); ctx.clip()
        lvl = fy - R * 0.25
        ctx.move_to(fx - R - 10, H)
        for k in range(0, 41):
            x = fx - R - 10 + k * (2 * R + 20) / 40; ctx.line_to(x, lvl + 9 * math.sin(k * 0.6 + t * 3.1) + 4 * math.sin(k * 1.3 - t * 2.3))
        ctx.line_to(fx + R + 10, H); ctx.close_path()
        g = cairo.LinearGradient(0, lvl, 0, fy + R); g.add_color_stop_rgb(0, 0.80, 0.10, 0.06); g.add_color_stop_rgb(1, 0.36, 0.02, 0.02); ctx.set_source(g); ctx.fill()
        r = np.random.default_rng(4)
        for i in range(5):                    # it simmers as the diagnosis is spoken
            bx = fx + r.uniform(-0.8, 0.8) * R; sp = r.uniform(0.5, 1.2); k = (r.uniform(0, 1) + t * sp * 0.6) % 1.0
            by = fy + R * 0.85 - k * (fy + R * 0.85 - lvl); ctx.set_source_rgba(1.0, 0.55, 0.4, 0.5 * math.sin(k * math.pi)); ctx.arc(bx + 12 * math.sin(t * 3 + i), by, r.uniform(6, 20), 0, TAU); ctx.fill()
        ctx.restore()
        glass(); ctx.set_source_rgba(1.0, 0.82, 0.6, 0.55); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(1.0, 0.92, 0.8, 0.5); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.arc(fx, fy, R - 46, math.pi * 1.08, math.pi * 1.36); ctx.stroke()
        ctx.set_source_rgba(1.0, 0.82, 0.6, 0.7); ctx.set_line_width(12); ctx.move_to(fx - 172, fy - R - 430); ctx.line_to(fx + 172, fy - R - 430); ctx.stroke()
        ctx.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(fx, fy + 60, 40, fx, fy + 60, 900); g.add_color_stop_rgba(0, 1.0, 0.16, 0.08, 0.14 * heat); g.add_color_stop_rgba(1, 1, 0.1, 0.05, 0); ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.set_source_rgb(0.05, 0.02, 0.014); ctx.save(); ctx.translate(fx, 2938); ctx.scale(1, 0.17); ctx.arc(0, 0, 250, 0, TAU); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(1.0, 0.7, 0.4, 0.45); ctx.set_line_width(5); ctx.save(); ctx.translate(fx, 2932); ctx.scale(1, 0.17); ctx.arc(0, 0, 236, math.pi, TAU); ctx.restore(); ctx.stroke()
        ctx.restore(); self.em.draw(ctx, t, 0.5)
        scrim(ctx, 0.5); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- the stage, empty and then with the hired band
class Stage:
    def __init__(self, shot, letter_, band=False):
        self.letter, self.band = letter_, band; r = np.random.default_rng(15)
        self.sky = K.make_sky("dusk", 2700, (1640, 2240, 150, (1.0, 0.80, 0.42))); self.haze = K.make_haze(17, (240, 120, 50), 0.5)
        s, c = new(W + 400, H)
        K.house(c, 80, 2560, 2000, 1250, 760, (0.20, 0.055, 0.035), r, (0.40, 0.14, 0.07, 0.9), ("low", (0.96, 0.58, 0.24, 0.62), 0.45), jetty=40)      # the guildhall
        c.set_source_rgb(0.20, 0.055, 0.035); c.rectangle(-10, 2550, W + 420, H); c.fill()
        self.hall = s
        s, c = new(W + 400, H); col = (0.05, 0.018, 0.014)
        y0 = 2860; c.set_source_rgb(0.075, 0.026, 0.02); c.rectangle(40, y0 + 80, W + 320, 1000); c.fill()                # the boarded front
        c.set_source_rgba(0, 0, 0, 0.4); c.set_line_width(5)
        for k in range(64): c.move_to(40 + k * 40, y0 + 90); c.line_to(40 + k * 40, y0 + 1080)
        c.stroke(); c.set_source_rgb(*col); c.rectangle(40, y0, W + 320, 90); c.fill()                                    # the platform
        c.set_source_rgba(1.0, 0.66, 0.30, 0.75); c.rectangle(40, y0, W + 320, 6); c.fill()
        self.stage = s; self.y0 = y0; self.em = K.Embers(70, 12, (1.0, 0.62, 0.22), 1500, 3800)
    def draw(self, ctx, t, u):
        k = ease(u); ctx.save()
        if self.band: cam(ctx, lerp(1.30, 1.38, k), 1080, 2700, 0, 60)
        else: cam(ctx, lerp(1.0, 1.07, k), 1080, 2700)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.haze, -500 - t * 12, 1500); ctx.paint_with_alpha(0.7)
        ctx.set_source_surface(self.hall, -200 + (20 * k if self.band else 0), 0); ctx.paint()
        ctx.set_source_surface(self.stage, -200, 0); ctx.paint()
        y0 = self.y0
        if self.band:
            for i, (x, prop, wom, hat, seed) in enumerate(((560, "pipe", False, 2, 31), (1080, "fiddle", False, 1, 32), (1600, "drum", False, 0, 33))):
                p = dict(STAND); b = math.sin(t * TAU * 1.6 + i)
                p.update(bounce=abs(b) * 0.012, lean=0.05 * math.sin(t * 1.6 + i), sway=0.01 * b, thL=0.17, thR=-0.17)
                if prop == "pipe": p.update(shL=-0.25, elL=2.45 + 0.05 * b, shR=0.25, elR=-2.25 - 0.05 * b, head=0.0)
                elif prop == "fiddle": p.update(shL=-1.0, elL=-1.5, shR=0.45 + 0.2 * math.sin(t * TAU * 1.6), elR=-2.5 + 0.3 * math.sin(t * TAU * 1.6 + 1), head=-0.25)
                else: p.update(shL=-0.35 - 0.3 * max(0, b), elL=-0.9 - 0.5 * max(0, b), shR=0.35 + 0.3 * max(0, -b), elR=0.9 + 0.5 * max(0, -b))
                figure(ctx, x, y0 + 4, 760, p, wom, (0.05, 0.018, 0.014), hat, prop)
        ctx.restore(); self.em.draw(ctx, t)
        scrim(ctx, 0.85, 2100); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- the instruments, put down
class Silence:
    def __init__(self, shot, letter_):
        self.letter = letter_; self.sky = K.make_sky("dark", H, None)
        s, c = new(W, H + 460); r = np.random.default_rng(6)
        g = cairo.LinearGradient(0, 2300, 0, H); g.add_color_stop_rgb(0, 0.30, 0.09, 0.045); g.add_color_stop_rgb(1, 0.05, 0.018, 0.014); c.set_source(g); c.rectangle(0, 2300, W, H); c.fill()
        y = 2306.0
        while y < H + 460:
            p = (y - 2300) / (H - 2300); gap = 14 + 150 * p ** 1.2; c.set_source_rgba(0, 0, 0, 0.18 + 0.3 * p); c.set_line_width(2 + 5 * p); c.move_to(0, y); c.line_to(W, y); c.stroke()
            x = -r.uniform(0, gap * 2)
            while x < W: c.move_to(x, y); c.line_to(x, y + gap); c.stroke(); x += gap * 2.1 * r.uniform(0.85, 1.15)
            y += gap
        col = (0.04, 0.015, 0.012); rim = (1.0, 0.62, 0.28)
        # a drum on its side
        c.save(); c.translate(700, 3120); c.rotate(-0.12)
        c.set_source_rgba(0, 0, 0, 0.45); c.save(); c.scale(1, 0.22); c.arc(40, 1350, 470, 0, TAU); c.restore(); c.fill()
        c.set_source_rgb(*col); c.rectangle(-330, -230, 660, 460); c.fill()
        for x in (-330, 330): c.save(); c.translate(x, 0); c.scale(0.36, 1); c.arc(0, 0, 230, 0, TAU); c.restore(); c.fill()
        c.save(); c.translate(330, 0); c.scale(0.36, 1); c.set_source_rgb(0.34, 0.13, 0.07); c.arc(0, 0, 208, 0, TAU); c.fill(); c.restore()
        c.set_source_rgba(*rim, 0.55); c.set_line_width(5)
        for k in range(7): c.move_to(-330 + k * 110, -226 if k % 2 else 226); c.line_to(-330 + (k + 1) * 110 - 110 * 0, 226 if k % 2 else -226)
        c.stroke(); c.set_source_rgba(*rim, 0.7); c.set_line_width(6); c.move_to(-330, -230); c.line_to(330, -230); c.stroke(); c.restore()
        for (x0, y0, x1, y1) in ((1040, 3420, 1560, 3350), (1100, 3520, 1600, 3500)):                                       # drumsticks
            c.set_source_rgb(*col); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke(); c.arc(x1, y1, 24, 0, TAU); c.fill()
            c.set_source_rgba(*rim, 0.5); c.set_line_width(4); c.move_to(x0, y0 - 9); c.line_to(x1, y1 - 9); c.stroke()
        # a fiddle and its bow
        c.save(); c.translate(1280, 2870); c.rotate(0.5)
        c.set_source_rgba(0, 0, 0, 0.4); c.save(); c.translate(30, 40); c.scale(1.1, 0.5); c.arc(0, 0, 330, 0, TAU); c.restore(); c.fill()
        c.set_source_rgb(*col)
        for (cx, rx, ry) in ((-40, 270, 165),): c.save(); c.translate(cx, 0); c.scale(rx, ry); c.arc(0, 0, 1, 0, TAU); c.restore(); c.fill()
        c.rectangle(250, -26, 330, 52); c.fill(); c.rectangle(560, -44, 90, 88); c.fill()
        c.set_source_rgba(*rim, 0.6); c.set_line_width(4)
        for dy in (-12, -4, 4, 12): c.move_to(-240, dy); c.line_to(560, dy * 0.6)
        c.stroke(); c.set_line_width(5); c.save(); c.translate(-40, 0); c.scale(270, 165); c.arc(0, 0, 1, math.pi * 1.1, math.pi * 1.6); c.restore(); c.stroke(); c.restore()
        c.set_source_rgb(*col); c.set_line_width(14); c.move_to(800, 2740); c.line_to(1740, 3060); c.stroke(); c.set_source_rgba(*rim, 0.5); c.set_line_width(3); c.move_to(800, 2732); c.line_to(1740, 3052); c.stroke()
        # a pipe
        c.set_source_rgb(*col); c.set_line_width(34); c.move_to(240, 3560); c.line_to(900, 3640); c.stroke(); c.set_source_rgba(*rim, 0.5); c.set_line_width(4); c.move_to(240, 3546); c.line_to(900, 3626); c.stroke()
        c.set_source_rgba(*rim, 0.55)
        for k in range(6): c.arc(380 + k * 84, 3566 + k * 10.2, 9, 0, TAU); c.fill()
        self.fg = s; self.dust = K.Embers(90, 19, (1.0, 0.75, 0.5), 1800, 3800, (1.5, 5), 0.5)
        g, c = new(W, H); gr = cairo.RadialGradient(1080, 1850, 60, 1080, 1850, 1900); gr.add_color_stop_rgba(0, 1.0, 0.5, 0.16, 0.6); gr.add_color_stop_rgba(1, 1, 0.3, 0.05, 0); c.set_source(gr); c.paint(); self.glow = g
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.08, 1.0, ease(u)), 1080, 2650)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.glow, 0, 0); ctx.paint()
        ctx.set_source_surface(self.fg, 0, -450); ctx.paint(); ctx.restore()
        self.dust.draw(ctx, t, 0.7); scrim(ctx, 0.4); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- the road to Saverne
class Wagon:
    def __init__(self, shot, letter_):
        self.letter = letter_; self.sky = K.make_sky("dusk", 2450, (1500, 2130, 140, (1.0, 0.80, 0.42))); self.haze = K.make_haze(23, (240, 130, 60), 0.5)
        def hills(seed, base, amp, col, chapel=None):
            s, c = new(int(W * 1.5), H); r = np.random.default_rng(seed); ph = r.uniform(0, TAU, 4); xs = np.arange(0, W * 1.5 + 21, 20)
            ys = base - amp * (0.5 * np.sin(xs * 0.0016 + ph[0]) + 0.3 * np.sin(xs * 0.0037 + ph[1]) + 0.12 * np.sin(xs * 0.009 + ph[2]))
            c.move_to(0, H)
            for x, y in zip(xs, ys): c.line_to(float(x), float(y))
            c.line_to(W * 1.5, H); c.close_path(); c.set_source_rgb(*col); c.fill()
            for _ in range(46 if amp < 300 else 0):                                                     # trees along the ridge
                i = int(r.integers(0, len(xs))); x, y = float(xs[i]), float(ys[i]); hh = r.uniform(40, 110)
                c.move_to(x - hh * 0.3, y + 6); c.line_to(x, y - hh); c.line_to(x + hh * 0.3, y + 6); c.fill()
            if chapel:
                i = int(chapel / 20); x, y = float(xs[i]), float(ys[i]) + 8
                c.rectangle(x - 70, y - 120, 150, 126); c.fill(); c.move_to(x - 84, y - 118); c.line_to(x + 5, y - 200); c.line_to(x + 94, y - 118); c.fill()
                c.rectangle(x - 96, y - 250, 56, 256); c.fill(); c.move_to(x - 104, y - 248); c.line_to(x - 68, y - 350); c.line_to(x - 32, y - 248); c.fill()
                c.set_line_width(8); c.move_to(x - 68, y - 350); c.line_to(x - 68, y - 410); c.move_to(x - 90, y - 386); c.line_to(x - 46, y - 386); c.stroke()
                c.set_source_rgba(1.0, 0.75, 0.36, 0.95); c.rectangle(x + 10, y - 86, 26, 50); c.fill()
            return s
        self.h = [(hills(1, 2560, 420, (0.46, 0.12, 0.05), chapel=1960), 0.15), (hills(2, 2760, 260, (0.27, 0.065, 0.035)), 0.35), (hills(3, 3000, 150, (0.13, 0.035, 0.022)), 0.7)]
        s, c = new(int(W * 1.5), H); c.set_source_rgb(0.115, 0.036, 0.024); c.move_to(0, 3260); c.curve_to(800, 3200, 2200, 3300, W * 1.5, 3230); c.line_to(W * 1.5, H); c.line_to(0, H); c.fill()
        c.set_source_rgba(1.0, 0.6, 0.3, 0.16); c.set_line_width(10); c.move_to(0, 3300); c.curve_to(800, 3240, 2200, 3340, W * 1.5, 3270); c.stroke(); self.road = s
        self.em = K.Embers(60, 14, (1.0, 0.7, 0.4), 2300, 3600, (2, 6), 0.8)
    def cart(self, ctx, t):
        col = (0.045, 0.016, 0.014); ctx.set_source_rgb(*col); jolt = 5 * math.sin(t * 7.3) + 3 * math.sin(t * 12.1)
        ctx.save(); ctx.translate(0, jolt); ctx.rotate(0.006 * math.sin(t * 5))
        ctx.move_to(-420, -150); ctx.line_to(430, -150); ctx.line_to(470, -330); ctx.line_to(-470, -330); ctx.close_path(); ctx.fill()                # the bed, sides sloping out
        ctx.set_line_width(16)
        for k in range(8): ctx.move_to(-430 + k * 123, -150); ctx.line_to(-476 + k * 136, -420); ctx.stroke()
        ctx.set_line_width(14); ctx.move_to(-490, -420); ctx.line_to(500, -420); ctx.stroke()
        ctx.set_line_width(20); ctx.move_to(430, -200); ctx.line_to(1500, -250); ctx.stroke()                                                  # the shafts, to a team out of frame
        for i, (x, sd) in enumerate(((-300, 51), (-110, 52), (80, 53), (270, 54))):                                                                # the afflicted, still moving
            p = dance_pose(t, sd, 0.9, 0.2); figure(ctx, x, -150, 430, p, i % 2 == 0, col, hat=i % 3)
        ctx.restore()
        for wx in (-250, 270):                                                                                                                    # wheels
            ctx.save(); ctx.translate(wx, -80); ctx.set_source_rgb(*col); ctx.set_line_width(26); ctx.arc(0, 0, 150, 0, TAU); ctx.stroke(); ctx.arc(0, 0, 30, 0, TAU); ctx.fill()
            ctx.rotate(t * 1.1); ctx.set_line_width(13)
            for k in range(10): ctx.move_to(0, 0); ctx.line_to(math.cos(k * TAU / 10) * 150, math.sin(k * TAU / 10) * 150)
            ctx.stroke(); ctx.restore()
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.04, 1.0, ease(u)), 1080, 2650)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.haze, -300 - t * 10, 1250); ctx.paint_with_alpha(0.7)
        ctx.set_source_rgb(0.115, 0.036, 0.024); ctx.rectangle(0, 3400, W, H); ctx.fill()
        for s, par in self.h: ctx.set_source_surface(s, -200 - t * 26 * par - 300 * par, -260); ctx.paint()
        ctx.set_source_surface(self.road, -200 - t * 26, -260); ctx.paint()
        ctx.save(); ctx.translate(1340 + t * 26, 3002); self.cart(ctx, t); ctx.restore()
        ctx.restore(); self.em.draw(ctx, t, 0.8); scrim(ctx, 0.55); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- red shoes and a small cross
class Shoes:
    def __init__(self, shot, letter_):
        self.letter = letter_; s, c = new(W, H); r = np.random.default_rng(8)
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.025, 0.012, 0.014); g.add_color_stop_rgb(1, 0.11, 0.075, 0.07); c.set_source(g); c.paint()
        y = 1950.0
        for row in range(10):                                                                            # stone flags, closing up with distance
            hh = 130 + row * 48; wd = hh * 2.1
            for k in range(-9, 10):
                x = W / 2 + (k - (0.5 if row % 2 else 0)) * wd; v = r.uniform(0.85, 1.12); c.set_source_rgb(0.16 * v, 0.12 * v, 0.11 * v); c.rectangle(x + 4, y + 4, wd - 8, hh - 8); c.fill()
            y += hh
        g = cairo.LinearGradient(0, 1500, 0, 1960); g.add_color_stop_rgba(0, 0.02, 0.01, 0.012, 1); g.add_color_stop_rgba(1, 0.02, 0.01, 0.012, 1); c.set_source(g); c.rectangle(0, 0, W, 1950); c.fill()
        self.bg = s
        s, c = new(W, H)
        def shoe(x, y, rot, flip):
            c.save(); c.translate(x, y); c.rotate(rot); c.scale(flip, 1)
            c.set_source_rgba(0, 0, 0, 0.5); c.save(); c.translate(0, 70); c.scale(1, 0.26); c.arc(0, 0, 300, 0, TAU); c.restore(); c.fill()
            c.move_to(-280, 40); c.curve_to(-300, -60, -250, -150, -150, -150); c.curve_to(-90, -150, -70, -96, 0, -84); c.curve_to(90, -80, 190, -86, 236, -58)
            c.curve_to(292, -24, 290, 44, 244, 62); c.line_to(-280, 62); c.close_path()
            g = cairo.LinearGradient(0, -150, 0, 62); g.add_color_stop_rgb(0, 0.95, 0.20, 0.13); g.add_color_stop_rgb(0.55, 0.74, 0.08, 0.06); g.add_color_stop_rgb(1, 0.36, 0.03, 0.03); c.set_source(g); c.fill()
            c.set_source_rgba(0.12, 0.01, 0.01, 0.9); c.save(); c.translate(-180, -130); c.scale(1, 0.34); c.arc(0, 0, 78, 0, TAU); c.restore(); c.fill()
            c.set_source_rgba(1.0, 0.75, 0.6, 0.55); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(-50, -74); c.curve_to(60, -68, 170, -70, 222, -44); c.stroke()
            c.set_source_rgba(0.18, 0.02, 0.02, 0.9); c.set_line_width(8); c.move_to(-276, 56); c.line_to(250, 56); c.stroke()
            c.restore()
        shoe(860, 2640, -0.10, 1); shoe(1360, 2790, 0.16, 1)
        c.save(); c.translate(560, 2990); c.rotate(-0.5); c.scale(0.8, 0.8)                                                # the small wooden cross
        c.set_source_rgba(0, 0, 0, 0.45); c.rectangle(-34 + 16, -250 + 22, 68, 500); c.fill(); c.rectangle(-150 + 16, -130 + 22, 300, 64); c.fill()
        g = cairo.LinearGradient(-34, 0, 34, 0); g.add_color_stop_rgb(0, 0.30, 0.17, 0.09); g.add_color_stop_rgb(1, 0.62, 0.42, 0.24); c.set_source(g); c.rectangle(-34, -250, 68, 500); c.fill()
        g = cairo.LinearGradient(0, -130, 0, -66); g.add_color_stop_rgb(0, 0.66, 0.45, 0.26); g.add_color_stop_rgb(1, 0.32, 0.18, 0.10); c.set_source(g); c.rectangle(-150, -130, 300, 64); c.fill(); c.restore()
        self.fg = s
        sh, c = new(W, H); g = cairo.LinearGradient(1300, 0, 1000, 3400); g.add_color_stop_rgba(0, 1.0, 0.86, 0.66, 0.30); g.add_color_stop_rgba(1, 1.0, 0.86, 0.66, 0.05)
        c.move_to(900, -200); c.line_to(1700, -200); c.line_to(1900, 3900); c.line_to(200, 3900); c.close_path(); c.set_source(g); c.fill(); self.shaft = blurred(sh, 150)
        self.dust = K.Embers(110, 27, (1.0, 0.9, 0.75), 600, 3600, (1.5, 5), 0.5)
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.0, 1.10, ease(u)), 1080, 2750)
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint(); ctx.set_source_surface(self.fg, 0, 0); ctx.paint()
        ctx.set_operator(cairo.OPERATOR_MULTIPLY); g = cairo.RadialGradient(1080, 2750, 200, 1080, 2750, 1900)
        g.add_color_stop_rgb(0, 1, 0.97, 0.9); g.add_color_stop_rgb(0.45, 0.6, 0.5, 0.45); g.add_color_stop_rgb(1, 0.07, 0.05, 0.06); ctx.set_source(g); ctx.paint()
        ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_surface(self.shaft, 0, 0); ctx.paint_with_alpha(0.8 + 0.1 * math.sin(t)); ctx.set_operator(cairo.OPERATOR_OVER)
        ctx.restore(); self.dust.draw(ctx, t, 0.6); scrim(ctx, 0.35); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- rye, and the ergot on it
class Rye:
    def __init__(self, shot, letter_, close=False):
        self.letter, self.close = letter_, close; self.sky = K.make_sky("day", 3300, (700, 2500, 190, (1.0, 0.93, 0.70))); self.haze = K.make_haze(41, (255, 200, 130), 0.5)
        r = np.random.default_rng(12); self.st = []
        for i in range(34 if not close else 5):
            d = r.uniform(0, 1)
            self.st.append(dict(x=r.uniform(-100, W + 100) if not close else 360 + i * 370 + r.uniform(-60, 60), d=d, h=r.uniform(1400, 2000) if not close else r.uniform(2000, 2300),
                                ph=r.uniform(0, TAU), bend=r.uniform(-0.3, 0.5), erg=[int(a) for a in r.choice(22, int(r.integers(1, 4)), replace=False)] if (r.uniform() < 0.4 or close) else []))
        self.st.sort(key=lambda a: a["d"]); self.em = K.Embers(60, 31, (1.0, 0.9, 0.6), 1500, 3800, (1.5, 5), 0.7)
    def stalk(self, ctx, a, t):
        d = a["d"]; col = mixc((0.52, 0.22, 0.08), (0.06, 0.022, 0.014), d); sc = 0.55 + 0.75 * d if not self.close else 1.5
        sway = (math.sin(t * 1.1 + a["ph"]) * 0.10 + math.sin(t * 2.3 + a["ph"] * 2) * 0.03) + a["bend"] * 0.25
        x0, y0 = a["x"], H + 40; hh = a["h"] * (0.6 + 0.5 * d) if not self.close else a["h"]
        tx, ty = x0 + math.sin(sway) * hh * 0.5, y0 - hh * 0.72                                          # where the ear begins
        ctx.set_source_rgb(*col); ctx.set_line_width(9 * sc); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0, y0); ctx.curve_to(x0, y0 - hh * 0.4, tx - math.sin(sway) * 60, ty + hh * 0.2, tx, ty); ctx.stroke()
        ang = sway * 1.9 + 0.25; ctx.save(); ctx.translate(tx, ty); ctx.rotate(ang)                      # the ear droops over
        n = 11; gl = 46 * sc
        for k in range(n):
            yy = -k * gl * 0.74
            for sd in (-1, 1):
                ctx.save(); ctx.translate(sd * gl * 0.26, yy); ctx.rotate(sd * 0.42)
                e = (k * 2 + (0 if sd < 0 else 1)) in a["erg"]
                if e:                                                                                    # an ergot: long, dark, hooked out of the ear
                    ctx.set_source_rgb(0.07, 0.03, 0.07); ctx.move_to(-gl * 0.14, 0); ctx.curve_to(-gl * 0.2, -gl * 0.7, gl * 0.05, -gl * 1.3, gl * 0.22 * sd, -gl * 1.5)
                    ctx.curve_to(gl * 0.2, -gl * 1.1, gl * 0.22, -gl * 0.5, gl * 0.14, 0); ctx.close_path(); ctx.fill()
                    ctx.set_source_rgba(0.75, 0.5, 0.85, 0.55); ctx.set_line_width(2.5 * sc); ctx.move_to(-gl * 0.06, -gl * 0.2); ctx.curve_to(-gl * 0.1, -gl * 0.7, gl * 0.05, -gl * 1.2, gl * 0.18 * sd, -gl * 1.42); ctx.stroke()
                else:
                    ctx.set_source_rgb(*col); ctx.save(); ctx.scale(gl * 0.24, gl * 0.52); ctx.arc(0, -0.6, 1, 0, TAU); ctx.restore(); ctx.fill()
                    if self.close:
                        ctx.set_source_rgba(1.0, 0.8, 0.5, 0.22); ctx.set_line_width(2.5); ctx.arc(0, -gl * 0.3, gl * 0.2, math.pi * 0.9, math.pi * 1.5); ctx.stroke()
                ctx.set_source_rgba(*col, 0.85); ctx.set_line_width(1.6 * sc); ctx.move_to(0, -gl * 0.8); ctx.line_to(sd * gl * 0.5, -gl * 3.0); ctx.stroke()      # the awn
                ctx.restore()
        ctx.restore()
    def draw(self, ctx, t, u):
        ctx.save()
        if self.close: cam(ctx, lerp(1.0, 1.06, ease(u)), 1080, 2500)
        else: cam(ctx, lerp(1.06, 1.0, ease(u)), 1080, 2900)
        ctx.set_source_surface(self.sky, 0, 0); ctx.paint(); ctx.set_source_surface(self.haze, -500 + t * 14, 1900); ctx.paint_with_alpha(0.7)
        ctx.set_source_rgb(0.30, 0.11, 0.05); ctx.rectangle(0, 3290, W, H); ctx.fill()
        for a in self.st: self.stalk(ctx, a, t)
        ctx.restore(); self.em.draw(ctx, t, 0.6); scrim(ctx, 0.5); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- a church window and candles: the saint's curse
class Window:
    def __init__(self, shot, letter_):
        self.letter = letter_; s, c = new(W, H); r = np.random.default_rng(18)
        c.set_source_rgb(0.028, 0.012, 0.014); c.paint()
        wx, wy, ww, wh = 620, 1570, 920, 1380
        def lancet(x, y, w, h):
            c.move_to(x, y + h); c.line_to(x, y + w * 0.9); c.curve_to(x, y + w * 0.3, x + w * 0.3, y, x + w / 2, y - w * 0.12); c.curve_to(x + w * 0.7, y, x + w, y + w * 0.3, x + w, y + w * 0.9); c.line_to(x + w, y + h); c.close_path()
        lancet(wx, wy, ww, wh); c.save(); c.clip()
        cols = [(0.86, 0.16, 0.08), (0.95, 0.55, 0.12), (0.98, 0.80, 0.30), (0.62, 0.10, 0.10), (0.30, 0.20, 0.50), (0.85, 0.36, 0.10)]
        for iy in range(26):
            for ix in range(12):
                col = cols[int(r.integers(0, len(cols)))]; v = r.uniform(0.7, 1.1); c.set_source_rgb(col[0] * v, col[1] * v, col[2] * v)
                x = wx + ix * 80 + (40 if iy % 2 else 0) - 40; y = wy - 150 + iy * 80; c.move_to(x, y + 40); c.line_to(x + 40, y); c.line_to(x + 80, y + 40); c.line_to(x + 40, y + 80); c.close_path(); c.fill()
        c.set_source_rgb(0.028, 0.012, 0.014); c.set_line_width(7)
        for k in range(-30, 40): c.move_to(wx + k * 80 - 40, wy - 150); c.line_to(wx + k * 80 - 40 + 2200, wy + 2050); c.move_to(wx + k * 80 - 40, wy - 150); c.line_to(wx + k * 80 - 40 - 2200, wy + 2050)
        c.stroke(); c.set_line_width(34); c.move_to(wx + ww / 2, wy - 200); c.line_to(wx + ww / 2, wy + wh); c.stroke()
        for k in range(1, 5): c.set_line_width(22); c.move_to(wx, wy + wh * k / 5 + 120); c.line_to(wx + ww, wy + wh * k / 5 + 120); c.stroke()
        c.restore(); c.set_source_rgb(0.028, 0.012, 0.014); c.set_line_width(60); lancet(wx, wy, ww, wh); c.stroke()
        c.set_source_rgba(1.0, 0.62, 0.30, 0.25); c.set_line_width(6); lancet(wx - 34, wy - 30, ww + 68, wh + 60); c.stroke()
        self.bg = s; self.glow = blurred(s, 220, 1.2)
        self.cand = [(210 + i * (W - 420) / 14 + r.uniform(-42, 42), 3330 - r.uniform(0, 210), r.uniform(120, 300), r.uniform(0, TAU)) for i in range(15)]; self.cand.sort(key=lambda a: a[1])
        self.dust = K.Embers(80, 33, (1.0, 0.8, 0.5), 1200, 3500, (1.5, 5), 0.5)
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.0, 1.09, ease(u)), 1080, 2300)
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint(); ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_surface(self.glow, 0, 0); ctx.paint_with_alpha(0.55 + 0.05 * math.sin(t * 0.9))
        g = cairo.LinearGradient(1080, 2800, 1080, H); g.add_color_stop_rgba(0, 1.0, 0.5, 0.2, 0); g.add_color_stop_rgba(1, 1.0, 0.5, 0.2, 0.22); ctx.set_source(g); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        for (x, y, hh, ph) in self.cand:
            fl = 0.85 + 0.1 * math.sin(t * 9 + ph) + 0.05 * math.sin(t * 16 + ph * 2); sw = 7 * math.sin(t * 5 + ph)
            ctx.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x, y - hh - 40, 4, x, y - hh - 40, 300); g.add_color_stop_rgba(0, 1.0, 0.7, 0.34, 0.20 * fl); g.add_color_stop_rgba(1, 1, 0.5, 0.2, 0); ctx.set_source(g); ctx.arc(x, y - hh - 40, 300, 0, TAU); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
            g = cairo.LinearGradient(x - 22, 0, x + 22, 0); g.add_color_stop_rgb(0, 0.36, 0.20, 0.10); g.add_color_stop_rgb(0.6, 0.90, 0.72, 0.48); g.add_color_stop_rgb(1, 0.5, 0.3, 0.15); ctx.set_source(g); ctx.rectangle(x - 22, y - hh, 44, hh + 400); ctx.fill()
            ctx.set_source_rgba(1.0, 0.84, 0.42, 1); ctx.move_to(x - 15, y - hh - 4); ctx.curve_to(x - 22, y - hh - 44, x + sw, y - hh - 84, x + sw, y - hh - 108); ctx.curve_to(x + sw, y - hh - 84, x + 22, y - hh - 44, x + 15, y - hh - 4); ctx.close_path(); ctx.fill()
        ctx.restore(); self.dust.draw(ctx, t, 0.5); scrim(ctx, 0.6); self.letter.draw(ctx, t)


# ---------------------------------------------------------------- one dancer, large, against the glow
class Belief:
    def __init__(self, shot, letter_):
        self.letter = letter_; self.bg = K.make_sky("dusk", 3200, (1080, 2560, 300, (1.0, 0.72, 0.34))); self.em = K.Embers(140, 44, (1.0, 0.6, 0.2), 800, 3900, (2, 7), 1.8)
    def draw(self, ctx, t, u):
        ctx.save(); cam(ctx, lerp(1.0, 1.07, ease(u)), 1080, 2600)
        ctx.set_source_surface(self.bg, 0, 0); ctx.paint()
        g = cairo.LinearGradient(0, 3180, 0, H); g.add_color_stop_rgb(0, 0.40, 0.11, 0.045); g.add_color_stop_rgb(1, 0.07, 0.022, 0.016); ctx.set_source(g); ctx.rectangle(0, 3180, W, H); ctx.fill()
        pose = dance_pose(t + 5, 11, 0.95)
        K.soft_shadows(ctx, [(1080, 3230, 1500, pose, True, 0)], 0.55, 0.5)
        figure(ctx, 1080, 3230, 1500, pose, True, (0.045, 0.016, 0.014)); ctx.restore()
        self.em.draw(ctx, t); scrim(ctx, 0.5); self.letter.draw(ctx, t)


class Overhead:
    """The square from high up: no skyline, only the setts, the dancers and their shadows."""
    def __init__(self, shot, letter_, crowd, g0, g1, cam0, cam1, embers=None, count=None, glow=(1.0, 0.6, 0.25, 0.5)):
        self.letter, self.crowd, self.c0, self.c1, self.em, self.count, self.top = letter_, crowd, cam0, cam1, embers, count, mixc(g0, (0, 0, 0), 0.3)
        self.ground = K.cobbles(300, g0, g1, light=None)
        gl, gc = new(W, H); gr = cairo.RadialGradient(1080, 700, 100, 1080, 700, 2700); gr.add_color_stop_rgba(0, *glow); gr.add_color_stop_rgba(1, *glow[:3], 0); gc.set_source(gr); gc.paint(); self.glow = gl
    def draw(self, ctx, t, u):
        k = ease(u); ctx.save(); cam(ctx, lerp(self.c0[0], self.c1[0], k), 1080, lerp(self.c0[1], self.c1[1], k))
        ctx.set_source_rgb(*self.top); ctx.paint(); ctx.set_source_surface(self.ground, -300, 300); ctx.paint()
        ctx.set_operator(cairo.OPERATOR_ADD); ctx.set_source_surface(self.glow, 0, 0); ctx.paint(); ctx.set_operator(cairo.OPERATOR_OVER)
        self.crowd.draw(ctx, t, sh_alpha=0.5, sh_len=1.5, sun_x=1080, sun_div=2600)
        ctx.restore()
        if self.em: self.em.draw(ctx, t)
        scrim(ctx, 0.82, 2000); self.letter.draw(ctx, t)
        if self.count: self.count.draw(ctx, t)


# ---------------------------------------------------------------- the film
def build(k):
    s = SH[k]; n = s["name"]; L = lambda top, items: letter(s, top, items); T = 800
    if n == "crowd":
        return Sq(s, "dusk", (1.0, 1080, 2600), (1.09, 1080, 2600), L(T, [("label", "STRASBOURG, 1518", 52, DIM, None), ("big", "THE DANCING", 200, INK, None), ("big", "PLAGUE", 200, INK, None),
                  ("it", "They danced for days. They could not stop.", 92, INK, (0, 0.42))]), K.Crowd(18, 3, HZ + 120, 3650, 330, 860, col_far=PAL["dusk"]["fig0"]), embers=K.Embers(110, 2), cath=(90, 0.58))
    if n == "city":
        return Sq(s, "dusk", (1.40, 800, 2450), (1.30, 860, 2450), L(T, [("label", "FIVE CENTURIES AGO", 52, DIM, (0, 0.0)), ("big", "NO ONE HAS EVER", 150, INK, (1, 0.05)), ("big", "EXPLAINED IT", 150, ACC, (1, 0.3))]),
                  extra=lambda ctx, t, u: birds(ctx, t, 5, 1350, 1800), pan=(0, -60), embers=K.Embers(60, 6), scrim_=0.6, dy=300)
    if n == "street": return Street(s, L(T, [("label", "JULY 1518", 52, DIM, (0, 0.0)), ("big", "FRAU TROFFEA", 176, INK, (1, 0.2)), ("it", "stepped outside and started to dance", 92, INK, (1, 0.55))]))
    if n == "feet": return Street(s, L(T, [("big", "NO MUSIC.", 220, INK, (0, 0.1)), ("it", "She did not stop to rest.", 100, INK, (1, 0.1))]), close=True)
    if n == "days": return Days(s, L(T, [("label", "BY MOST ACCOUNTS", 52, DIM, (1, 0.0)), ("gap", 440), ("it", "four to six days", 104, INK, (1, 0.45))]))
    if n == "joiners":
        st = s["st"][0] - s["a"]
        return Sq(s, "day", (1.0, 1080, 2700), (1.06, 1080, 2700), L(T, [("label", "WITHIN A WEEK", 52, DIM, (0, 0.0)), ("big", "DOZENS JOINED", 176, INK, (0, 0.35))]),
                  K.Crowd(30, 14, HZ + 110, 3700, 300, 800, col_far=PAL["day"]["fig0"]), pop=lambda i: st + 0.25 + i * 0.07, sh=(0.25, 1.1), embers=K.Embers(60, 9, (1.0, 0.85, 0.6)), scrim_=0.45)
    if n == "count400":
        cnt = Count(34, 400, 380, ACC, 910, s["st"][0] - s["a"] + 0.15, 2.4)
        return Overhead(s, L(T, [("label", "BY AUGUST", 52, DIM, (0, 0.0)), ("gap", 470), ("it", "as high as four hundred, the chronicles say", 86, INK, (0, 0.55))]),
                        K.Crowd(60, 22, 1980, 3520, 250, 560, col_far=(0.10, 0.03, 0.022)), (0.46, 0.13, 0.055), (0.17, 0.05, 0.03), (1.0, 2500), (1.06, 2500), K.Embers(110, 2), cnt)
    if n == "night":
        def fires(ctx, t, u):
            for i, (x, y) in enumerate(((330, HZ + 260), (1830, HZ + 330), (1150, HZ + 120))):
                fl = 0.8 + 0.12 * math.sin(t * 8 + i) + 0.08 * math.sin(t * 13 + i * 2)
                ctx.set_operator(cairo.OPERATOR_ADD); g = cairo.RadialGradient(x, y - 60, 10, x, y - 60, 1000); g.add_color_stop_rgba(0, 1.0, 0.62, 0.22, 0.75 * fl); g.add_color_stop_rgba(0.3, 1.0, 0.4, 0.12, 0.28 * fl); g.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
                ctx.set_source(g); ctx.arc(x, y - 60, 1000, 0, TAU); ctx.fill(); ctx.set_operator(cairo.OPERATOR_OVER)
                for j in range(5):
                    sw = 26 * math.sin(t * (5 + j) + i + j); hh = 150 + 60 * math.sin(t * (7 + j) + j)
                    ctx.set_source_rgba(1.0, 0.70 + 0.05 * j, 0.25 + 0.1 * j, 0.9); ctx.move_to(x - 60 + j * 26, y); ctx.curve_to(x - 70 + j * 26, y - hh * 0.5, x - 40 + j * 26 + sw, y - hh * 0.8, x - 46 + j * 26 + sw, y - hh)
                    ctx.curve_to(x - 30 + j * 26 + sw, y - hh * 0.7, x - 10 + j * 26, y - hh * 0.4, x - 20 + j * 26, y); ctx.close_path(); ctx.fill()
                ctx.set_source_rgb(0.02, 0.008, 0.008); ctx.set_line_width(22); ctx.move_to(x - 90, y + 6); ctx.line_to(x + 80, y - 10); ctx.move_to(x - 80, y - 10); ctx.line_to(x + 90, y + 6); ctx.stroke()
        return Sq(s, "night", (1.0, 1080, 2700), (1.07, 1080, 2700), L(T, [("big", "DAY AND NIGHT", 176, INK, (0, 0.3)), ("it", "Many of them ate nothing.", 100, INK, (1, 0.1))]),
                  K.Crowd(20, 41, HZ + 130, 3650, 330, 840, col_far=(0.03, 0.012, 0.014), col_near=(0.012, 0.006, 0.008)), pre=fires, sh=(0.3, 1.2), embers=K.Embers(120, 13, (1.0, 0.55, 0.2), speed=1.6), scrim_=0.4)
    if n == "flask": return Flask(s, L(T, [("label", "THE CITY'S PHYSICIANS", 52, DIM, (0, 0.0)), ("big", "HOT BLOOD", 210, RED, (1, 0.45)), ("it", "The cure they ordered: more dancing.", 92, INK, (2, 0.2))]))
    if n == "hall": return Stage(s, L(T, [("label", "THE CITY'S ANSWER", 52, DIM, (0, 0.0)), ("it", "Guildhalls and the grain market, cleared.", 88, INK, (0, 0.3)), ("big", "A STAGE", 220, INK, (1, 0.3))]))
    if n == "band": return Stage(s, L(T, [("label", "HIRED BY THE CITY", 52, DIM, (0, 0.0)), ("big", "PIPES, FIDDLES,", 150, INK, (0, 0.35)), ("big", "DRUMS", 150, INK, (0, 0.8))]), band=True)
    if n == "bigcrowd":
        return Overhead(s, L(T, [("big", "IT MADE", 190, INK, (0, 0.1)), ("big", "EVERYTHING WORSE", 150, ACC, (0, 0.4)), ("it", "The crowd only grew.", 100, INK, (1, 0.1))]),
                        K.Crowd(34, 77, 1960, 3500, 340, 780, col_far=(0.10, 0.028, 0.02), energy=1.15), (0.62, 0.15, 0.05), (0.20, 0.05, 0.028), (1.0, 2700), (1.12, 2700), K.Embers(150, 21, speed=1.5), None, (1.0, 0.45, 0.15, 0.6))
    if n == "silence": return Silence(s, L(T, [("label", "THE COUNCIL REVERSES ITSELF", 52, DIM, (0, 0.0)), ("big", "MUSIC BANNED", 180, INK, (0, 0.55)), ("it", "and dancing with it", 96, INK, (0, 0.8))]))
    if n == "deaths":
        return Graphic(s, L(T + 80, [("label", "A LATER CHRONICLE", 52, DIM, (0, 0.0)), ("big", "15 A DAY?", 290, ACC, (0, 0.5)), ("gap", 150), ("label", "THE CITY'S OWN RECORDS", 52, DIM, (1, 0.0)),
                                     ("big", "NO DEATHS", 210, INK, (1, 0.45)), ("big", "MENTIONED", 210, INK, (1, 0.62))]))
    if n == "wagon": return Wagon(s, L(T, [("label", "BY WAGON, INTO THE HILLS", 52, DIM, (0, 0.0)), ("big", "THE SHRINE OF", 150, INK, (1, 0.2)), ("big", "SAINT VITUS", 190, ACC, (1, 0.4)), ("it", "near Saverne", 96, INK, (1, 0.8))]))
    if n == "shoes": return Shoes(s, L(T, [("label", "AT THE SHRINE", 52, DIM, (0, 0.0)), ("big", "RED SHOES", 220, RED, (0, 0.7)), ("it", "and small crosses, from the priests", 92, INK, (0, 0.45))]))
    if n == "dawn":
        return Sq(s, "dawn", (1.0, 1080, 2600), (1.07, 1080, 2600), L(T, [("label", "EARLY SEPTEMBER", 52, DIM, (0, 0.0)), ("big", "IT FADED AWAY", 170, INK, (0, 0.5)), ("gap", 60), ("big", "BUT WHAT", 200, INK, (1, 0.0)), ("big", "CAUSED IT?", 200, INK, (1, 0.3))]),
                  extra=lambda ctx, t, u: birds(ctx, t, 3, 1300, 2000, (0.16, 0.1, 0.12)), scrim_=0.92, embers=None, dy=250)
    if n == "rye": return Rye(s, L(T, [("label", "THEORY ONE", 52, DIM, (0, 0.0)), ("big", "ERGOT", 260, INK, (0, 0.18)), ("it", "a mold on rye: spasms and visions", 92, INK, (0, 0.5))]))
    if n == "ergot": return Rye(s, L(T, [("label", "THE PROBLEM", 52, DIM, (0, 0.0)), ("big", "IT CRIPPLES", 190, ACC, (0, 0.2)), ("it", "Its victims can hardly move, let alone dance.", 86, INK, (0, 0.5))]), close=True)
    if n == "window": return Window(s, L(T, [("label", "THEORY TWO", 52, DIM, (0, 0.0)), ("big", "FEAR", 280, INK, (0, 0.3)), ("it", "famine, disease, and a saint's curse", 92, INK, (1, 0.25))]))
    if n == "belief": return Belief(s, L(T, [("it", "Perhaps belief was enough.", 110, INK, (0, 0.1))]))
    if n == "close":
        lone = lambda ctx, t, u: (K.soft_shadows(ctx, [(1080, 2960, 480, dance_pose(t, 11, 0.8, 0.2), True, 0)], 0.45, 1.6, 760), figure(ctx, 1080, 2960, 480, dance_pose(t, 11, 0.8, 0.2), True, (0.045, 0.016, 0.014)))
        Lc = L(T, [("big", "POISON, PANIC,", 150, INK, (1, 0.15)), ("big", "OR SOMETHING ELSE?", 130, INK, (1, 0.55)), ("gap", 50), ("it", "What do you think happened?", 132, INK, (1, 1.04))])
        sc = Sq(s, "dusk", (1.12, 1080, 2800), (1.0, 1080, 2800), Lc, extra=lone, embers=K.Embers(120, 2), scrim_=0.66, dy=200); sc.follow = B.Follow(Lc.bottom + 90); return sc
    raise KeyError(n)

XF = 0.2
class Film:
    def __init__(self):
        self.surf, self.ctx = new(W, H); self.buf = B.as_array(self.surf); self.b, self.bc = new(W, H); self.sc = {}
        B._hdr = B.text_surface("HYSTORI MISTORY   \u00b7   CASE FILE No. 04", "mono", 38, DIM, track=11)
    def get(self, k):
        if k not in self.sc:
            for j in [j for j in self.sc if j < k - 1]: del self.sc[j]
            self.sc[k] = build(k)
        return self.sc[k]
    def scene(self, ctx, k, t):
        a = CUTS[k]; b = CUTS[k + 1] if k + 1 < len(CUTS) else DUR; sc = self.get(k)
        ctx.save(); ctx.set_operator(cairo.OPERATOR_OVER); sc.draw(ctx, t - a, (t - a + XF) / (b - a + 2 * XF))
        if hasattr(sc, "follow"): sc.follow.draw(ctx, t - (LAST + 3.8))
        ctx.restore()
    def frame(self, i):
        t = i / FPS; k = max(j for j, c in enumerate(CUTS) if t >= c - 1e-6); ctx = self.ctx
        nxt = CUTS[k + 1] if k + 1 < len(CUTS) else None
        if nxt is not None and nxt - t < XF: self._mix(k, k + 1, t, 0.5 - (nxt - t) / (2 * XF))
        elif k > 0 and t - CUTS[k] < XF: self._mix(k - 1, k, t, 0.5 + (t - CUTS[k]) / (2 * XF))
        else: self.scene(ctx, k, t)
        header(ctx)
        if DUR - t < 0.5: ctx.set_source_rgba(0, 0, 0, 1 - (DUR - t) / 0.5); ctx.paint()
        self.surf.flush(); B.finish(self.buf, i)
        return self.buf
    def _mix(self, k0, k1, t, w):
        self.scene(self.ctx, k0, t); self.scene(self.bc, k1, t); self.b.flush()
        self.ctx.set_source_surface(self.b, 0, 0); self.ctx.paint_with_alpha(ease(w))


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        out = sys.argv[2]; os.makedirs(out, exist_ok=True); F = Film()
        ts = [float(x) for x in sys.argv[3:]] or [min(s["a"] + 0.78 * ((CUTS[i + 1] if i + 1 < len(CUTS) else DUR - 1.5) - s["a"]), DUR - 1) for i, s in enumerate(SH)]
        for t in ts:
            b = F.frame(int(t * FPS)); cv2.imwrite(os.path.join(out, f"t{t:06.2f}.jpg"), b[:, :, :3], [cv2.IMWRITE_JPEG_QUALITY, 92])
        sys.exit(0)
    out = sys.argv[1]; F = Film(); n = int(DUR * FPS); part = out.replace(".mp4", ".video.part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "17", "-preset", "fast", "-pix_fmt", "yuv420p", part], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(F.frame(i).tobytes())
        if i % 150 == 0: print("frame", i, "/", n, flush=True)
    p.stdin.close()
    if p.wait() != 0: sys.exit("video encode failed")
    fc = (f"[1:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo,apad[v];[2:a]aloop=loop=-1:size=2e9,volume=0.14[m0];"
          f"[m0]aresample=44100,afade=t=in:st=0:d=0.5,afade=t=out:st={DUR - 2.4}:d=2.4[m];"
          f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{DUR},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]")
    tmp = out.replace(".mp4", ".part.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", part, "-i", VOICE, "-i", MUSIC, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-t", str(DUR), tmp])
    if r.returncode != 0: sys.exit("mux failed")
    os.replace(tmp, out); os.remove(part); print("done", out, DUR)
