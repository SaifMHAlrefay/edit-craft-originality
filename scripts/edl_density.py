#!/usr/bin/env python3
"""Cut density from a cut list: one cut time (s) per line, or "start,end" per shot.

    python edl_density.py cuts.txt --duration 30 --target-gap 3.5
    python edl_density.py --selftest
"""
import argparse
import json
import sys


def parse(text):
    cuts = set()
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        for p in line.replace(";", ",").split(","):
            p = p.strip()
            if p:
                cuts.add(round(float(p), 3))
    return sorted(cuts)


def analyse(cuts, duration=None, target_gap=3.5):
    cuts = sorted(c for c in cuts if c >= 0)
    end = duration or (cuts[-1] if cuts else 0)
    pts = sorted(set([0.0] + [c for c in cuts if c <= end] + [end]))
    gaps = [(pts[i], pts[i + 1], round(pts[i + 1] - pts[i], 2)) for i in range(len(pts) - 1)]
    windows = []
    t = 0.0
    while t < end:
        n = sum(1 for c in cuts if t < c <= min(t + 10, end))
        windows.append({"from": t, "to": min(t + 10, end), "cuts": n})
        t += 10
    longest = max(gaps, key=lambda g: g[2]) if gaps else (0, 0, 0)
    slow = [{"from": a, "to": b, "seconds": g} for a, b, g in gaps if g > target_gap]
    first_cut = next((c for c in cuts if c > 0), None)
    flags = []
    if first_cut is None or first_cut > 3.0:
        flags.append("no cut or visual change in the first 3 s — the hook frame must move or change")
    if slow:
        flags.append(f"{len(slow)} static stretch(es) over {target_gap}s — add a cut, zoom, B-roll or text pop")
    return {"duration_s": end, "cuts": len(cuts), "cuts_per_10s": round(10 * len(cuts) / end, 2) if end else 0,
            "avg_shot_s": round(end / max(len(gaps), 1), 2), "longest_static": {"from": longest[0], "to": longest[1], "seconds": longest[2]},
            "windows": windows, "slow_sections": slow, "flags": flags, "verdict": "pass" if not flags else "fix"}


def selftest():
    r = analyse(parse("1.5\n4.0\n6.5\n9.0\n11.8\n14.5\n17.0\n19.6\n22.0\n25.0\n28.0"), 30, 3.5)
    assert r["verdict"] == "pass" and r["cuts_per_10s"] > 3, r
    r2 = analyse(parse("0.5,8.0\n8.0,20.0"), 20, 3.5)
    assert r2["verdict"] == "fix" and r2["longest_static"]["seconds"] == 12.0, r2
    print("selftest ok: steady 2.5–3 s rhythm passes; 12 s static stretch flagged")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("cuts", nargs="?")
    ap.add_argument("--duration", type=float)
    ap.add_argument("--target-gap", type=float, default=3.5)
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.cuts:
        return selftest()
    print(json.dumps(analyse(parse(open(a.cuts).read()), a.duration, a.target_gap), indent=2))


if __name__ == "__main__":
    sys.exit(main())
