# Instagram Agent — local notes

- Upstream: https://github.com/Jakeschincariol/instagram-agent-skill
  v1.0.0, MIT, commit `d03c56bb598be770c60b201f94237e5d1a4268a6` (13 Sep 2026).
  Pristine clone: `~/workspace/tools/instagram-agent-skill/` (do not edit).
  Installed 19 Dec 2026 after the owner explicitly approved proceeding despite
  the execution-risk warning for this skill specifically.
- Layout here: umbrella `SKILL.md` router + upstream `skills/ig-*/`
  (13 sub-skills) + `templates/voice.md` + `LICENSE`, copied verbatim.

## What it is / is not

- Writing and planning only. No signup, no API key, no login, no password,
  no session cookies, no instagrapi/private API, no scraping, no
  auto-like/follow/comment/DM. Upstream is explicit: automating those
  violates Instagram's Terms and gets accounts action-blocked, so every
  sub-skill ends with a copy-ready draft and a human posts it.
- Five local Python tools, stdlib only, no network (verified: no
  requests/urllib/socket/instagrapi/selenium/playwright imports):
  `ig-reel/hookscore.py`, `ig-reel/beats.py`, `ig-caption/caption.py`,
  `ig-human/humanize.py` + `detect.py`, `ig-viral/swipe.py`.
  Run with system `python3 <path> ...` on a text file.
- `/ig-viral` research is read-only at human speed with the user driving
  their own browser; do not turn it into automated collection.

## Prefer the native connector for account actions

Muse already has an Instagram connector
(`/opt/hatch/connectors/instagram/CONNECTOR.md`): search/read profiles,
posts, comments, stories, feeds, saved items, insights; publish/schedule
stories, posts, reels, carousels; reply to/hide comments; collections.
Use that (with the owner's approval) for anything touching her real account.
This skill's unique value is the writing craft layer on top: 26 hook
formulas + hook scoring, beat timing, caption truncation lint, profile
rubric, weekly plan, comment/DM/reply drafting, repurposing, audit
method, and the humanizer scripts.

## Not configured

- No credentials stored, no login performed, no automation run — by design.
- `templates/voice.md` not yet filled in for the owner; upstream suggests
  spending ten minutes on it (or deriving it from three of her reels)
  before heavy use. Every sub-skill reads the voice profile.
- English-first (hooks, slop lexicon, hashtag/search advice). Adapt
  carefully for Malay captions/scripts; the owner is TikTok-first, so reuse
  ig-reel/ig-caption/ig-human for TikTok drafts too.
- Platform facts go stale (e.g. hashtag cap); if upstream numbers
  contradict current Instagram behavior, Instagram is right.
- Hook scorer honesty (upstream's own test): catches bad hooks well
  (AUC 0.83) but does not pick winners (AUC 0.56). Use it to kill weak
  hooks, not to promise virality. Humanizer scores are local heuristics,
  not detector verdicts.
- No hooks/auto-run installed; on-demand use only.
