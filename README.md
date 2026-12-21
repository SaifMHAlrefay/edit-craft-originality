# Edit Craft and Originality

**Short-form editing for retention — captions, cut rhythm, sound, covers, safe zones — plus transformative-editing recipes that keep clips, reposts, faceless and AI posts eligible under 2026 originality rules.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(Short-form video). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Originality rules dated December 2026; the checker is a heuristic aid, not a platform decision.

## What's inside

```
edit-craft-originality/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/caption-styles.md` | Caption styles |
| `references/edit-decision-list-template.md` | Edit decision list (EDL) template |
| `references/originality-recipes.md` | Originality recipes (clips, reposts, faceless, AI) |
| `references/platform-facts-2026.md` | Platform facts (dated — last verified December 2026) |
| `references/safe-zones.md` | Safe zones on a 1080×1920 canvas (checked December 2026) |
| `references/sound-design.md` | Sound |
| `references/sources.md` | Sources |

| Script | What it does |
|---|---|
| `scripts/caption_chunker.py` | Split narration into short caption chunks with timings (SRT-ready). |
| `scripts/edl_density.py` | Cut density from a cut list: one cut time (s) per line, or "start,end" per shot. |
| `scripts/originality_check.py` | Originality check for clips, reposts, compilations, faceless and AI posts (2026 rules). |
| `scripts/safe_zone_checker.py` | Check text/graphic boxes on a 1080x1920 frame against platform UI margins. |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/edit-craft-originality ~/.claude/skills/edit-craft-originality
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/edit-craft-originality .claude/skills/edit-craft-originality
```

**Claude.ai / Claude desktop app**: download [`dist/edit-craft-originality.skill`](dist/edit-craft-originality.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Make SRT captions in 2-word chunks for this script.

> Is my cut rhythm too slow?

> Will this re-cut clip count as original on TikTok?

> Plan the edit for this 30-second Reel.

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
