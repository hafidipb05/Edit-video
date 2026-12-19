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

# Optional: clone pinned skill repos (see SKILLS.md). Opt-in only:
#   bash install.sh --with-skills
if [ "${1:-}" = "--with-skills" ]; then
  TOOLS="${TOOLS:-$HOME/workspace/tools}"
  mkdir -p "$TOOLS"
  clone_pinned() { # name url commit
    if [ ! -d "$TOOLS/$1/.git" ]; then git clone "$2" "$TOOLS/$1"; fi
    git -C "$TOOLS/$1" checkout "$3"
  }
  clone_pinned ghost-editor https://github.com/kurbaitaev/ghost-editor 3f0fd7dd32f78b1d75542fbc7d3ff9e673b5c130
  clone_pinned motion-video-skill https://github.com/bestagentkits/motion-video-skill a73702b893a3a5462804b5b844c6080e76f69275
  clone_pinned rea-video https://github.com/JuneYaooo/rea-video 951275620a906f2aa16bd071af1c50aecc89be0d
  clone_pinned impeccable https://github.com/pbakaus/impeccable 46fe6de8d5e75961bf8c950f2b6126ca9044c7a6
  clone_pinned superpowers https://github.com/obra/superpowers 522986dabe61efd8bee711a6ffe30df679cf6195
  clone_pinned humanizer https://github.com/blader/humanizer a7d8ee075f06e624024beac0d4485b179a5e16ab
  clone_pinned instagram-agent-skill https://github.com/Jakeschincariol/instagram-agent-skill d03c56bb598be770c60b201f94237e5d1a4268a6
  clone_pinned mattpocock-skills https://github.com/mattpocock/skills 6634aff3416b6cd9cc6ac825ab68349096ff35eb
  clone_pinned reanimate https://github.com/NiazMorshed2007/reanimate 3f7a55a2986a84ca2173e86ee9127eefe31d046d
  echo "Skill repos cloned into $TOOLS (see SKILLS.md for per-skill setup;"
  echo "Ghost Editor library, rea-video venv and Impeccable engine are separate steps)."
fi
