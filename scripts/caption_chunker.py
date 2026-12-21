#!/usr/bin/env python3
"""Split narration into short caption chunks with timings (SRT-ready).

    python caption_chunker.py script.txt --words 2 --wps 3.0 --srt out.srt
    python caption_chunker.py --selftest
"""
import argparse
import json
import re
import sys

STOP = {"the", "a", "an", "to", "of", "and", "or", "in", "on", "at", "for", "is", "it", "my", "your", "i"}


def chunk(text, words=2, wps=3.0, min_hold=0.35):
    toks = [w for w in re.findall(r"\S+", text)]
    out, t, i = [], 0.0, 0
    while i < len(toks):
        n = words
        # don't end a chunk on a dangling stopword if we can absorb the next word (max words+1)
        if i + n < len(toks) and toks[i + n - 1].lower().strip(".,!?") in STOP:
            n += 1
        group = toks[i:i + n]
        dur = max(len(group) / wps, min_hold)
        if re.search(r"[.!?]$", group[-1]):
            dur += 0.15  # breath at sentence end
        key = max(group, key=lambda w: (w.lower().strip(".,!?") not in STOP, len(w)))
        out.append({"start": round(t, 2), "end": round(t + dur, 2), "text": " ".join(group).upper(), "emphasis": key.strip(".,!?").upper()})
        t += dur
        i += n
    flags = [f"chunk {k+1} '{c['text']}' shows {c['end']-c['start']:.2f}s (<0.35s, hard to read)" for k, c in enumerate(out) if c["end"] - c["start"] < 0.35]
    return {"chunks": out, "duration_s": round(t, 1), "flags": flags}


def srt(chunks):
    def ts(s):
        ms = int(round(s * 1000))
        h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
        return f"{h:02}:{m:02}:{sec:02},{ms:03}"
    return "\n".join(f"{i}\n{ts(c['start'])} --> {ts(c['end'])}\n{c['text']}\n" for i, c in enumerate(chunks, 1))


def selftest():
    r = chunk("This rice costs forty dollars a bag. Here's why chefs pay it.", 2, 3.0)
    assert r["chunks"][0]["text"] == "THIS RICE" and len(r["chunks"]) >= 5 and not r["flags"]
    s = srt(r["chunks"])
    assert s.startswith("1\n00:00:00,000 --> ") and "THIS RICE" in s
    assert ",1000" not in srt([{"start": 0.9996, "end": 1.9996, "text": "X"}])
    print(f"selftest ok: {len(r['chunks'])} chunks over {r['duration_s']}s, SRT output valid")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("script", nargs="?")
    ap.add_argument("--words", type=int, default=2)
    ap.add_argument("--wps", type=float, default=3.0)
    ap.add_argument("--srt")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.script:
        return selftest()
    r = chunk(open(a.script, encoding="utf-8").read(), a.words, a.wps)
    if a.srt:
        open(a.srt, "w", encoding="utf-8").write(srt(r["chunks"]))
    print(json.dumps(r, indent=2))


if __name__ == "__main__":
    sys.exit(main())
