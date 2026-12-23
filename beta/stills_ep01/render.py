#!/usr/bin/env python3
"""BETA TEST ONLY (Matt, 2026-12-22). Not part of the daily pipeline; nothing in CLAUDE.md points here.

The same 30-second Mary Celeste cut as beta/photoreal_ep01, but with no generated video: real photographs
(Unsplash, see SOURCES.md) moved in software. The camera pushes and drifts, the sea in the ship shots ripples and
slides against the horizon. The photographs are drawn at 2160x3840 from their full-size files, so the picture is
true 4K wherever there is no lettering; the lettering is the engine's 1080x1920 layer enlarged.

  python3 beta/stills_ep01/render.py OUT.mp4            full render
  python3 beta/stills_ep01/render.py stills DIR         a few full-size frames to look at
"""
import os, sys, copy, subprocess, importlib.util
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import engine as E
spec = importlib.util.spec_from_file_location("photoreal", os.path.join(ROOT, "beta", "photoreal_ep01", "render.py"))
P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)

W, H, FPS = E.W, E.H, E.FPS; OW, OH = 2 * W, 2 * H
SHIP_SEA = dict(horizon=2905, hull=(1200, 2540, 3270), amp=3.4, par=44)
# per scene: photo, camera window in the photo's own pixels (centre x, centre y, width) at the start and the end
SHOTS = [
    dict(img="ship.jpg", win=((1870, 2330, 2160), (1880, 2450, 1900)), sea=SHIP_SEA, sat=0.30),
    dict(img="barrels.jpg", win=((1480, 2330, 2100), (1700, 2180, 1880)), sat=0.75, gain=0.82),
    dict(img="ledger.jpg", win=((1230, 2350, 2280), (1150, 2500, 2030)), sat=0.70, gain=0.70),
    dict(img="wheel.jpg", win=((1110, 3640, 2180), (1190, 3760, 1980)), sat=0.45, gain=0.92),
    dict(img="ship.jpg", win=((1875, 1800, 1950), (1860, 1915, 2150)), sea=SHIP_SEA, sat=0.30, gain=0.78),
]
EP = copy.deepcopy(P.EP)
for sc, sh in zip(EP["scenes"], SHOTS): sc["shot"] = sh
EP["scenes"][-1]["top"] = 760   # the ship sits low in the closing frame, under the question and the follow prompt

_cache = {}
def photo(sh):
    key = (sh["img"], sh.get("sat"), sh.get("gain"))
    if key not in _cache:
        im = cv2.cvtColor(cv2.imread(os.path.join(HERE, sh["img"])), cv2.COLOR_BGR2RGB)
        g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY); g3 = cv2.merge([g, g, g]); s = sh.get("sat", 1.0)
        im = cv2.addWeighted(im, s, g3, 1 - s, 0)
        if s < 0.5: im = cv2.transform(im, np.float32([[0.95, 0, 0], [0, 0.99, 0], [0, 0, 1.05]]))  # cold cast
        if sh.get("gain"): im = cv2.convertScaleAbs(im, alpha=sh["gain"])
        _cache[key] = im
    return _cache[key]

XN = np.tile((np.arange(OW, dtype=np.float32) + 0.5 - OW / 2)[None, :], (OH, 1))
YN = np.tile((np.arange(OH, dtype=np.float32) + 0.5 - OH / 2)[:, None], (1, OW))
SW, SH_ = OW // 8, OH // 8
XS = np.tile(((np.arange(SW, dtype=np.float32) + 0.5) * 8 - OW / 2)[None, :], (SH_, 1))
YS = np.tile(((np.arange(SH_, dtype=np.float32) + 0.5) * 8 - OH / 2)[:, None], (1, SW))
_r = np.random.default_rng(11)
N1 = cv2.GaussianBlur(_r.normal(0, 1, (SH_, SW)).astype(np.float32), (0, 0), 9) * 9
N2 = cv2.GaussianBlur(_r.normal(0, 1, (SH_, SW)).astype(np.float32), (0, 0), 5) * 6
def sstep(x, a, b):
    k = np.clip((x - a) / (b - a), 0, 1); return k * k * (3 - 2 * k)


