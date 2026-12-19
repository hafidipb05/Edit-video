#!/usr/bin/env bash
# Install short-video editing tools: FFmpeg (system) + faster-whisper + OpenCV + yt-dlp (venv)
# + Remotion + HyperFrames (npm, needs Node.js >= 22.19)
set -euo pipefail
cd "$(dirname "$0")"

if command -v ffmpeg >/dev/null 2>&1; then
  echo "FFmpeg: $(ffmpeg -version | head -n1)"
else
  echo "FFmpeg not found. Install it first:"
  echo "  Ubuntu/Debian: sudo apt update && sudo apt install -y ffmpeg"
  echo "  macOS:         brew install ffmpeg"
  echo "  Windows:       winget install Gyan.FFmpeg"
  exit 1
fi

PYTHON="${PYTHON:-python3}"
"$PYTHON" -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements.txt

if command -v node >/dev/null 2>&1 && command -v npm >/dev/null 2>&1; then
  echo "Node: $(node -v) / npm $(npm -v)"
  npm install
  ./node_modules/.bin/hyperframes telemetry disable || true
else
  echo "Node.js/npm not found — skipping Remotion + HyperFrames."
  echo "Install Node.js 22.19+ from https://nodejs.org then run: npm install"
fi

echo
echo "Installed. Verify:"
.venv/bin/python -c "import cv2, faster_whisper; print('OpenCV', cv2.__version__); print('faster-whisper OK')"
.venv/bin/yt-dlp --version
ffmpeg -version | head -n1
if [ -x node_modules/.bin/remotion ]; then ./node_modules/.bin/remotion --version 2>/dev/null | head -n1 || true; fi
if [ -x node_modules/.bin/hyperframes ]; then ./node_modules/.bin/hyperframes --version; fi
