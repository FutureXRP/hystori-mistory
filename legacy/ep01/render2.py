#!/usr/bin/env python3
"""Mary Celeste - episode 1, long cut. Adds scenes on a virtual timeline (>=100) to render.py's scenes (0-80).
usage: render2.py stills OUTDIR v1 v2 ... (virtual times) | render2.py video OUT.mp4 MAP.json
"""
import sys, json, subprocess, os
import numpy as np, cv2
from PIL import Image
import render as R
from render import T, put, appear, line, blit, ramp, clamp, ease, waves, ship, CX, W, H, CREAM, DIM, RED, BASK, SERIF_I, MONO, MONO_B

SHIP_XS = R.make_ship(0.34)
SHIP_FLIP = np.ascontiguousarray(R.SHIP_SM[:, ::-1])

def strike(fr, img, y, k, pad=40, dy=None):
    if k <= 0: return
    w = img.shape[1] + pad
    yy = y + (dy if dy is not None else img.shape[0] * 0.56)
    line(fr, (CX - w / 2, yy), (CX - w / 2 + w * k, yy), RED, 7)

def cross(fr, x, y, k):
    if k <= 0: return
    a = clamp(k * 2); b = clamp(k * 2 - 1)
    line(fr, (x, y), (x + 54 * a, y + 54 * a), RED, 7)
    if b > 0: line(fr, (x + 54, y), (x + 54 - 54 * b, y + 54 * b), RED, 7)

def v_voyage(fr, t):
    appear(fr, T("FOUR WEEKS EARLIER", 34, DIM, MONO, 8), 400, t, 100.2, 0.5)
    appear(fr, T("NEW YORK", 128, CREAM, BASK, 6), 480, t, 100.9, 0.5)
    k = clamp((t - 101.6) / 1.2)
    for i in range(int(7 * k)):
        line(fr, (CX, 670 + i * 22), (CX, 670 + i * 22 + 12), RED, 4)
    if k >= 1:
        line(fr, (CX - 16, 812), (CX, 832), RED, 4); line(fr, (CX + 16, 812), (CX, 832), RED, 4)
    appear(fr, T("GENOA", 128, CREAM, BASK, 6), 850, t, 102.6, 0.5)
    appear(fr, T("Sailed November 7, 1872", 50, DIM, SERIF_I), 1020, t, 103.2, 0.6)
    kl = ramp(t, 104.9, 0.6)
    line(fr, (CX - 380 * kl, 1150), (CX + 380 * kl, 1150), (90, 110, 128), 2)
    appear(fr, T("HER CAPTAIN", 34, DIM, MONO, 8), 1200, t, 105.0, 0.5)
    appear(fr, T("BENJAMIN BRIGGS", 96, CREAM, BASK, 4), 1260, t, 105.4, 0.5)
    appear(fr, T("brought his wife and daughter aboard", 50, CREAM, SERIF_I), 1400, t, 107.0, 0.6)

def v_gratia(fr, t):
    appear(fr, T("ANOTHER SHIP", 34, DIM, MONO, 8), 400, t, 110.2, 0.5)
    appear(fr, T("DEI GRATIA", 140, CREAM, BASK, 6), 460, t, 110.9, 0.5)
    appear(fr, T("spots her on the horizon", 54, DIM, SERIF_I), 650, t, 112.4, 0.6)
    waves(fr, t, 905, rows=2, gap=30, amp=5, color=(34, 50, 68))
    ship(fr, SHIP_XS, t * 0.8, CX + 250, 915, 0.75 * ramp(t, 112.2, 0.9))
    waves(fr, t, 1150, rows=5, gap=40, color=(46, 68, 90))
    ship(fr, SHIP_FLIP, t + 2, CX - 200 + (t - 117) * 9, 1165, ramp(t, 110.6, 0.9))
    appear(fr, T("NO ONE ON DECK.", 80, CREAM, BASK, 4), 1330, t, 115.0, 0.45)
    appear(fr, T("NO ONE AT THE WHEEL.", 80, CREAM, BASK, 4), 1430, t, 117.5, 0.45)
    appear(fr, T("So the captain sends men across.", 50, DIM, SERIF_I), 1550, t, 120.0, 0.6)

