#!/usr/bin/env python3
"""Episode 9 picture preparation (kept for the record; run once).
Each Met original is cropped to 9:16 (never stretched) and pulled toward one cold blue-grey tone so photographs,
oil studies and watercolours read as one film. The globe gets a band of its own studio background above the crop
so the lettering clears it. Nothing inside a picture is redrawn. The three AI illustrations get the same tone.
    python3 tools/prep_ep09.py ORIGINALS_DIR
"""
import sys, os, numpy as np, cv2
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "ep09")
TINT = np.float32([0.84, 0.93, 1.00])   # cold blue-grey (R, G, B)
# name: (source file stem, (x0, y0, x1, y1) as fractions of the original, saturation kept)
JOBS = {
    "sea":       ("283124", (0.200, 0.03, 0.628, 0.97), 0.15),
    "globe":     ("8487",   (0.000, 0.00, 1.000, 1.00), 0.25),
    "palms":     ("441364", (0.190, 0.03, 0.640, 0.97), 0.30),
    "horizon":   ("267425", (0.300, 0.04, 0.730, 0.96), 0.15),
    "clouds":    ("301885", (0.400, 0.08, 0.756, 0.92), 0.15),
    "shore":     ("11386",  (0.270, 0.03, 0.735, 0.97), 0.30),
    "surf":      ("436021", (0.300, 0.06, 0.700, 0.94), 0.30),
    "overcast":  ("286336", (0.060, 0.02, 0.413, 0.87), 0.15),
    "palm":      ("11131",  (0.420, 0.012, 0.934, 0.652), 0.30),
    "palmettos": ("12154",  (0.330, 0.02, 0.695, 0.98), 0.30),
    "rocks":     ("259897", (0.550, 0.07, 0.925, 0.96), 0.15),
    "search":    ("11138",  (0.400, 0.09, 0.748, 0.80), 0.30),
    "empty":     ("261937", (0.080, 0.03, 0.500, 0.98), 0.15),
    "plane":     ("ai_plane",  (0, 0, 1, 1), 0.30),
    "cutter":    ("ai_cutter", (0, 0, 1, 1), 0.30),
    "radio":     ("ai_radio",  (0, 0, 1, 1), 0.30),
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
        im += np.random.default_rng(9).normal(0, 1.2, im.shape).astype(np.float32)
    elif ch > need + 8:                 # trim the bottom to 9:16
        im = im[:need]
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None]
    im = (im * sat + g * (1 - sat)) * TINT[::-1]
    if im.shape[0] > 3200: im = cv2.resize(im, (int(im.shape[1] * 3200 / im.shape[0]), 3200), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(name, im.shape[1], im.shape[0])
