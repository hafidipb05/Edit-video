# Skills & tools manifest — สกิลและเครื่องมือทั้งหมด

Everything installed for this short-video editing setup (19 Dec 2026).
รายการสกิล/เครื่องมือทั้งหมดที่ติดตั้งไว้ พร้อมแหล่งที่มา เวอร์ชันที่ล็อกไว้
และวิธีติดตั้งซ้ำ

> This repo does **not** vendor upstream code or media. Each skill below is
> cloned from its upstream repo at the pinned commit; only our own wrapper
> files (`skill.yaml`, `LOCAL-NOTES.md`, and the two locally written
> `SKILL.md` files) live in [`skills/`](skills/).
> repo นี้ไม่เก็บโค้ด/ไฟล์สื่อของต้นฉบับ เก็บเฉพาะไฟล์ wrapper ของเรา
> ส่วนตัวสกิลให้โคลนจากต้นฉบับตาม commit ที่ระบุ

Local layout used on the original machine:

- Upstream clones: `~/workspace/tools/<name>/` (pristine, never edited)
- Installed skills: `~/workspace/custom-skills/<name>/`
- Engines: `~/workspace/tools/video-engines/` (Remotion + HyperFrames),
  `~/workspace/tools/short-video/.venv/` (Python tools)

## Video skills — สกิลสายวิดีโอ

### 1. Ghost Editor — ตัดคลิปพูดหน้ากล้องเป็นรีล

- Purpose: raw talking-head take → finished vertical 1080×1920 reel
  (best-take selection, pause trimming, word-timed captions, motion
  scenes, SFX/music, 21 named styles).
- Upstream: https://github.com/kurbaitaev/ghost-editor
- Pinned: **v0.5.0**, commit `3f0fd7dd32f78b1d75542fbc7d3ff9e673b5c130`
  (14 Dec 2026), **MIT**.
- Install:
  ```bash
  git clone https://github.com/kurbaitaev/ghost-editor ~/workspace/tools/ghost-editor
  git -C ~/workspace/tools/ghost-editor checkout 3f0fd7dd32f78b1d75542fbc7d3ff9e673b5c130
  # licensed music/SFX/emoji library (Mixkit + Fluent emoji; ~130MB, not in git):
  python3 ~/workspace/tools/ghost-editor/scripts/library_restore.py --licensed-only
  ```
- Our wrapper: [`skills/ghost-editor/`](skills/ghost-editor/) (Linux env:
  `MEDIA_PY`, `WHISPER`, HyperFrames Chrome paths, doctor check).
- Notes/limits: upstream is Mac Apple-silicon first, Linux untested.
  No `GEMINI_API_KEY` set → B-roll people/match checks unavailable,
  unchecked shots fail upstream QA (skip B-roll or add a key).
  Ghost pins its own HyperFrames 0.8.159 — leave the pin alone.
  Optional extras (matte, film looks, Zernio publishing) not installed.

### 2. Motion Video — โมชันกราฟิกตามจังหวะเพลง

- Purpose: beat-synced motion-graphic videos in HyperFrames (HTML + GSAP)
  with voice-over, karaoke captions, SFX/music; glass-keynote or comic style.
- Upstream: https://github.com/bestagentkits/motion-video-skill
- Pinned: **v1.0.0**, commit `a73702b893a3a5462804b5b844c6080e76f69275`
  (25 Sep 2026), **MIT**.
- Install:
  ```bash
  git clone https://github.com/bestagentkits/motion-video-skill ~/workspace/tools/motion-video-skill
  git -C ~/workspace/tools/motion-video-skill checkout a73702b893a3a5462804b5b844c6080e76f69275
  # skill files live in skills/motion-video/ inside the clone
  ```
- Our notes: [`skills/motion-video/`](skills/motion-video/).
- Notes/limits: `multix` CLI and Gemini/ElevenLabs keys not set up —
  voice-over/music/SFX steps need keys or local substitutes (TTS,
  faster-whisper timings, licensed music). Defaults are landscape
  1920×1080 English/Vietnamese; adapt to vertical as needed.
  Python scripts need numpy + scipy.

### 3. Short clip from reference — คลิปแนวต้นแบบ (สกิลของเราเอง)

- Purpose: make a vertical TikTok/Reels clip in the style of a reference
  account/video, with voiceover, subtitles and a ready-to-copy caption.
- Upstream: none — written locally. Full files in
  [`skills/short_clip_from_reference/`](skills/short_clip_from_reference/).
