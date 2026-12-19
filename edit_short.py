#!/usr/bin/env python3
"""FFmpeg helpers for TikTok / Reels / YouTube Shorts.

Examples:
  python edit_short.py vertical input.mp4 output.mp4
  python edit_short.py trim input.mp4 output.mp4 --start 00:00:05 --end 00:00:35
  python edit_short.py subtitles input.mp4 input.srt output.mp4
  python edit_short.py merge-audio input.mp4 voice.mp3 output.mp4
"""
import argparse
import shutil
import subprocess
import sys


def run(cmd: list[str]) -> None:
    if not shutil.which("ffmpeg"):
        sys.exit("ffmpeg not found - install FFmpeg first (see README.md)")
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("vertical", help="crop/scale to 1080x1920 (9:16)")
    p.add_argument("input"); p.add_argument("output")

    p = sub.add_parser("trim", help="cut a time range")
    p.add_argument("input"); p.add_argument("output")
    p.add_argument("--start", default="00:00:00"); p.add_argument("--end", required=True)

    p = sub.add_parser("subtitles", help="burn .srt subtitles into the video")
    p.add_argument("input"); p.add_argument("srt"); p.add_argument("output")

    p = sub.add_parser("merge-audio", help="replace/add audio track (shortest wins)")
    p.add_argument("input"); p.add_argument("audio"); p.add_argument("output")

    args = ap.parse_args()
    if args.cmd == "vertical":
        run(["ffmpeg", "-y", "-i", args.input,
             "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",
             "-c:a", "aac", args.output])
    elif args.cmd == "trim":
        run(["ffmpeg", "-y", "-ss", args.start, "-to", args.end, "-i", args.input,
             "-c:v", "libx264", "-c:a", "aac", args.output])
    elif args.cmd == "subtitles":
        srt = args.srt.replace("\\", "/").replace(":", "\\:").replace("'", "\\'")
        run(["ffmpeg", "-y", "-i", args.input, "-vf", f"subtitles='{srt}'",
             "-c:a", "copy", args.output])
    elif args.cmd == "merge-audio":
        run(["ffmpeg", "-y", "-i", args.input, "-i", args.audio,
             "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac",
             "-shortest", args.output])


if __name__ == "__main__":
    main()
