# Humanizer — local notes (Muse install, 19 Dec 2026)

- Upstream: blader/humanizer **v5.0.0** (commit `a7d8ee075f06e624024beac0d4485b179a5e16ab`, 13 Dec 2026), MIT license.
- Pristine clone: `~/workspace/tools/humanizer/` — do not edit upstream files. Installed skill is a verbatim copy of upstream `skills/humanizer/SKILL.md` (identical to root `SKILL.md`) plus LICENSE.
- The clone failed the system's execution-risk check; Layla explicitly approved installing anyway on 19 Dec 2026 ("ติดตั้ง Humanizer ต่อเลย ยอมรับความเสี่ยง"). No hooks/auto-run installed; on-demand use only. Upstream `scripts/validate-package.py` and `tests/` were not copied or run — the skill itself is plain Markdown.
- What it does: rewrites AI-sounding **English prose** so it reads like the writer, checking 26 patterns (staging, rhythm-by-rule, inflation, formatting-by-rule, chat leftovers, wrong-reader) drawn from Wikipedia's Signs of AI writing. Pasted text returns just the rewrite by default; ask to see edits or request a review for feedback without edits.
- Voice calibration: give it a sample of the writer's own writing and it matches rhythm/vocabulary/punctuation instead of producing generic "human" text.
- No-fabrication rule: never adds facts, names, dates, numbers or citations not in the source; quotes, claims and attributions are protected.
- For Layla: useful for TikTok captions, scripts and hooks. It is English-focused — adapt patterns carefully for Malay/Thai, do not force English rules (e.g. dash/triad counts) onto them; use the spirit (sound like a person talking to one reader), not literal pattern policing.
- Not a detector-evader: it edits for human readers; do not promise it beats AI detectors.
