#!/usr/bin/env python3
"""Analyze a video with OpenCV: size/fps/duration, brightness, likely scene cuts,
and optional thumbnail extraction.

Usage:
  .venv/bin/python analyze_frames.py input.mp4 [--thumbs out_dir] [--every 1.0]
"""
import argparse
import json
from pathlib import Path

import cv2
import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--thumbs", default=None, help="folder to save a thumbnail every --every seconds")
    ap.add_argument("--every", type=float, default=1.0)
    ap.add_argument("--cut-threshold", type=float, default=35.0)
    args = ap.parse_args()

    cap = cv2.VideoCapture(args.input)
    if not cap.isOpened():
        raise SystemExit(f"cannot open {args.input}")
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    thumbs = Path(args.thumbs) if args.thumbs else None
    if thumbs:
        thumbs.mkdir(parents=True, exist_ok=True)

    prev_hist = None
    cuts, brightness = [], []
    step = max(1, int(round(fps * 0.25)))  # sample 4x/sec
    idx = 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        if idx % step == 0:
            small = cv2.resize(frame, (160, int(160 * height / max(width, 1))))
            gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
            brightness.append(float(gray.mean()))
            hist = cv2.calcHist([gray], [0], None, [64], [0, 256])
            cv2.normalize(hist, hist)
            if prev_hist is not None:
                diff = cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA) * 100
                if diff > args.cut_threshold:
                    cuts.append(round(idx / fps, 2))
            prev_hist = hist
        if thumbs and idx % max(1, int(round(fps * args.every))) == 0:
            cv2.imwrite(str(thumbs / f"frame-{idx / fps:07.2f}s.jpg"), frame)
        idx += 1
    cap.release()

    print(json.dumps({
        "file": args.input,
        "width": width, "height": height,
        "aspect": f"{width / max(height,1):.3f}",
        "vertical_9_16": abs(width / max(height, 1) - 9 / 16) < 0.02,
        "fps": fps, "frames": total,
        "duration_s": round(total / fps, 2) if fps else None,
        "mean_brightness_0_255": round(float(np.mean(brightness)), 1) if brightness else None,
        "likely_scene_cuts_s": cuts,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
