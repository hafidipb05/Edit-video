#!/usr/bin/env python3
"""Transcribe audio/video with faster-whisper and write .srt/.vtt/.txt subtitles.

Usage:
  .venv/bin/python transcribe.py input.mp4 [--model small] [--language th|ms|en] [--out-dir out]
Model is downloaded on first use. Default 'small' balances speed/quality on CPU;
use 'tiny'/'base' for a quick draft, 'medium' for better Thai/Malay accuracy.
"""
import argparse
import os
from pathlib import Path

# Avoid HF Xet download timeouts seen on some networks; must be set before import.
os.environ.setdefault('HF_HUB_DISABLE_XET', '1')

from faster_whisper import WhisperModel


def fmt(seconds: float, vtt: bool = False) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    sep = "." if vtt else ","
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--model", default="small")
    ap.add_argument("--language", default=None, help="e.g. th, ms, id, en; omit to auto-detect")
    ap.add_argument("--out-dir", default=".")
    args = ap.parse_args()

    src = Path(args.input)
    out = Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)

    model = WhisperModel(args.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(
        str(src), language=args.language, vad_filter=True, word_timestamps=False
    )
    rows = [(s.start, s.end, s.text.strip()) for s in segments if s.text.strip()]

    srt = "\n\n".join(
        f"{i}\n{fmt(a)} --> {fmt(b)}\n{t}" for i, (a, b, t) in enumerate(rows, 1)
    )
    vtt = "WEBVTT\n\n" + "\n\n".join(
        f"{fmt(a, True)} --> {fmt(b, True)}\n{t}" for a, b, t in rows
    )
    (out / f"{src.stem}.srt").write_text(srt + "\n", encoding="utf-8")
    (out / f"{src.stem}.vtt").write_text(vtt + "\n", encoding="utf-8")
    (out / f"{src.stem}.txt").write_text(
        "\n".join(t for _, _, t in rows) + "\n", encoding="utf-8"
    )
    print(f"language={info.language} p={info.language_probability:.2f} segments={len(rows)}")
    print(f"wrote {out / (src.stem + '.srt')}, .vtt, .txt")


if __name__ == "__main__":
    main()
