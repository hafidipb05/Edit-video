# Ghost Editor on this VM (wrapper)

Upstream: kurbaitaev/ghost-editor v0.5.0 (MIT), cloned at
`~/workspace/tools/ghost-editor/`. **Read and follow the upstream
`~/workspace/tools/ghost-editor/SKILL.md` for the editing workflow** — this
wrapper only carries the local Linux setup. Do not edit upstream files
(keeps `git pull` updates clean); local additions live in
`~/workspace/tools/ghost-editor-local/` and here.

Upstream is built/tested on Mac Apple silicon; Linux is untested upstream.
Expect rough edges (e.g. macOS Vision caption check is skipped without
tesseract; mlx-whisper paths do not apply — use the default whisper backend).

## Environment (set before running any ghost script)

```bash
export S=$HOME/workspace/tools/ghost-editor
export MEDIA_PY=$HOME/workspace/tools/short-video/.venv/bin/python
export WHISPER=$HOME/workspace/tools/ghost-editor-local/bin/whisper
export PATH=$HOME/workspace/tools/ghost-editor-local/bin:$HOME/workspace/tools/short-video/.venv/bin:$PATH
# HyperFrames Chrome on this VM (home is group-writable, /tmp is 512MB):
export PUPPETEER_EXECUTABLE_PATH=$(find $HOME/workspace/tools/video-engines/node_modules/.remotion -name chrome-headless-shell -type f | head -n1)
export TMPDIR=$HOME/workspace/tools/video-engines/.tmp
export HYPERFRAMES_EXTRACT_CACHE_DIR=$HOME/workspace/tools/video-engines/.frames-cache
mkdir -p "$TMPDIR" "$HYPERFRAMES_EXTRACT_CACHE_DIR"
```

- Python: use `$MEDIA_PY` (short-video venv: faster-whisper 1.2.1,
  OpenCV 5.1.0, numpy, pillow, google-genai, yt-dlp) wherever upstream says
  `python3`. System python3 lacks cv2/google-genai — do not pip into it.
- Whisper: `$WHISPER` is an openai-whisper-CLI-compatible wrapper backed by
  faster-whisper (verified: word timestamps, openai JSON shape).
  `--model turbo` maps to large-v3-turbo, downloaded on first use.
- HyperFrames: ghost pins its own version (0.8.159, `scripts/HF_VERSION`,
  fetched via `scripts/hf.sh`/npx) — leave the pin alone; it differs from
  the standalone 0.10.49 in `~/workspace/tools/video-engines/`.
  Never use `/opt/meta-chromium/chrome` (fails direct launch).
- Health check: `bash $S/scripts/doctor.sh` with the env above.
- Library: music/SFX/emoji restored with
  `python3 $S/scripts/library_restore.py --licensed-only`
  (Mixkit-licensed music/SFX + MIT Fluent emoji; unlicensed meme rips and
  meme clips deliberately NOT fetched).

## Keys / optional extras — not set up

- No `GEMINI_API_KEY`: B-roll people/match checks and `insert_prep.py` /
  `broll_vision.py` are unavailable; unchecked shots fail upstream QA, so
  say so plainly and either skip B-roll inserts or ask Layla for a key
  (free tier; frames would be sent to Google). Never invent or store keys
  without her explicit go-ahead through the secure flow.
- No ElevenLabs key (explainer narrator only).
- Optional venv extras NOT installed (matte/BiRefNet, film looks,
  audio QA, caption metrics) — ask before installing; each is ~1–2.6 GB.
- Zernio publishing NOT connected — only set up if Layla asks to post.

## Layla's standing rules

- Finished edited videos go to her Google Drive folder "Edit video"
  (ID `<your-drive-folder-id>`); upload approval card applies.
- Show a storyboard/contact sheet of the finished clip; do not guess about
  reference videos — base claims on viewed frames/transcription.
- Reply in the language she uses (Thai in the video-editing chat).
