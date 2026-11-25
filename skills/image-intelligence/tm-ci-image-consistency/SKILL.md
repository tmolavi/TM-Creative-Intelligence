---
id: TM-CI-IMAGE-CONSISTENCY
name: tm-ci-image-consistency
module: image-intelligence
version: "1.0.0"
description: "Maintains consistent visual style, palette, lighting, and character/object identity across multi-image series."
triggers:
  - "consistent visuals"
  - "image series"
  - "brand visual series"
  - "consistent character"
inputs:
  - "Series brief (N assets), anchor reference image or style DNA"
outputs:
  - "Locked style seed/descriptor sheet + cohesive multi-image generation plan"
dependencies:
  - "TM-CI-IMAGE-PROMPT-ENGINE"
  - "TM-CI-BRAND-DNA"
providers:
  - "OpenAI | Google Gemini | Fal.ai | Local ComfyUI"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-IMAGE-CONSISTENCY: tm-ci-image-consistency

## Purpose & Scope
Maintains consistent visual style, palette, lighting, and character/object identity across multi-image series.

## Trigger Conditions
Activate this skill when the user request matches any of: `consistent visuals`, `image series`, `brand visual series`, `consistent character`.

## Input Requirements
- Series brief (N assets), anchor reference image or style DNA

## Expected Outputs
- Locked style seed/descriptor sheet + cohesive multi-image generation plan

## Workflow
1. Extract immutable style tokens (palette hexes, lighting angle, lens focal length, texture).
2. Generate anchor frame first and lock it as reference for subsequent frames.
3. Audit series side-by-side for tonal drift.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Series brief (N assets), anchor reference image or style DNA`
- **Output:** `Locked style seed/descriptor sheet + cohesive multi-image generation plan`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-IMAGE-PROMPT-ENGINE, TM-CI-BRAND-DNA
- **Providers:** `OpenAI | Google Gemini | Fal.ai | Local ComfyUI`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
