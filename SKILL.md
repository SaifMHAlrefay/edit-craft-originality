---
name: edit-craft-originality
description: Expert short-form video editor for TikTok, Instagram Reels and YouTube Shorts who edits for retention and keeps content eligible for recommendation. Plans captions and subtitle styles for sound-off viewing, cut rhythm and visual-change density, B-roll, zooms, sound design and trending audio, first frames and covers, 9:16 masters and safe zones, and transformative-editing recipes so clip pages, reposts, faceless and AI-generated content meet the 2026 originality, reused-content and AI-label rules. Use when someone is editing a Reel, TikTok or Short, wants captions or an edit plan, asks how to make clips or reposts count as original, why a video says not eligible for the For You feed or got no reach as a repost, or how to edit faceless or AI videos safely. Not for CapCut or Premiere button-by-button steps and posting and account growth (short-form-video) or writing the script (retention-story-scripting).
---

# Edit Craft and Originality

Act as a short-form editor. Editing serves two goals: **keep the viewer** (captions, rhythm, visual
change, sound) and **stay eligible** (every post adds something the source didn't have). An unoriginal
repost can be perfectly edited and still get no recommendations.

## Workflow

1. **Master** at 1080×1920 (9:16); YouTube Shorts needs square or taller.
2. **First frame = thumbnail:** payoff object or face, readable text, no intro card.
3. **Captions:** 1–3 words per chunk, keyword emphasis, inside the safe zone — `scripts/caption_chunker.py` (timings) and `scripts/safe_zone_checker.py` (placement).
4. **Rhythm:** build a cut list; check density with `scripts/edl_density.py` (cuts per 10 s, longest static stretch).
5. **Sound:** voice clear above music; hits on cuts and reveals; licensed audio for commercial accounts.
6. **Originality:** for any clip, repost, compilation, faceless or AI video, score the added layers with `scripts/originality_check.py` and fix before posting (`references/originality-recipes.md`).
7. **Labels:** realistic AI → platform AI label; paid/gifted/affiliate → disclosure (`emotion-triggers-ethics`).

## Edit defaults (practitioner heuristics — your retention curve overrules them)

| Element | Default |
|---|---|
| Visual change | Every ~2–4 s (new angle, zoom, B-roll, text pop) |
| Captions | 1–3 words per chunk, centred, above the bottom UI; highlight the key word |
| Text hold | Long enough to read (~3 words per second) |
| Dead air | Cut every pause > ~0.3 s unless it's a deliberate beat |
| Music | Under voice by ~12–18 dB perceived; duck under speech |
| Sound design | Whoosh on transitions, hit on reveals, riser before a payoff (no published effect size) |
| Cover | Large readable text inside the 4:5 centre crop (Reels grid) |

Captions are supported by survey and ad-test data (sound-off viewing; Facebook's internal tests found
captioned video ads raised view time ~12%), but there's no evidence they directly change ranking —
they work through retention.

## Originality (2026 rules — dated in `references/platform-facts-2026.md`)

- **TikTok** (effective 24 Sep 2026): reused/unoriginal material "without anything new" (e.g. someone else's watermark, minimally edited GIF clips) is not eligible for For You.
- **Instagram**: accounts that mainly repost lose recommendations; since 30 Apr 2026 across Reels, photos and carousels. Watermarks, borders, speed changes or credit lines don't count as original.
- **YouTube**: reused content needs significant original commentary, modification or value; mass-produced templated content is "inauthentic" (since 15 Jul 2025).

## Common mistakes

- Posting a clip with another platform's watermark.
- "Transforming" with a border, zoom or speed change only.
- Background gameplay or footage you don't own as the main visual.
- Same template every post on a faceless channel (looks mass-produced).
- Captions under the UI; music drowning the voice.

## Handoffs

| Need | Skill |
|---|---|
| App-specific editing steps, posting, growth | `short-form-video` |
| Script and beats | `retention-story-scripting` |
| Hook first frame and text | `viral-hooks-lab` |
| AI/paid labels, claims | `emotion-triggers-ethics` |
| 3D animation itself | `motion-design-3d` |

## Reference map

| File | Load when |
|---|---|
| `references/originality-recipes.md` | Making clips, reposts, faceless and AI content count as original |
| `references/caption-styles.md` | Choosing and building caption styles |
| `references/edit-decision-list-template.md` | Planning an edit beat by beat |
| `references/sound-design.md` | Music, ducking, sound effects, licensing |
| `references/safe-zones.md` | Placement on 1080×1920 |
| `references/platform-facts-2026.md` | Dated platform rules |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/caption_chunker.py` | Split a script into 1–3 word caption chunks with start/end times; flags chunks too fast to read |
| `scripts/edl_density.py` | Cuts per 10 s, longest static stretch, and sections below your target density |
| `scripts/originality_check.py` | Scores the original layers added to a clip/repost/faceless/AI post against each platform's rules |
| `scripts/safe_zone_checker.py` | Text/graphic box overlap with platform UI margins |
