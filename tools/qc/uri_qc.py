#!/usr/bin/env python3
"""URI executable QC — technical pre-screen for generated images.

Checks what a script can honestly check: file integrity, dimensions/aspect,
sharpness/blur estimate, oversharpening halos, colour statistics, clipping.
It does NOT judge realism, anatomy, or plausibility — that is human review
(core/quality-control.md). Stdlib + Pillow only.

Usage: python3 uri_qc.py image1.jpg [image2.png ...] [--json]
"""
import json, math, sys
from PIL import Image

def laplacian_variance(gray):
    w, h = gray.size
    px = gray.load()
    vals = []
    step = 2 if w * h > 2_000_000 else 1
    for y in range(1, h - 1, step):
        for x in range(1, w - 1, step):
            vals.append(px[x-1, y] + px[x+1, y] + px[x, y-1] + px[x, y+1] - 4 * px[x, y])
    if not vals:
        return 0.0
    mean = sum(vals) / len(vals)
    return sum((v - mean) ** 2 for v in vals) / len(vals)

def check(path):
    r = {"file": path}
    try:
        im = Image.open(path); im.verify()
        im = Image.open(path).convert("RGB")
    except Exception as e:
        r.update(ok=False, error=f"unreadable/corrupt: {e}")
        return r
    w, h = im.size
    r.update(ok=True, width=w, height=h, megapixels=round(w*h/1e6, 2),
             aspect=round(w/h, 3))
    small = im.copy(); small.thumbnail((800, 800))
    gray = small.convert("L")
    lv = laplacian_variance(gray)
    r["sharpness_laplacian_var"] = round(lv, 1)
    r["sharpness_note"] = ("very soft / possibly blurred" if lv < 60 else
                           "soft" if lv < 200 else "normal detail" if lv < 2500
                           else "extremely high-frequency — check for oversharpening/noise")
    hist = gray.histogram()
    total = sum(hist)
    r["clipped_black_pct"] = round(100 * sum(hist[:4]) / total, 2)
    r["clipped_white_pct"] = round(100 * sum(hist[252:]) / total, 2)
    px = list(small.getdata())
    n = len(px)
    means = [sum(c[i] for c in px) / n for i in range(3)]
    r["mean_rgb"] = [round(m, 1) for m in means]
    sat = []
    for rr, gg, bb in px[::7]:
        mx, mn = max(rr, gg, bb), min(rr, gg, bb)
        sat.append(0 if mx == 0 else (mx - mn) / mx)
    r["mean_saturation"] = round(sum(sat) / len(sat), 3)
    r["saturation_note"] = ("muted" if r["mean_saturation"] < 0.25 else
                            "natural range" if r["mean_saturation"] < 0.5
                            else "high — check for AI oversaturation")
    flags = []
    if min(w, h) < 720: flags.append("short side <720px — low resolution for hero use")
    if r["clipped_white_pct"] > 5: flags.append("highlight clipping >5%")
    if r["clipped_black_pct"] > 5: flags.append("shadow clipping >5%")
    if lv >= 2500: flags.append("possible oversharpening")
    r["flags"] = flags or ["none"]
    r["human_review_required"] = ("anatomy, plausibility, lighting consistency, "
                                  "text legibility — not checked by this tool")
    return r

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--json"]
    if not args:
        print(__doc__); sys.exit(2)
    results = [check(a) for a in args]
    if "--json" in sys.argv:
        print(json.dumps(results, indent=2))
    else:
        for r in results:
            print(json.dumps(r, indent=2))