class StillsEpisode(P.VideoEpisode):
    def __init__(self, ep, times, dur):
        super().__init__(ep, times, dur)
        for s in self.scenes: s["scrim4"] = cv2.resize(s["scrim"], (OW, OH), interpolation=cv2.INTER_LINEAR)
        self.bg4 = cv2.resize(self.bg, (OW, OH), interpolation=cv2.INTER_CUBIC)
        self.mx = np.empty((OH, OW), np.float32); self.my = np.empty((OH, OW), np.float32)

    def back(self, s, t):
        """The scene's photograph at 2160x3840 for time t, moved and dimmed for the lettering."""
        sh = s["spec"]["shot"]; u = E.clamp((t - s["a"]) / (s["b"] - s["a"]))
        (x0, y0, w0), (x1, y1, w1) = sh["win"]; cx = x0 + (x1 - x0) * u; cy = y0 + (y1 - y0) * u; k = (w0 + (w1 - w0) * u) / OW
        np.multiply(XN, k, out=self.mx); self.mx += cx; np.multiply(YN, k, out=self.my); self.my += cy
        sea = sh.get("sea")
        if sea:
            sx = XS * k + cx; sy = YS * k + cy; tt = t - s["a"]
            near = np.clip((sy - sea["horizon"]) / 1500.0, 0, 1)
            hx0, hx1, hy = sea["hull"]
            hull = sstep(sx, hx0 - 50, hx0) * (1 - sstep(sx, hx1, hx1 + 50)) * (1 - sstep(sy, hy - 30, hy + 30))
            m = sstep(sy, sea["horizon"] + 4, sea["horizon"] + 70) * (1 - hull) * (0.30 + 0.70 * near) * sea["amp"]
            p1 = 6.2832 * (sy / 74.0 - 0.34 * tt) + N1; p2 = 6.2832 * (sy / 43.0 + sx / 270.0 + 0.47 * tt) + N2
            dy = m * (np.sin(p1) + 0.6 * np.sin(p2)); dx = 0.6 * m * (np.cos(p1 * 0.8 + 1.0) + 0.5 * np.cos(p2)) + sea["par"] * (u - 0.5) * near
            self.mx += cv2.resize(dx.astype(np.float32), (OW, OH), interpolation=cv2.INTER_LINEAR)
            self.my += cv2.resize(dy.astype(np.float32), (OW, OH), interpolation=cv2.INTER_LINEAR)
        fr = cv2.remap(photo(sh), self.mx, self.my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT_101)
        return cv2.multiply(fr, s["scrim4"], scale=1 / 255.0)

    def frame4(self, t):
        t = min(t, self.dur - 1e-3); s = next(x for x in self.scenes if x["a"] <= t < x["b"])
        b4 = self.back(s, t); ref = cv2.resize(b4, (W, H), interpolation=cv2.INTER_AREA); fr = ref.copy(); self.draw(fr, s, t)
        k = min(E.clamp((t - s["a"]) / 0.22) if s["a"] > 0 else 1.0, E.clamp((s["b"] - t) / 0.22) if s["b"] < self.dur else 1.0)
        if k < 1:
            fr = cv2.addWeighted(fr, k, self.bg, 1 - k, 0); ref = cv2.addWeighted(ref, k, self.bg, 1 - k, 0); b4 = cv2.addWeighted(b4, k, self.bg4, 1 - k, 0)
        z = 1.0 + 0.035 * (t - s["a"]) / (s["b"] - s["a"])
        A = lambda w, h: np.float32([[z, 0, (1 - z) * w / 2], [0, z, (1 - z) * h / 2]])
        fr = cv2.warpAffine(fr, A(W, H), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        ref = cv2.warpAffine(ref, A(W, H), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        b4 = cv2.warpAffine(b4, A(OW, OH), (OW, OH), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        if self.follow and s is self.scenes[-1]: self.follow_prompt(fr, s, t)
        self.chrome(fr, t)
        if t > self.dur - 0.7: fr = cv2.addWeighted(fr, E.clamp((self.dur - t) / 0.7), np.zeros_like(fr), 0, 0)
        # lettering (and anything else the engine drew) comes from the 1080 layer; everywhere else keep the full-size photograph
        d = cv2.absdiff(fr, ref).max(axis=2); m = cv2.dilate((d > 4).astype(np.uint8) * 255, np.ones((9, 9), np.uint8)); m = cv2.GaussianBlur(m, (0, 0), 3)
        m4 = cv2.resize(m, (OW, OH), interpolation=cv2.INTER_LINEAR); m4 = cv2.merge([m4, m4, m4])
        up = cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_CUBIC)
        return cv2.add(cv2.multiply(up, m4, scale=1 / 255.0), cv2.multiply(b4, cv2.bitwise_not(m4), scale=1 / 255.0))


if __name__ == "__main__":
    voice = os.path.join(ROOT, "beta", "photoreal_ep01", "voice.mp3"); music = os.path.join(ROOT, "audio", "bed_cello.mp3")
    total = E.duration(voice); dur = round(max(total, P.TIMES[-1][1]) + E.FOLLOW_TAIL, 2); ep = StillsEpisode(EP, P.TIMES, dur)
    if sys.argv[1] == "stills":
        os.makedirs(sys.argv[2], exist_ok=True)
        for t in ([float(x) for x in sys.argv[3:]] or [0.0, 3.0, 5.8, 7.5, 10.2, 12.0, 14.5, 18.0, 20.5, 23.0, 26.5, dur - 1.0]):
            cv2.imwrite(os.path.join(sys.argv[2], f"t{t:05.1f}.jpg"), cv2.cvtColor(ep.frame4(t), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
        sys.exit(0)
    out = sys.argv[1]; pic = out.replace(".mp4", ".picture.part.mp4"); tmp = out.replace(".mp4", ".part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "veryfast", "-pix_fmt", "yuv420p", pic], stdin=subprocess.PIPE)
    n = int(dur * FPS)
    for i in range(n):
        p.stdin.write(ep.frame4(i / FPS).tobytes())
        if i % 60 == 0: print(f"frame {i}/{n}", flush=True)
    p.stdin.close()
    if p.wait() != 0: sys.exit("video encode failed")
    fc = (f"[1:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo,apad[v];[2:a]volume=0.14[m0];"
          f"[m0]aresample=44100,afade=t=in:st=0:d=0.5,afade=t=out:st={dur - 2.4}:d=2.4[m];"
          f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{dur},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a]")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", voice, "-i", music, "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", "-t", str(dur), tmp])
    if r.returncode != 0: sys.exit("mux failed")
    os.replace(tmp, out); os.remove(pic); print("done", out, dur)
