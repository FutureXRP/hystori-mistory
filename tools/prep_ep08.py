#!/usr/bin/env python3
"""Episode 8 picture preparation (kept for the record; run once).
Each Met original is cropped (never stretched), pulled toward one sepia tone, and where the lettering needs room a band
of the picture's own paper or background tone is added above the crop. Nothing inside a picture is redrawn.
    python3 tools/prep_ep08.py ORIGINALS_DIR
"""
import sys, os, numpy as np, cv2
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "ep08")
TINT = np.float32([1.00, 0.92, 0.78])   # warm paper
# name: (met id, (x0, y0, x1, y1) as fractions of the original, saturation kept)
JOBS = {
    "books":      (286175, (0.08, 0.20, 0.94, 0.97), 0.30),
    "box":        (468379, (0.00, 0.00, 1.00, 1.00), 0.45),
    "medal":      (855396, (0.00, 0.04, 1.00, 1.00), 0.45),
    "villa":      (702013, (0.40, 0.115, 0.925, 0.775), 0.25),
    "herbal":     (343820, (0.30, 0.02, 0.97, 0.98), 0.40),
    "plants":     (343821, (0.50, 0.03, 0.93, 0.72), 0.50),
    "astrolabe":  (923639, (0.00, 0.04, 1.00, 1.00), 0.45),
    "jar":        (463086, (0.00, 0.12, 1.00, 1.00), 0.45),
    "prague":     (360666, (0.00, 0.30, 0.46, 0.93), 0.25),
    "rudolf":     (358365, (0.13, 0.17, 0.87, 0.74), 0.25),
    "writer":     (397017, (0.04, 0.03, 0.96, 0.92), 0.25),
    "script":     (354234, (0.07, 0.06, 0.62, 0.62), 0.30),
    "quill":      (435904, (0.20, 0.03, 0.88, 0.97), 0.40),
    "page":       (365313, (0.07, 0.06, 0.50, 0.64), 0.30),
    "study":      (336229, (0.03, 0.02, 0.97, 0.98), 0.25),
    "reader":     (269086, (0.04, 0.11, 0.96, 0.86), 0.30),
    "library":    (426446, (0.22, 0.14, 0.76, 0.885), 0.25),
}
only = sys.argv[2:]
for name, (mid, (x0, y0, x1, y1), sat) in JOBS.items():
    if only and name not in only: continue
    im = cv2.imread(os.path.join(SRC, f"{mid}.jpg"), cv2.IMREAD_COLOR).astype(np.float32); h, w = im.shape[:2]
    im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; ch, cw = im.shape[:2]
    need = int(round(cw * 16 / 9))
    if ch < need:                       # band above, in the tone of the crop's own top edge
        top = need - ch
        tone = np.median(im[:max(8, ch // 40)].reshape(-1, 3), axis=0)
        band = np.ones((top, cw, 3), np.float32) * tone
        f = min(120, ch // 8); a = np.linspace(0, 1, f, dtype=np.float32)[:, None, None]
        im[:f] = tone * (1 - a) + im[:f] * a   # ease the join
        im = np.vstack([band, im])
        im += np.random.default_rng(8).normal(0, 1.2, im.shape).astype(np.float32)   # paper grain so the band is not flat
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None]
    im = im * sat + g * (1 - sat)
    im = im * TINT[::-1]
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(name, im.shape[1], im.shape[0])
