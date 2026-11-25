---
id: TM-CI-STORYBOARD-VIDEO
name: tm-ci-storyboard-video
module: motion
version: "1.0.0"
description: "Creates frame-by-frame storyboards, pacing scripts, and creative direction for short-form/product videos."
triggers:
  - "storyboard"
  - "video creative direction"
  - "reels script"
  - "motion graphics plan"
inputs:
  - "Video objective, duration (15s/30s/60s), aspect ratio (16:9 or 9:16)"
outputs:
  - "Timecoded Storyboard Table (Scene, Visual, Motion, Typography Overlay, Audio Cue)"
dependencies:
  - "TM-CI-ART-DIRECTION"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Compatible with TM-neural-hud-video-studio & manim-video"
---

# TM-CI-STORYBOARD-VIDEO: tm-ci-storyboard-video

## Purpose & Scope
Creates frame-by-frame storyboards, pacing scripts, and creative direction for short-form/product videos.

## Trigger Conditions
Activate this skill when the user request matches any of: `storyboard`, `video creative direction`, `reels script`, `motion graphics plan`.

## Input Requirements
- Video objective, duration (15s/30s/60s), aspect ratio (16:9 or 9:16)

## Expected Outputs
- Timecoded Storyboard Table (Scene, Visual, Motion, Typography Overlay, Audio Cue)

## Workflow
1. Hook viewer in first 2.5 seconds with high-contrast visual motion.
2. Pace scenes cleanly with 1 core idea per cut.
3. Export structured scene JSON/Markdown ready for HUD/Manim/video tools.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Video objective, duration (15s/30s/60s), aspect ratio (16:9 or 9:16)`
- **Output:** `Timecoded Storyboard Table (Scene, Visual, Motion, Typography Overlay, Audio Cue)`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-ART-DIRECTION
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
