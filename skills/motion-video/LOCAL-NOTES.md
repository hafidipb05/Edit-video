# Local notes (Muse VM, installed 19 Dec 2026)

- Source: https://github.com/bestagentkits/motion-video-skill
  commit `a73702b893a3a5462804b5b844c6080e76f69275` (25 Sep 2026), MIT.
  Pristine clone kept at `~/workspace/tools/motion-video-skill/`; this folder
  is a copy of its `skills/motion-video/` (SKILL.md v1.0.0). Layla approved
  installing it after a security-risk warning about the repo.
- HyperFrames is already installed: 0.10.49 at
  `~/workspace/tools/video-engines/` (Node v24.22.1). On this VM it needs
  `PUPPETEER_EXECUTABLE_PATH` pointing at Remotion's chrome-headless-shell
  under that folder's `node_modules/.remotion/`, plus `TMPDIR` and
  `HYPERFRAMES_EXTRACT_CACHE_DIR` under that folder — see its README.md.
  FFmpeg 8.1.2 is system-wide.
- Python scripts (`fit-beat-grid.py`, `measure-mix-balance.py`,
  `verify-arrangement.py`) need ffmpeg + numpy + scipy: system `python3`
  has numpy 1.26.4 / scipy 1.11.4 (the short-video venv has no scipy).
  Verified 19 Dec 2026: py_compile OK, unit tests 3/3 pass
  (`python3 -m unittest discover -s scripts/tests`).
- NOT set up: the `multix` CLI and its API keys (Gemini TTS voice-over,
  ElevenLabs SFX/music/forced alignment). Those pipeline steps will fail
  until keys exist. Local substitutes: Muse TTS for voice-over,
  faster-whisper (`~/workspace/tools/short-video/.venv`) for word timings,
  and user-supplied/licensed music+SFX. Do not sign up for services or
  invent keys.
- Default format is 1920×1080 landscape with English VO + Vietnamese
  captions; adapt to Layla's usual 1080×1920 vertical, Malay VO/subs,
  dark-blue eye-comfort theme unless she asks otherwise.