- Defaults used with it: 1080×1920, 30fps, dark-blue eye-comfort theme,
  Malay voiceover + karaoke word-highlight subtitles, storyboard shown
  for both reference and new clip, no guessing about reference content.

### 4. rea-video — แกะวิดีโอทีละช็อต

- Purpose: reverse-engineer any video shot by shot (filmed vs AI-generated
  vs 3D vs code/template render vs screen recording), overlay/audio
  breakdown, executable remake plan. Outputs `VIDEO.md` + report +
  `storyboard.jpg`.
- Upstream: https://github.com/JuneYaooo/rea-video
- Pinned: **v0.1.0**, commit `951275620a906f2aa16bd071af1c50aecc89be0d`
  (18 Dec 2026), **Apache-2.0**.
- Install:
  ```bash
  git clone https://github.com/JuneYaooo/rea-video ~/workspace/tools/rea-video
  git -C ~/workspace/tools/rea-video checkout 951275620a906f2aa16bd071af1c50aecc89be0d
  python3 -m venv ~/workspace/tools/rea-video/.venv
  ~/workspace/tools/rea-video/.venv/bin/pip install -e ~/workspace/tools/rea-video
  ~/workspace/tools/rea-video/.venv/bin/rea-video --help
  ```
  Do **not** run upstream `scripts/install_skill.sh` (links into
  `~/.claude`/`~/.codex`/`~/.agents`).
- Our notes: [`skills/rea-video/`](skills/rea-video/).
- Notes/limits: run offline without `--vlm` (no VLM/API keys; frames stay
  local, review frames yourself). Optional OCR/ASR extras and stems models
  not installed. Docs are mostly Chinese. Accuracy figures are the
  author's own test sets. No official crypto token — treat any token
  using the name as a scam.

## Other skills — สกิลอื่นที่ติดตั้ง

### 5. Impeccable — ตรวจ/ขัดงานดีไซน์

- Purpose: design/redesign/critique/audit/polish/animate frontends;
  24 commands + deterministic anti-pattern detector.
- Upstream: https://github.com/pbakaus/impeccable
- Pinned: **v4.13.16** (engine 0.1.51), commit
  `46fe6de8d5e75961bf8c950f2b6126ca9044c7a6` (19 Dec 2026), **Apache-2.0**.
- Install: clone upstream, copy `.claude/skills/impeccable/` to your
  skills folder. Do not run upstream's installer if you don't want
  auto-run hooks; on-demand use only here.
- Our notes: [`skills/impeccable/`](skills/impeccable/).
- Notes/limits: telemetry verified **off** (`~/.impeccable/config.json`);
  also run CLI with `DO_NOT_TRACK=1`. Engine binary (~29MB) downloads
  checksum-verified on first run — not in git.

### 6. Superpowers — วิธีทำงาน/พัฒนาซอฟต์แวร์

- Purpose: agentic dev methodology, 15 sub-skills (brainstorming,
  writing-plans, executing-plans, subagent-driven-development,
  dispatching-parallel-agents, test-driven-development,
  systematic-debugging, requesting/receiving-code-review,
  using-git-worktrees, finishing-a-development-branch,
  verification-before-completion, writing-skills,
  diagnosing-superpowers, using-superpowers).
- Upstream: https://github.com/obra/superpowers
- Pinned: **v7.1.0**, commit `522986dabe61efd8bee711a6ffe30df679cf6195`
  (11 Dec 2026), **MIT**.
- Install: clone upstream, copy `skills/` into your skills folder with
  our router [`skills/superpowers/SKILL.md`](skills/superpowers/SKILL.md).
- Our notes: [`skills/superpowers/`](skills/superpowers/).
- Notes/limits: upstream's always-on SessionStart bootstrap hook is
  deliberately **not** installed — on-demand use only. Brainstorming
  visual companion: run only with `SUPERPOWERS_DISABLE_TELEMETRY=true`.

### 7. Humanizer — แก้ข้อความให้ไม่ดูเป็น AI เขียน

- Purpose: rewrite AI-sounding prose so it reads like the writer, checking
  26 patterns from Wikipedia's *Signs of AI writing*; voice calibration
  from a writing sample; no-fabrication rule.
- Upstream: https://github.com/blader/humanizer
- Pinned: **v5.0.0**, commit `a7d8ee075f06e624024beac0d4485b179a5e16ab`
  (13 Dec 2026), **MIT**.
