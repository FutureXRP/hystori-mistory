#!/usr/bin/env python3
"""BETA TEST ONLY (Matt, 2026-12-22). Not part of the daily pipeline; nothing in CLAUDE.md points here.

A 30-second photoreal version of episode 1 (Mary Celeste): five AI video clips (Google Veo 3.1 Lite, 1080x1920,
6 s each, generated through ElevenLabs) behind the normal typography, narrated by the usual voice, then the
finished 1080x1920 picture is enlarged to 2160x3840.

  python3 beta/photoreal_ep01/render.py OUT.mp4
"""
import os, sys, subprocess
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
import engine as E

W, H, FPS = E.W, E.H, E.FPS
Q = dict(k="italic", t="What do you think happened?", s=0, at=1.04, c="ink", size=72)
EP = dict(number=1, theme="atlantic", title="The Mary Celeste", header="HYSTORI MISTORY", scenes=[
    dict(vid="shot1_ship.mp4", crop="crop=1058:1880:11:0,", say=["In eighteen seventy-two, the Mary Celeste was found adrift in the Atlantic with no one aboard."],
         els=[dict(k="label", t="DECEMBER 1872", s=0, at=0.0), dict(k="big", t="MARY CELESTE", s=0, at=0.0, size=118),
              dict(k="italic", t="Found adrift. No one aboard.", s=0, at=0.55)]),
    dict(vid="shot3_hold.mp4", say=["Her cargo was untouched.", "Six months of food and water."],
         els=[dict(k="label", t="IN THE HOLD", s=0, at=0.0), dict(k="big", t="CARGO UNTOUCHED", s=0, at=0.25, size=94),
              dict(k="italic", t="Six months of food and water", s=1, at=0.1)]),
    dict(vid="shot4_cabin.mp4", say=["The last log entry was nine days old."],
         els=[dict(k="label", t="THE LAST LOG ENTRY", s=0, at=0.0), dict(k="big", t="9 DAYS OLD", s=0, at=0.45, size=150, c="accent")]),
    dict(vid="shot2_wheel.mp4", say=["The only lifeboat was gone.", "Ten people left a sound ship in mid-ocean."],
         els=[dict(k="label", t="ON DECK", s=0, at=0.0), dict(k="big", t="LIFEBOAT GONE", s=0, at=0.3, size=104), dict(k="gap", h=44),
              dict(k="big", t="10 PEOPLE", s=1, at=0.05, size=150, c="accent"), dict(k="italic", t="left a sound ship in mid-ocean", s=1, at=0.45)]),
    dict(vid="shot5_aerial.mp4", top=1010, say=["None was ever seen again."],
         els=[dict(k="big", t="NEVER SEEN AGAIN", s=0, at=0.2, size=92), dict(k="gap", h=30), Q]),
])
# sentence times from the narration's word timestamps (ElevenLabs returned them with the take)
TIMES = [(0.0, 5.96), (6.24, 8.32), (8.44, 10.64), (10.68, 13.36), (13.44, 15.68), (15.84, 19.04), (19.2, 21.12)]
CLIP = 6.0


class Clip:
    """Reads one clip in order as 1080x1920 RGB frames at 30 fps, stretched (motion-interpolated) if the scene outlasts it."""
    def __init__(self, path, length, crop=""):
        k = max(1.0, length / (CLIP - 0.1)); n = int(length * FPS) + 2
        vf = (f"setpts={k:.4f}*PTS,minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if k > 1.03 else f"fps={FPS}") + f",{crop}scale={W}:{H}:flags=lanczos"
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.i = -1; self.fr = None

    def at(self, i):
        while self.i < i:
            b = self.p.stdout.read(W * H * 3)
            if len(b) < W * H * 3: break
            self.fr = np.frombuffer(b, np.uint8).reshape(H, W, 3); self.i += 1
        return self.fr


class VideoEpisode(E.Episode):
    def __init__(self, ep, times, dur):
        super().__init__(ep, times, dur)
        for s in self.scenes:
            s["scrim"] = E.make_scrim(s["bottom"] + (300 if s is self.scenes[-1] else 0), 0.30, bright=1.0)
            s["clip"] = None
        # closing shot: keep the ship at full brightness and darken only a band behind the question and the follow prompt
        y = np.arange(H, dtype=np.float32); last = self.scenes[-1]; y0 = last["spec"].get("top", 380) - 70; y1 = last["bottom"] + 300
        band = np.clip(np.minimum((y - (y0 - 150)) / 150.0, ((y1 + 150) - y) / 150.0), 0, 1)
        head = np.clip(1 - (y - 120) / 220.0, 0, 1) * np.clip(y / 60.0 + 0.4, 0, 1)
        m = (255 * (1 - 0.66 * band) * (1 - 0.5 * head)).astype(np.uint8)
        last["scrim"] = cv2.merge([np.repeat(m[:, None], W, axis=1)] * 3)

    def base(self, s, t):
        if s["clip"] is None: s["clip"] = Clip(os.path.join(HERE, s["spec"]["vid"]), s["b"] - s["a"], s["spec"].get("crop", ""))
        fr = s["clip"].at(int((t - s["a"]) * FPS))
        return cv2.multiply(fr, s["scrim"], scale=1 / 255.0)


if __name__ == "__main__":
    out = sys.argv[1]; voice = os.path.join(HERE, "voice.mp3"); music = os.path.join(ROOT, "audio", "bed_cello.mp3")
    total = E.duration(voice); dur = round(max(total, TIMES[-1][1]) + E.FOLLOW_TAIL, 2)
    ep = VideoEpisode(EP, TIMES, dur); hd = out.replace(".mp4", ".1080.part.mp4")
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", hd], stdin=subprocess.PIPE)
    for i in range(int(dur * FPS)): p.stdin.write(ep.frame(i / FPS).tobytes())
    p.stdin.close()
    if p.wait() != 0: sys.exit("video encode failed")
    fc = (f"[1:a]loudnorm=I=-17:TP=-2:LRA=9,aresample=44100,aformat=channel_layouts=stereo,apad[v];[2:a]volume=0.14[m0];"
          f"[m0]aresample=44100,afade=t=in:st=0:d=0.5,afade=t=out:st={dur - 2.4}:d=2.4[m];"
          f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{dur},loudnorm=I=-15:TP=-1.5:LRA=11,aresample=44100[a];"
          f"[0:v]scale=2160:3840:flags=lanczos,unsharp=5:5:0.5:5:5:0.0[vv]")
    tmp = out.replace(".mp4", ".part.mp4")
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", hd, "-i", voice, "-i", music, "-filter_complex", fc, "-map", "[vv]", "-map", "[a]",
                        "-c:v", "libx264", "-crf", "21", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                        "-movflags", "+faststart", "-t", str(dur), tmp])
    if r.returncode != 0: sys.exit("4K encode failed")
    os.replace(tmp, out); os.remove(hd); print("done", out, dur)
