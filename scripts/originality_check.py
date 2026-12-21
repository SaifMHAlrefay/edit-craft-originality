#!/usr/bin/env python3
"""Originality check for clips, reposts, compilations, faceless and AI posts (2026 rules).
Answer flags about what you added; get a per-platform risk read. Heuristic — not a ruling.

    python originality_check.py --source clip --added narration,recut,context --watermark no --permission yes
    python originality_check.py --selftest
"""
import argparse
import json
import sys

STRONG = {"narration": 3, "commentary": 3, "own_footage": 3, "analysis": 3, "original_script": 3,
          "recut": 2, "context": 2, "ranking": 2, "payoff_explanation": 2}
WEAK = {"captions": 0.5, "title_card": 0.5, "music": 0.25, "border": 0, "speed": 0, "zoom": 0, "filter": 0,
        "mirror": 0, "credit": 0, "split_screen": 0, "reaction_only": 0, "slideshow": 0}


def check(source, added, watermark=False, permission=False, ai_realistic=False, ai_labelled=False, template_same=False):
    added = [a.strip().lower() for a in added if a.strip()]
    unknown = [a for a in added if a not in STRONG and a not in WEAK]
    score = sum(STRONG.get(a, 0) + WEAK.get(a, 0) for a in added)
    strong = [a for a in added if a in STRONG]
    issues = []
    if source == "own":
        score += 5
    if watermark:
        issues.append("another platform's watermark/logo visible — TikTok names this as unoriginal; remove by sourcing the original upload")
    if source != "own" and not strong:
        issues.append("no substantive layer added (border/speed/zoom/credit don't count) — add narration, re-cut structure, context or analysis")
    if source in ("clip", "repost", "compilation") and not permission:
        issues.append("no permission/licence recorded — copyright claims and repost penalties are likely")
    if ai_realistic and not ai_labelled:
        issues.append("realistic AI without label — label it (Meta: ineligible for recommendations from 2 Dec 2026)")
    if template_same:
        issues.append("same template every post — risks YouTube 'inauthentic/mass-produced' and looks low-effort; vary format")
    level = "likely eligible" if score >= 5 and not issues else ("borderline" if score >= 3 and not watermark else "at risk")
    per = {
        "tiktok": "at risk" if watermark or (source != "own" and not strong) else level,
        "instagram": "at risk (repost/aggregator)" if source in ("repost",) and len(strong) < 2 else level,
        "youtube": "at risk (reused/inauthentic)" if (source != "own" and score < 5) or template_same else level,
    }
    return {"score": score, "strong_layers": strong, "overall": level, "per_platform": per, "issues": issues,
            "unknown_layers": unknown, "note": "Heuristic aid. Platforms decide; appeal via analytics if flagged."}


def selftest():
    good = check("clip", ["narration", "recut", "context", "captions"], watermark=False, permission=True)
    assert good["overall"] == "likely eligible" and not good["issues"], good
    bad = check("repost", ["border", "speed", "credit"], watermark=True, permission=False)
    assert bad["overall"] == "at risk" and len(bad["issues"]) >= 3, bad
    ai = check("ai", ["original_script", "captions"], ai_realistic=True, ai_labelled=False)
    assert any("AI" in i for i in ai["issues"])
    print("selftest ok: narrated re-cut clip eligible; watermarked bordered repost at risk; unlabeled AI flagged")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--source", choices=["own", "clip", "repost", "compilation", "ai", "faceless"], default="clip")
    ap.add_argument("--added", default="", help="comma list: " + ",".join(list(STRONG) + list(WEAK)))
    ap.add_argument("--watermark", choices=["yes", "no"], default="no")
    ap.add_argument("--permission", choices=["yes", "no"], default="no")
    ap.add_argument("--ai-realistic", action="store_true"); ap.add_argument("--ai-labelled", action="store_true")
    ap.add_argument("--template-same", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.added:
        return selftest()
    print(json.dumps(check(a.source, a.added.split(","), a.watermark == "yes", a.permission == "yes",
                           a.ai_realistic, a.ai_labelled, a.template_same), indent=2))


if __name__ == "__main__":
    sys.exit(main())
