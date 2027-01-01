#!/usr/bin/env python3
"""Episode 11 picture preparation (kept for the record; run once).
Each Met original is cropped to 9:16 (never stretched) and printed in one dark green ink, the colour of the episode's
three woodcut-style illustrations, so photographs, paintings, drawings and museum objects read as one film. Where a
crop is shorter than 9:16 a plain band in the tone of its own top edge is added above, so the lettering clears the
picture. Nothing inside a picture is redrawn. The three AI illustrations are only converted to JPEG.
    python3 tools/prep_ep11.py ORIGINALS_DIR [name ...]
"""
import sys, os, numpy as np, cv2
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "ep11")
INK = np.float32([168, 196, 128])       # highlight colour (R, G, B): the green of the illustrations' ink
# name: (source file stem, (x0, y0, x1, y1) as fractions of the original, share of the original colour kept)
JOBS = {
    "cloth":    ("447971", (0.170, 0.020, 0.730, 0.950), 0.10),
    "table":    ("364390", (0.280, 0.060, 0.900, 0.985), 0.00),
    "scribe":   ("922500", (0.100, 0.060, 0.900, 1.000), 0.12),
    "gate":     ("265803", (0.040, 0.030, 0.620, 0.880), 0.00),
    "harvest":  ("435809", (0.000, 0.000, 0.420, 1.000), 0.15),
    "knight":   ("464233", (0.220, 0.000, 0.780, 1.000), 0.10),
    "bread":    ("436305", (0.420, 0.000, 0.985, 1.000), 0.15),
    "beans":    ("285463", (0.330, 0.300, 0.860, 0.950), 0.00),
    "abbey":    ("270827", (0.400, 0.030, 0.985, 0.930), 0.00),
    "dusk":     ("437191", (0.300, 0.010, 0.700, 0.990), 0.18),
    "woods":    ("13313",  (0.140, 0.020, 0.780, 0.970), 0.18),
    "herd":     ("436064", (0.450, 0.010, 0.930, 0.990), 0.15),
    "cave":     ("436023", (0.430, 0.010, 0.830, 0.990), 0.15),
    "flemish":  ("459285", (0.300, 0.030, 0.720, 0.970), 0.00),
    "rider":    ("468633", (0.220, 0.020, 0.780, 1.000), 0.10),
    "tower":    ("362646", (0.150, 0.010, 0.680, 0.890), 0.00),
    "writing":  ("464421", (0.200, 0.360, 0.740, 0.985), 0.12),
}
AI = {"children": "ai_children", "pit": "ai_pit", "girl": "ai_girl"}
only = sys.argv[2:]
for name, stem in AI.items():
    if only and name not in only: continue
    im = cv2.imread(os.path.join(SRC, stem + ".png"), cv2.IMREAD_COLOR)
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), im, [cv2.IMWRITE_JPEG_QUALITY, 93]); print(name, im.shape[1], im.shape[0])
for name, (stem, (x0, y0, x1, y1), keep) in JOBS.items():
    if only and name not in only: continue
    f = os.path.join(SRC, stem + ".jpg")
    if not os.path.exists(f): print(name, "missing"); continue
    im = cv2.imread(f, cv2.IMREAD_COLOR).astype(np.float32); h, w = im.shape[:2]
    im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; ch, cw = im.shape[:2]
    need = int(round(cw * 16 / 9))
    if ch < need - 8:                   # band above, in the tone of the crop's own top edge
        top = need - ch
        tone = np.median(im[:max(8, ch // 40)].reshape(-1, 3), axis=0)
        band = np.ones((top, cw, 3), np.float32) * tone
        k = min(160, ch // 8); a = np.linspace(0, 1, k, dtype=np.float32)[:, None, None]
        im[:k] = tone * (1 - a) + im[:k] * a
        im = np.vstack([band, im])
        im += np.random.default_rng(11).normal(0, 1.2, im.shape).astype(np.float32)
    elif ch > need + 8:                 # trim the bottom to 9:16
        im = im[:need]
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None]
    duo = g / 255.0 * INK[::-1]
    im = im * keep * 0.8 + duo * (1 - keep)
    if im.shape[0] > 3200: im = cv2.resize(im, (int(im.shape[1] * 3200 / im.shape[0]), 3200), interpolation=cv2.INTER_AREA)
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(name, im.shape[1], im.shape[0])