WRONG = [(134.0, "3.5 FEET", "OF WATER IN THE HOLD"), (139.0, "A PUMP", "ONE OF TWO, TAKEN APART"), (143.5, "INSTRUMENTS", "THE CAPTAIN'S, MISSING")]
def v_wrong(fr, t):
    appear(fr, T("BUT", 34, DIM, MONO, 9), 400, t, 130.2, 0.4)
    appear(fr, T("Some things are wrong.", 80, RED, SERIF_I), 470, t, 130.4, 0.6)
    kl = ramp(t, 132.2, 0.7)
    line(fr, (CX - 380 * kl, 640), (CX + 380 * kl, 640), (90, 110, 128), 2)
    for i, (t0, big, small) in enumerate(WRONG):
        y = 720 + i * 280
        k = ramp(t, t0 + 0.05, 0.5)
        if k <= 0: continue
        b = T(big, 112 if i < 2 else 92, CREAM, BASK, 4); s = T(small, 36, DIM, MONO, 4)
        blit(fr, b, 250, y + (1 - k) * 28 + (0 if i < 2 else 16), k)
        blit(fr, s, 254, y + 150 + (1 - k) * 28, k)
        cross(fr, 126, y + 50, clamp((t - t0 - 0.5) / 0.45))

def v_santa(fr, t):
    k = ramp(t, 150.1, 0.7)
    blit(fr, R.MAP, 0, R.MAPY - 20, k)
    line(fr, (0, R.MAPY - 20), (W * k, R.MAPY - 20), (90, 110, 128), 1); line(fr, (0, R.MAPY + R.MAPH + 20), (W * k, R.MAPY + R.MAPH + 20), (90, 110, 128), 1)
    appear(fr, T("6 MILES", 150, CREAM, BASK, 6), 330, t, 150.5, 0.5)
    appear(fr, T("FROM SANTA MARIA", 44, CREAM, MONO, 8), 510, t, 152.6, 0.6)
    sx, sy = R.geo(36.97, -25.1); fx, fy = R.geo(*R.FOUND)
    kp = ramp(t, 153.0, 0.4)
    if kp > 0:
        pulse = (t - 153.0) % 1.5 / 1.5
        cv2.circle(fr, (int(sx), int(sy)), 16, RED, 3, cv2.LINE_AA)
        ov = fr.copy(); cv2.circle(ov, (int(sx), int(sy)), int(18 + 50 * pulse), RED, 2, cv2.LINE_AA)
        cv2.addWeighted(ov, (1 - pulse) * 0.8 * kp, fr, 1 - (1 - pulse) * 0.8 * kp, 0, fr)
        put(fr, T("LAST ENTRY, NOV. 25", 26, CREAM, MONO_B, 3), sy + 40, kp, cx=sx + 60)
    kr = clamp((t - 157.6) / 2.0); segs = 22
    for i in range(int(segs * kr)):
        a, b = i / segs, (i + 0.55) / segs
        line(fr, (sx + (fx - sx) * a, sy + (fy - sy) * a), (sx + (fx - sx) * b, sy + (fy - sy) * b), RED, 4)
    kx = ramp(t, 159.6, 0.35)
    if kx > 0:
        r = 22 + (1 - kx) * 40
        line(fr, (fx - r, fy - r), (fx + r, fy + r), RED, 6, kx); line(fr, (fx - r, fy + r), (fx + r, fy - r), RED, 6, kx)
        put(fr, T("FOUND, DEC. 4", 26, CREAM, MONO_B, 3), fy - 86, kx, cx=fx)
    appear(fr, T("400 MILES", 120, CREAM, BASK, 6), R.MAPY + R.MAPH + 60, t, 158.6, 0.5)
    appear(fr, T("drifted since that entry", 54, DIM, SERIF_I), R.MAPY + R.MAPH + 220, t, 160.0, 0.6)

