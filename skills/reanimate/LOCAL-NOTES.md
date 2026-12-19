# Reanimate — local notes (Muse adaptation)

Installed 19 Dec 2026 at the owner's request. The clone **failed the
execution-risk check**; the owner explicitly approved proceeding for reanimate
specifically ("ติดตั้ง reanimate ต่อเลย ยอมรับความเสี่ยง", 19 Dec 2026).

- Upstream: NiazMorshed2007/reanimate, commit
  `3f7a55a2986a84ca2173e86ee9127eefe31d046d` (31 Oct 2026), MIT.
  Skill lives upstream at `skills/reanimate/`; copied verbatim here
  (SKILL.md, references/, scripts/, LICENSE). Pristine clone at
  `~/workspace/tools/reanimate/` (96MB, mostly demo `site/`) — don't edit it.
- What it does: capture a reference animation (live URL, screen recording,
  mp4/mov/webm, GIF, Lottie, prototype export) frame by frame, write a
  motion spec (trigger, sequence, stagger, timing ±80ms, easing family),
  rebuild in the user's stack, record the rebuild the same way, and verify
  frame-by-frame until the comparison passes. Fidelity levels:
  motion-faithful (default), pixel-faithful, mixed. Covers CSS/JS motion,
  canvas, WebGL/WebGPU, three.js/3D.

## the owner's rules override upstream "clone" framing

- **Style only, never copy** (19 Dec 2026): references are inspiration.
  Use reanimate to learn motion timing, easing, stagger, sequence and
  layout proportions; write original script, numbers, examples and content.
  Do NOT reproduce reference wording, scenes, assets, fonts-as-branding,
  logos, credits, watermarks or @handles. Default fidelity here is
  **motion-faithful with original content**; pixel-faithful only if the owner
  explicitly asks and the target is her own material.
- **Ask before using** (19 Dec 2026): before starting a job with this
  skill, recap category + skill + what will be done and wait for her yes.
- Categories: **Motion Graphics** (rebuild motion for our clips/pages) and
  **Reference** (analyse how a reference moves). Finished work goes to the
  matching Drive category folder; storyboards carry no reference branding.
- "ห้ามเดา" (no guessing): motion numbers come from capture/inspect/track
  data or viewed frames, marked unreadable/unverified when they are.

## Setup status — first use pending

- **Bun 1.4.4 present** (needs 1.1+). No API keys needed.
- **setup.sh NOT run yet**: first use downloads Playwright Chromium +
  static ffmpeg + pixelmatch (~250MB) via
  `bash ~/workspace/custom-skills/reanimate/scripts/setup.sh`.
  Run it only when the owner approves the first actual reanimate job
  (ask-before-use covers this), and report download size/time honestly.
- Scripts run with `bun <skill>/scripts/<name>.ts --help`; capture and
  rebuild must use identical viewport/crop/trigger/duration/fps or the
  comparison is meaningless (upstream rule, keep it).
- Login-walled pages and YouTube/Loom can't be captured directly upstream;
  ask the owner for a screen recording instead. For TikTok references our
  existing download + rea-video flow usually comes first; reanimate adds
  the motion-spec + frame-compare loop on top.
- No hooks, no auto-run. On-demand only.
