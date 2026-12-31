#!/usr/bin/env python3
"""Episode 10 picture preparation (kept for the record; run once).
Each Met original is cropped to 9:16 (never stretched) and pulled toward one cold blue-grey tone so photographs,
oil paintings, watercolours and drawings read as one film. Where a crop is shorter than 9:16 a plain band in the
tone of its own top edge is added above, so the lettering clears the picture. Nothing inside a picture is redrawn. The three AI illustrations get the same tone.
    python3 tools/prep_ep10.py ORIGINALS_DIR
"""
import sys, os, numpy as np, cv2
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "ep10")
TINT = np.float32([0.84, 0.93, 1.00])   # cold blue-grey (R, G, B)
# name: (source file stem, (x0, y0, x1, y1) as fractions of the original, saturation kept)
JOBS = {
    "pass":     ("286879", (0.520, 0.010, 0.950, 0.966), 0.12),
    "peak":     ("12786",  (0.420, 0.050, 0.950, 0.860), 0.25),
    "ascent":   ("283137", (0.030, 0.000, 0.970, 1.000), 0.12),
    "massif":   ("12298",  (0.100, 0.050, 0.780, 0.920), 0.20),
    "moon":     ("16577",  (0.220, 0.030, 0.660, 0.970), 0.30),
    "pines":    ("269561", (0.060, 0.010, 0.960, 0.985), 0.12),
    "gorge":    ("289465", (0.300, 0.030, 0.800, 0.900), 0.12),
    "boulders": ("436011", (0.500, 0.020, 0.960, 0.980), 0.25),
    "forest":   ("438816", (0.350, 0.030, 0.700, 0.960), 0.20),
    "storm":    ("438643", (0.420, 0.020, 0.980, 0.930), 0.25),
    "glacier":  ("269573", (0.200, 0.020, 0.850, 0.660), 0.12),
    "ice":      ("12102",  (0.250, 0.020, 0.850, 0.980), 0.20),
    "valley":   ("11327",  (0.000, 0.000, 0.550, 0.950), 0.20),
    "face":     ("12103",  (0.290, 0.120, 0.730, 0.760), 0.20),
    "tent":     ("ai_tent",   (0, 0, 1, 1), 0.30),
    "tracks":   ("ai_tracks", (0, 0, 1, 1), 0.30),
    "cedar":    ("ai_cedar",  (0, 0, 1, 1), 0.30),
}
only = sys.argv[2:]
for name, (stem, (x0, y0, x1, y1), sat) in JOBS.items():
    if only and name not in only: continue
    f = os.path.join(SRC, stem + ".jpg")
    if not os.path.exists(f): print(name, "missing"); continue
    im = cv2.imread(f, cv2.IMREAD_COLOR).astype(np.float32); h, w = im.shape[:2]
    im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; ch, cw = im.shape[:2]
    if name == "globe":                 # more of its own studio ground at the sides, so the globe sits lower and smaller
        k = 300; lt = np.median(im[:, :12].reshape(-1, 3), axis=0); rt = np.median(im[:, -12:].reshape(-1, 3), axis=0)
        a = np.linspace(0, 1, 100, dtype=np.float32)[None, :, None]
        im[:, :100] = lt * (1 - a) + im[:, :100] * a; im[:, -100:] = im[:, -100:] * (1 - a) + rt * a
        im = np.hstack([np.ones((ch, k, 3), np.float32) * lt, im, np.ones((ch, k, 3), np.float32) * rt]); cw += 2 * k
    need = int(round(cw * 16 / 9))
    if ch < need - 8:                   # band above, in the tone of the crop's own top edge
        top = need - ch
        tone = np.median(im[:max(8, ch // 40)].reshape(-1, 3), axis=0)
        band = np.ones((top, cw, 3), np.float32) * tone
        k = min(120, ch // 8); a = np.linspace(0, 1, k, dtype=np.float32)[:, None, None]
        im[:k] = tone * (1 - a) + im[:k] * a
        im = np.vstack([band, im])
        im += np.random.default_rng(10).normal(0, 1.2, im.shape).astype(np.float32)
    elif ch > need + 8:                 # trim the bottom to 9:16
        im = im[:need]
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None]
    im = (im * sat + g * (1 - sat)) * TINT[::-1]
    if im.shape[0] > 3200: im = cv2.resize(im, (int(im.shape[1] * 3200 / im.shape[0]), 3200), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(name, im.shape[1], im.shape[0])