def v_court(fr, t):
    appear(fr, T("THE INQUIRY", 34, DIM, MONO, 8), 400, t, 170.2, 0.5)
    appear(fr, T("GIBRALTAR", 140, CREAM, BASK, 6), 460, t, 170.5, 0.5)
    appear(fr, T("A court spent three months", 58, CREAM, SERIF_I), 650, t, 171.6, 0.6)
    appear(fr, T("searching for a crime.", 58, CREAM, SERIF_I), 730, t, 173.0, 0.6)
    k = ramp(t, 176.0, 0.45)
    put(fr, T("NO EVIDENCE.", 120, RED, BASK, 4), 850, k, rise=(1 - k) * 30)
    kl = ramp(t, 178.6, 0.6)
    line(fr, (CX - 380 * kl, 1040), (CX + 380 * kl, 1040), (90, 110, 128), 2)
    for t0, ts, y, big, small in [(179.5, 181.0, 1090, "PIRATES?", "they would have taken the cargo"), (184.0, 186.0, 1320, "MUTINY?", "no signs of a struggle")]:
        k = ramp(t, t0, 0.45)
        if k <= 0: continue
        b = T(big, 108, CREAM, BASK, 5)
        put(fr, b, y, k, rise=(1 - k) * 28)
        appear(fr, T(small, 48, DIM, SERIF_I), y + 140, t, ts, 0.5)
        strike(fr, b, y, ramp(t, ts + 0.2, 0.4))

def v_fumes(fr, t):
    appear(fr, T("THEORY ONE", 34, DIM, MONO, 9), 400, t, 190.2, 0.5)
    b = T("THE ALCOHOL", 124, CREAM, BASK, 4)
    k = ramp(t, 190.6, 0.5)
    put(fr, b, 470, k, rise=(1 - k) * 30)
    appear(fr, T("leaking fumes,", 64, CREAM, SERIF_I), 660, t, 193.2, 0.6)
    appear(fr, T("and the fear of an explosion.", 64, CREAM, SERIF_I), 750, t, 194.4, 0.6)
    kl = ramp(t, 197.2, 0.6)
    line(fr, (CX - 380 * kl, 900), (CX + 380 * kl, 900), (90, 110, 128), 2)
    appear(fr, T("BUT", 34, DIM, MONO, 9), 950, t, 197.4, 0.4)
    appear(fr, T("THE HATCH WAS SEALED", 78, CREAM, BASK, 4), 1010, t, 197.9, 0.5)
    appear(fr, T("NO ONE SMELLED FUMES", 78, CREAM, BASK, 4), 1120, t, 200.4, 0.5)
    strike(fr, b, 470, ramp(t, 201.8, 0.5))

def little_boat(fr, cx, cy, op):
    if op <= 0.01: return
    pts = np.array([[cx - 46, cy - 12], [cx + 46, cy - 12], [cx + 34, cy + 10], [cx - 34, cy + 10]], np.int32)
    ov = fr.copy(); cv2.fillPoly(ov, [pts], CREAM, cv2.LINE_AA)
    cv2.addWeighted(ov, op, fr, 1 - op, 0, fr)

def v_pump(fr, t):
    appear(fr, T("THEORY TWO", 34, DIM, MONO, 9), 400, t, 210.2, 0.5)
    k = ramp(t, 210.6, 0.5)
    put(fr, T("THE PUMP", 150, CREAM, BASK, 6), 460, k, rise=(1 - k) * 30)
    appear(fr, T("If it was clogged,", 62, CREAM, SERIF_I), 680, t, 214.5, 0.6)
    appear(fr, T("the captain could not know", 62, CREAM, SERIF_I), 765, t, 216.0, 0.6)
    appear(fr, T("how much water was in the hold.", 62, CREAM, SERIF_I), 850, t, 217.6, 0.6)
    appear(fr, T("TWO WEEKS OF STORMS", 34, DIM, MONO, 7), 990, t, 220.6, 0.5)
    appear(fr, T("LAND IN SIGHT", 34, DIM, MONO, 7), 1045, t, 223.0, 0.5)
    ks = ramp(t, 220.4, 1.0)
    waves(fr, t, 1560, rows=4, gap=40, color=(40, 58, 78))
    ship(fr, R.SHIP_SM, t, CX + 110 + (t - 225) * 12, 1580, 0.8 * ks)
    kb = clamp((t - 225.2) / 3.0)
    if kb > 0:
        fade = 1 - clamp((t - 230.2) / 2.0)
        little_boat(fr, CX + 40 - 330 * ease(kb), 1590 + 5 * np.sin(t * 2.1), 0.95 * min(1, kb * 4) * fade)
    appear(fr, T("They never reached the shore.", 58, CREAM, SERIF_I), 1110, t, 229.6, 0.7)

