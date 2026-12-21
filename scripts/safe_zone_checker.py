#!/usr/bin/env python3
"""Check text/graphic boxes on a 1080x1920 frame against platform UI margins.

Boxes: JSON list of {"name", "x", "y", "w", "h"} in pixels (top-left origin), or --box name,x,y,w,h.

    python safe_zone_checker.py --platform universal --box hook,90,320,900,220 --box caption,140,1300,800,160
    python safe_zone_checker.py boxes.json --platform tiktok
    python safe_zone_checker.py --selftest
"""
import argparse
import json
import sys

W, H = 1080, 1920
# top, bottom, left, right margins in px (checked Dec 2026 — re-verify templates)
MARGINS = {
    "shorts": (288, 672, 48, 192),
    "tiktok": (240, 660, 120, 120),
    "reels": (269, 672, 65, 65),
    "universal": (288, 672, 120, 200),
}
# TikTok right-hand button column (approx.): x >= 780 from y >= 840
TIKTOK_BUTTONS = (780, 840, W, H - 660)


def overlap(a, b):
    ax0, ay0, ax1, ay1 = a
    bx0, by0, bx1, by1 = b
    return max(0, min(ax1, bx1) - max(ax0, bx0)) * max(0, min(ay1, by1) - max(ay0, by0))


def check(boxes, platform="universal"):
    t, b, l, r = MARGINS[platform]
    safe = (l, t, W - r, H - b)
    res = []
    for bx in boxes:
        rect = (bx["x"], bx["y"], bx["x"] + bx["w"], bx["y"] + bx["h"])
        area = bx["w"] * bx["h"]
        inside = overlap(rect, safe)
        issues = []
        if inside < area:
            if rect[1] < safe[1]: issues.append(f"top {safe[1]-rect[1]}px into top UI")
            if rect[3] > safe[3]: issues.append(f"bottom {rect[3]-safe[3]}px into caption/UI area")
            if rect[0] < safe[0]: issues.append(f"left {safe[0]-rect[0]}px outside")
            if rect[2] > safe[2]: issues.append(f"right {rect[2]-safe[2]}px into button column")
        if platform in ("tiktok", "universal") and overlap(rect, TIKTOK_BUTTONS) > 0:
            issues.append("overlaps TikTok button column")
        if rect[0] < 0 or rect[1] < 0 or rect[2] > W or rect[3] > H:
            issues.append("outside the frame")
        res.append({"name": bx.get("name", "box"), "inside_pct": round(100 * inside / area, 1) if area else 0,
                    "ok": not issues, "issues": issues})
    return {"platform": platform, "safe_rect_xyxy": safe, "boxes": res, "all_ok": all(x["ok"] for x in res)}


def selftest():
    ok = check([{"name": "hook", "x": 130, "y": 320, "w": 740, "h": 220}], "universal")
    assert ok["all_ok"], ok
    bad = check([{"name": "cap", "x": 60, "y": 1500, "w": 1000, "h": 200}], "universal")
    assert not bad["all_ok"] and any("caption" in i for i in bad["boxes"][0]["issues"])
    tk = check([{"name": "tag", "x": 800, "y": 1000, "w": 200, "h": 100}], "tiktok")
    assert any("button" in i for i in tk["boxes"][0]["issues"])
    print("selftest ok: upper-middle hook safe; low wide caption and right-side tag flagged")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("boxes", nargs="?")
    ap.add_argument("--box", action="append", default=[])
    ap.add_argument("--platform", choices=list(MARGINS), default="universal")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or (not a.boxes and not a.box):
        return selftest()
    boxes = json.load(open(a.boxes)) if a.boxes else []
    for s in a.box:
        n, x, y, w, h = s.split(",")
        boxes.append({"name": n, "x": int(x), "y": int(y), "w": int(w), "h": int(h)})
    print(json.dumps(check(boxes, a.platform), indent=2))


if __name__ == "__main__":
    sys.exit(main())
