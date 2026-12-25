#!/usr/bin/env python3
"""Episode 6 picture preparation (kept for the record; run once).
Each Met original is cropped (never stretched), pulled toward one sepia tone, and where the lettering needs room a band
of the picture's own paper or background tone is added above the crop. Nothing inside a picture is redrawn.
    python3 tools/prep_ep06.py ORIGINALS_DIR
"""
import sys, os, numpy as np, cv2
SRC = sys.argv[1]; OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "images", "ep06")
TINT = np.float32([1.00, 0.92, 0.78])   # warm paper
# name: (met id, (x0, y0, x1, y1) as fractions of the original, band above as a fraction of the crop's width, saturation kept)
JOBS = {
    "tower":      (361561, (0.20, 0.135, 0.62, 0.955), None, 0.25),
    "coin":       (462738, (0.00, 0.00, 1.00, 1.00), None, 0.55),
    "medal":      (659083, (0.18, 0.10, 0.84, 0.95), None, 0.45),
    "york":       (335829, (0.07, 0.06, 0.96, 0.93), None, 0.35),
    "map":        (361738, (0.20, 0.03, 0.62, 0.97), None, 0.25),
    "abbey":      (360613, (0.58, 0.27, 0.97, 0.93), None, 0.25),
    "chronicle":  (811798, (0.245, 0.00, 0.752, 1.00), None, 0.55),
    "coronation": (361499, (0.314, 0.07, 0.686, 0.89), None, 0.25),
    "play":       (431187, (0.03, 0.10, 0.62, 0.98), None, 0.25),
    "glass":      (198898, (0.10, 0.08, 0.90, 1.00), None, 0.55),
    "skull":      (336220, (0.13, 0.04, 0.81, 0.94), None, 0.25),
    "charles":    (226425, (0.20, 0.12, 0.80, 0.835), None, 0.40),
    "urn":        (398995, (0.19, 0.13, 0.77, 0.795), None, 0.35),
    "front":      (289171, (0.30, 0.10, 0.72, 0.885), None, 0.30),
    "henry":      (382502, (0.12, 0.05, 0.88, 0.85), None, 0.45),
}
for name, (mid, (x0, y0, x1, y1), _, sat) in JOBS.items():
    im = cv2.imread(os.path.join(SRC, f"{mid}.jpg"), cv2.IMREAD_COLOR).astype(np.float32); h, w = im.shape[:2]
    im = im[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)]; ch, cw = im.shape[:2]
    need = int(round(cw * 16 / 9))
    if ch < need:                       # band above, in the tone of the crop's own top edge
        if name == "coin": top = (need - ch) * 3 // 4
        else: top = need - ch
        tone = np.median(im[:max(8, ch // 40)].reshape(-1, 3), axis=0)
        band = np.ones((top, cw, 3), np.float32) * tone
        f = min(120, ch // 8); a = np.linspace(0, 1, f, dtype=np.float32)[:, None, None]
        im[:f] = tone * (1 - a) + im[:f] * a   # ease the join
        im = np.vstack([band, im])
        if name == "coin":
            bt = np.median(im[-max(8, ch // 40):].reshape(-1, 3), axis=0)
            im = np.vstack([im, np.ones((need - im.shape[0], cw, 3), np.float32) * bt])
        im += np.random.default_rng(6).normal(0, 1.2, im.shape).astype(np.float32)   # paper grain so the band is not flat
    g = cv2.cvtColor(np.clip(im, 0, 255).astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None]
    im = im * sat + g * (1 - sat)
    im = im * TINT[::-1]
    cv2.imwrite(os.path.join(OUT, name + ".jpg"), np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    print(name, im.shape[1], im.shape[0])