def v_proven(fr, t):
    waves(fr, t, 1380, rows=6, gap=44, color=(34, 50, 68))
    appear(fr, T("NO ONE HAS EVER", 100, CREAM, BASK, 5), 640, t, 240.3, 0.5)
    k = ramp(t, 241.3, 0.5)
    put(fr, T("PROVEN", 190, RED, BASK, 8), 760, k, rise=(1 - k) * 30)
    appear(fr, T("WHAT HAPPENED.", 100, CREAM, BASK, 5), 990, t, 242.2, 0.5)

R.SCENES += [(100.0, 110.0, v_voyage), (110.0, 124.0, v_gratia), (130.0, 150.0, v_wrong), (150.0, 164.0, v_santa),
             (170.0, 190.0, v_court), (190.0, 206.0, v_fumes), (210.0, 236.0, v_pump), (240.0, 246.0, v_proven)]

# narration units in spoken order: (text, virtual start, virtual end)
UNITS = [
 ("December fourth, 1872.", 0.12, 3.48), ("Four hundred miles east of the Azores, a ship is drifting under partial sail.", 4.98, 10.69),
 ("Her name is Mary Celeste.", 12.47, 14.64),
 ("Four weeks earlier, she left New York, bound for Genoa, Italy.", 100.3, 104.2), ("Her captain, Benjamin Briggs, trusted her enough to bring his family.", 105.0, 108.6),
 ("Now another ship, the Dei Gratia, spots her on the horizon.", 110.3, 114.0), ("No one is on deck.", 115.0, 116.6), ("No one is at the wheel.", 117.5, 119.2),
 ("So the captain sends men across.", 120.0, 123.0),
 ("The men who board her find no one.", 16.08, 19.11), ("Not the captain.", 20.64, 21.54), ("Not his wife.", 22.87, 23.70),
 ("Not their two-year-old daughter.", 24.87, 26.75), ("Not one of the seven sailors.", 27.85, 29.53),
 ("The cargo is still in the hold: seventeen hundred barrels of alcohol.", 30.88, 38.74), ("Six months of food and water.", 39.76, 42.15),
 ("The crew's belongings, still in their bunks.", 43.53, 46.42),
 ("But some things are wrong.", 130.3, 132.6), ("There are three and a half feet of water in the hold.", 134.0, 137.6),
 ("One of the two pumps has been taken apart.", 139.0, 142.2), ("The captain's navigation instruments are missing.", 143.5, 147.2),
 ("And the only lifeboat is gone.", 48.07, 50.49), ("The final log entry is nine days old.", 52.83, 58.50),
 ("It places her six miles from the island of Santa Maria, in the Azores.", 150.3, 156.0), ("Since then, she has drifted four hundred miles.", 157.5, 162.0),
 ("Ten people left a sound ship in the middle of the Atlantic.", 59.88, 66.0), ("None of them was ever seen again.", 66.96, 69.47),
 ("In Gibraltar, a court spent three months searching for a crime.", 170.3, 174.6), ("It found no evidence of one.", 175.6, 178.2),
 ("Pirates would have taken the cargo.", 179.5, 182.6), ("A mutiny would have left signs of a struggle.", 184.0, 188.0),
 ("One theory blames the alcohol: leaking fumes, and the fear of an explosion.", 190.3, 196.2), ("But the hatch was sealed, and no one smelled fumes.", 197.5, 203.4),
 ("A modern investigation points to the pump.", 210.3, 213.6), ("If it was clogged, the captain could not know how much water was in the hold.", 214.5, 219.6),
 ("After two weeks of storms, with land in sight, he may have ordered everyone into the lifeboat.", 220.5, 228.2),
 ("If so, they never reached the shore.", 229.5, 233.2), ("No one has ever proven what happened.", 240.3, 244.2),
 ("So why would you abandon a ship that wasn't sinking?", 71.40, 77.63),
]

def scene_of(v):
    for a, b, _ in R.SCENES:
        if a <= v <= b: return (a, b)
    raise ValueError(v)