- Install: clone upstream; the skill is `skills/humanizer/SKILL.md`
  (plain Markdown, no hooks).
- Our notes: [`skills/humanizer/`](skills/humanizer/).
- Notes/limits: English-prose focus — adapt carefully for Malay/Thai
  captions/scripts; edits for human readers, not a detector evader.

### 8. Instagram Agent — เขียนคอนเทนต์/วางแผนโพสต์

- Purpose: 13 writing/planning sub-skills (reel hooks/scripts, captions,
  carousels, stories, profile audit, weekly plan, comments/DM drafts,
  repurposing) + 5 local stdlib-only Python tools.
- Upstream: https://github.com/Jakeschincariol/instagram-agent-skill
- Pinned: **v1.0.0**, commit `d03c56bb598be770c60b201f94237e5d1a4268a6`,
  **MIT**.
- Our notes: [`skills/instagram-agent/`](skills/instagram-agent/).
- Notes/limits: **writing only** — no login, credentials, scraping or
  auto-posting. Use a native connector for account actions.
  `templates/voice.md` not filled in yet.

### 9. Grill Me — จี้ถามก่อนตัดสินใจ

- Purpose: relentless plan/decision interview in numbered rounds, each
  question with a recommended answer; facts looked up, decisions stay
  with the owner; act only after shared understanding is confirmed.
- Upstream: https://github.com/mattpocock/skills
- Pinned: **v1.3.2**, commit `6634aff3416b6cd9cc6ac825ab68349096ff35eb`,
  **MIT**. Skill files: `skills/productivity/grill-me/` +
  `skills/productivity/grilling/` upstream.
- Our notes: [`skills/grill-me/`](skills/grill-me/).
- Notes/limits: user-invoked only (`disable-model-invocation: true`
  upstream); no hooks/auto-run.

### 10. Reanimate — แกะแอนิเมชันทีละเฟรม

- Purpose: reverse-engineer an animation from a live URL, screen
  recording, video, GIF or Lottie frame by frame → motion spec
  (timing/stagger/easing) → rebuild in our stack → frame-compare verify.
- Upstream: https://github.com/NiazMorshed2007/reanimate
- Pinned: commit `3f7a55a2986a84ca2173e86ee9127eefe31d046d`, **MIT**.
  Skill files upstream at `skills/reanimate/`.
- Our notes: [`skills/reanimate/`](skills/reanimate/).
- Notes/limits: needs Bun 1.1+ (1.4.4 present); first-use setup
  (~250MB Playwright Chromium + static ffmpeg) **not run yet**.
  Style-only rule: learn motion, original content, no reference
  logos/credits/watermarks.

## Categories & workflow — หมวดหมู่และวิธีทำงาน

Content is organised in 7 categories (Finance Style A–E, Motion
Graphics Style F, Talking Head, Raw Edit, Reference, Writing, Design),
each with `Assets/{Images,Voiceover,SFX,Music}` folders for owner-supplied
components. See [CATEGORIES.md](CATEGORIES.md) and
[SUPERPOWERS-WORKFLOW.md](SUPERPOWERS-WORKFLOW.md).
Rules: ask before using a skill/category; references are style only,
never copy; no reference logos/credits/watermarks.

## Engines & tools — เครื่องมือเบื้องหลัง

| Tool | Version (tested) | Use |
|---|---|---|
| Remotion | 4.0.550 | Video with React, spring motion (source-available licence: free for individuals/small teams) |
| HyperFrames | 0.10.49 | Video from HTML/CSS/GSAP (Apache-2.0); telemetry disabled |
| FFmpeg | 8.1.2 | Cut/convert/merge audio/burn subs/vertical |
| faster-whisper | 1.2.1 | Transcription + word timings (`av<16` pin; `HF_HUB_DISABLE_XET=1` before model downloads) |
| OpenCV | 5.1.0 | Frame analysis, scene cuts |
| yt-dlp | 2026.12.12 | Download reference clips |
| Node.js | 24.22.1 | Runs Remotion/HyperFrames (needs ≥22.19) |

Install: `bash install.sh` (Python venv + npm engines). Add
`--with-skills` to also clone the pinned skill repos above into
`~/workspace/tools/`.

HyperFrames on the original VM needs `PUPPETEER_EXECUTABLE_PATH` pointing
at Remotion's downloaded chrome-headless-shell under
`node_modules/.remotion/`, plus `TMPDIR` and
`HYPERFRAMES_EXTRACT_CACHE_DIR` under the engines folder.
