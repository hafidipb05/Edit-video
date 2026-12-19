# Local notes (Muse VM, installed 19 Dec 2026)

- Source: https://github.com/pbakaus/impeccable
  commit `46fe6de8d5e75961bf8c950f2b6126ca9044c7a6` (19 Dec 2026),
  Apache-2.0, skill version 4.13.16, engine 0.1.51.
  Pristine clone kept at `~/workspace/tools/impeccable/`; this folder is a
  copy of its `.claude/skills/impeccable/` (SKILL.md + reference/ + scripts/).
  Layla approved installing it after a security-risk warning about the repo.
- No auto-run hooks were installed into any config. The skill is invoked
  on demand only. Upstream's installer (`impeccable install`) was NOT run.
- Telemetry: OFF. Verified 19 Dec 2026:
  `scripts/impeccable telemetry status` → `telemetry: off`
  (`"telemetry": false` in `~/.impeccable/config.json`).
  Also set `DO_NOT_TRACK=1` when running the CLI for belt and braces.
- Engine binary: first launcher run downloaded the checksum-verified
  engine to `~/.impeccable/bin/0.1.51/impeccable` (29MB). No account needed.
- Detector (no LLM, no API key):
  `DO_NOT_TRACK=1 ~/workspace/custom-skills/impeccable/scripts/impeccable detect <file-or-dir-or-url>`
  Verified 19 Dec 2026 on a sample page with Inter + purple/blue gradient:
  5 anti-patterns found (low-contrast ×2, overused-font, ai-color-palette,
  marketing-buzzword).
- Commands (24): shape, init, document, extract, critique, audit, polish,
  bolder, quieter, distill, harden, onboard, animate, colorize, typeset,
  layout, delight, overdrive, clarify, adapt, optimize, live, generate
  (+ craft, deprecated alias). Playbooks in `reference/`.
- Per-project setup is `/impeccable init` (writes PRODUCT.md); only run it
  in a project Layla asks to set up. `live`/`generate` need a running dev
  server/browser session.
- Update: re-clone/pull `~/workspace/tools/impeccable` and re-copy
  `.claude/skills/impeccable/` here, or use upstream `impeccable update`
  only with Layla's approval (it may install hooks).
