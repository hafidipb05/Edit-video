# Superpowers × Video Editing Workflow

Adapted from obra/superpowers v7.1.0 for the owner's short-video editing.
Requested by the owner 19 Dec 2026: apply Superpowers methodology to editing work.

## 1. Brainstorming → before every new clip
- Clarify topic, style label (A templif / B pikah / C rancang / D notu / E rich / F futurework / new),
  audience, length, hook angle. One clear choice at a time.
- References are style only, never copy. No reference logo/credit/watermark.

## 2. Writing-plans → storyboard + script first
- Scene-by-scene plan before rendering: scene number, time range, Malay title,
  visual, on-screen text, voiceover line, motion, SFX/BGM cue.
- Show storyboard to the owner before full render when direction is new.

## 3. TDD → test render before full render
- Render a short test (first 3-5s / one scene) first; check framing, subtitle
  position/size, safe zones, font rendering (no tofu), logo-free.
- Define pass criteria before rendering: 1080×1920, 30fps, duration,
  loudness ≈ -14 LUFS, subtitles synced, caption ready.

## 4. Subagent-driven / parallel agents
- Independent clips analyzed/edited in parallel; shared state (Drive folders,
  style labels) coordinated by parent only.
- Upload only when the owner approves destination/category.

## 5. Systematic debugging → render/edit problems
- Reproduce, isolate (picture/audio/subtitle), check logs/ffprobe, fix root
  cause, re-verify. No guessing ("ห้ามเดา").

## 6. Code review → self-review before delivery
- Review script/caption (Humanizer), design (Impeccable detector where UI),
  hook strength (instagram-agent ig-reel scoring).

## 7. Verification-before-completion → evidence before claims
- ffprobe specs, loudness measurement, frame checks of final file,
  storyboard from actual final frames, Drive read-back after upload.
- Never claim success without checking.

## Standing rules
- Malay voiceover + subtitles + ready caption for explainer clips.
- Dark-blue eye-comfort theme, 30fps for the explainer series.
- Finished files: <date>-<topic>-<style>.mp4 → matching category folder
  (see CATEGORIES.md: 7 categories, Style A–F, Assets folders).
- Ask before using a skill/category: recap category + skill + plan and
  wait for the owner's yes before starting.
- Ask before speaking for the owner, spending, deleting, or uploading to a
  category the owner has not approved.
