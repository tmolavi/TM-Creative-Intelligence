---
id: TM-CI-IMAGE-EDITING
name: tm-ci-image-editing
module: image-intelligence
version: "1.0.0"
description: "Performs inpainting, outpainting, background removal, lighting correction, and upscaling workflows."
triggers:
  - "edit image"
  - "inpainting"
  - "outpainting"
  - "background removal"
  - "upscale image"
inputs:
  - "Source image path, edit mask/region, and target transformation"
outputs:
  - "Edited/upscaled asset preserving original aspect ratio and color profile"
dependencies:
  - "integrations/image-providers/adapters.py"
providers:
  - "Fal.ai | OpenAI | Local ComfyUI"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-IMAGE-EDITING: tm-ci-image-editing

## Purpose & Scope
Performs inpainting, outpainting, background removal, lighting correction, and upscaling workflows.

## Trigger Conditions
Activate this skill when the user request matches any of: `edit image`, `inpainting`, `outpainting`, `background removal`, `upscale image`.

## Input Requirements
- Source image path, edit mask/region, and target transformation

## Expected Outputs
- Edited/upscaled asset preserving original aspect ratio and color profile

## Workflow
1. Inspect source resolution and subject boundaries.
2. Apply targeted mask/outpaint or 2x/4x upscale without halo artifacts.
3. Verify seam blending and color consistency.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Source image path, edit mask/region, and target transformation`
- **Output:** `Edited/upscaled asset preserving original aspect ratio and color profile`

## Dependencies & Provider Requirements
- **Dependencies:** integrations/image-providers/adapters.py
- **Providers:** `Fal.ai | OpenAI | Local ComfyUI`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
