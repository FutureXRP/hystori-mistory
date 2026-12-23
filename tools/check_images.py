#!/usr/bin/env python3
"""No picture twice within 120 days (Matt, 2026-12-22). Run before rendering:

    python3 tools/check_images.py N            check episode N's rows in images/registry.csv
    python3 tools/check_images.py find ID ...  has this source id been used, and when?

Exit code 1 if an id (or an identical file) in episode N was used by another episode whose post date is within
120 days. The registry is the record: add a row for every image before you use it."""
import csv, sys, os, hashlib, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GAP = 120
rows = list(csv.DictReader(open(os.path.join(ROOT, "images", "registry.csv"))))
day = lambda s: datetime.date.fromisoformat(s)
def md5(p):
    p = os.path.join(ROOT, p)
    return hashlib.md5(open(p, "rb").read()).hexdigest() if os.path.exists(p) else None
if sys.argv[1] == "find":
    for i in sys.argv[2:]:
        hits = [r for r in rows if r["id"] == i]
        print(i, "->", ", ".join(f"episode {r['episode']} on {r['post_date']}" for r in hits) or "not used")
    sys.exit(0)
n = sys.argv[1]; mine = [r for r in rows if r["episode"] == n]; bad = 0
if not mine: sys.exit(f"episode {n} has no rows in images/registry.csv: add them first")
for r in mine:
    h = md5(r["file"])
    for o in rows:
        if o["episode"] == n: continue
        same = o["id"] == r["id"] or (h and h == md5(o["file"]))
        if same and abs((day(r["post_date"]) - day(o["post_date"])).days) < GAP:
            bad += 1; print(f"REUSED: {r['file']} is the picture episode {o['episode']} used on {o['post_date']} ({o['file']})")
print(f"episode {n}: {len(mine)} images, {bad} reused within {GAP} days")
sys.exit(1 if bad else 0)