def align(silences, total):
    """Pick len(UNITS)-1 pauses as unit boundaries: fit unit durations to text length, prefer long pauses."""
    K, M = len(UNITS), len(silences)
    chars = np.array([len(u[0]) for u in UNITS], float)
    speech = total - sum(e - s for s, e in silences)
    rate = speech / chars.sum()
    INF = 1e18
    cost = np.full((K, M + 1), INF); back = np.zeros((K, M + 1), int)
    # state (k, j): unit k ends at silence j (j==M means end of audio); unit k starts at end of previous chosen silence
    def seg(i, j):  # i = index of silence before unit (-1 = start), j = silence after (M = end)
        st = 0.0 if i < 0 else silences[i][1]; en = total if j == M else silences[j][0]
        inner = sum(e - s for s, e in silences[i + 1:j])
        return en - st - inner * 0.6
    for j in range(M + 1):
        cost[0, j] = (seg(-1, j) - rate * chars[0]) ** 2 - (0 if j == M else 0.8 * (silences[j][1] - silences[j][0]))
    for k in range(1, K):
        for j in range(k, M + 1):
            for i in range(k - 1, j):
                c = cost[k - 1, i]
                if c >= INF: continue
                c += (seg(i, j) - rate * chars[k]) ** 2 - (0 if j == M else 0.8 * (silences[j][1] - silences[j][0]))
                if c < cost[k, j]: cost[k, j] = c; back[k, j] = i
    j = M; cuts = []
    for k in range(K - 1, 0, -1):
        j = back[k, j]; cuts.append(j)
    cuts = cuts[::-1]
    out = []; st = 0.0
    for k in range(K):
        en = total if k == K - 1 else silences[cuts[k]][0]
        out.append((round(st, 3), round(en, 3)))
        if k < K - 1: st = silences[cuts[k]][1]
    return out

def build_map(times, dur):
    pts = [(0.0, 0.0)]
    for k, ((rs, re), (_, vs, ve)) in enumerate(zip(times, UNITS)):
        if rs > pts[-1][0]: pts.append((rs, vs))
        pts.append((re, ve))
        if k + 1 < len(UNITS):
            nrs = times[k + 1][0]; nvs = UNITS[k + 1][1]
            a0, b0 = scene_of(ve); a1, b1 = scene_of(nvs)
            if (a0, b0) != (a1, b1):
                mid = (re + nrs) / 2
                pts.append((mid - 0.002, b0 - 0.001)); pts.append((mid, a1 + 0.001))
    last_re = times[-1][1]
    pts[-1] = (min(last_re, dur - 2.6), UNITS[-1][2])
    pts.append((dur, 80.0))
    xs = [p[0] for p in pts]
    assert all(xs[i] < xs[i + 1] for i in range(len(xs) - 1)), "real times must increase"
    return pts

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        out = sys.argv[2]
        for s in sys.argv[3:]:
            t = float(s); Image.fromarray(R.frame_at(t)).resize((432, 768), Image.LANCZOS).save(f"{out}/v_{t:06.2f}.jpg", quality=85)
    elif mode == "align":
        sil = json.load(open(sys.argv[2])); total = float(sys.argv[3]); dur = float(sys.argv[4])
        times = align([tuple(x) for x in sil], total)
        for (rs, re), u in zip(times, UNITS): print(f"{rs:7.2f}-{re:7.2f} {re - rs:5.2f}s {len(u[0]) / (re - rs):5.1f}c/s  {u[0][:60]}")
        json.dump({"dur": dur, "pts": build_map(times, dur)}, open(sys.argv[5], "w"))
    else:
        out = sys.argv[2]; tmp = out.replace(".mp4", ".part.mp4")
        mp = json.load(open(sys.argv[3])); xs = [q[0] for q in mp["pts"]]; ys = [q[1] for q in mp["pts"]]
        n = int(mp["dur"] * R.FPS)
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(R.FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(R.frame_at(float(np.interp(i / R.FPS, xs, ys))).tobytes())
            if i % 600 == 0: print(i, n, flush=True)
        p.stdin.close()
        if p.wait() == 0: os.replace(tmp, out); print("done", out)
        else: sys.exit("ffmpeg failed")
