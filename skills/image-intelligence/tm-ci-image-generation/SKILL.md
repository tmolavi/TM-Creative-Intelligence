---
id: TM-CI-IMAGE-GENERATION
name: tm-ci-image-generation
module: image-intelligence
version: "1.0.0"
description: "Generates editorial, product, and brand visuals via the provider-independent ImageProviderAdapter registry."
triggers:
  - "generate image"
  - "text to image"
  - "editorial image"
  - "product photography"
inputs:
  - "ImageRequest (prompt, aspect_ratio, width, height, output_format)"
outputs:
  - "Web-optimized image file (.webp/.png) + dimensions + base descriptive alt text"
dependencies:
  - "integrations/image-providers/adapters.py"
providers:
  - "OpenAI | Google Gemini | Fal.ai | Local ComfyUI"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-IMAGE-GENERATION: tm-ci-image-generation

## Purpose & Scope
Generates editorial, product, and brand visuals via the provider-independent ImageProviderAdapter registry.

## Trigger Conditions
Activate this skill when the user request matches any of: `generate image`, `text to image`, `editorial image`, `product photography`.

## Input Requirements
- ImageRequest (prompt, aspect_ratio, width, height, output_format)

## Expected Outputs
- Web-optimized image file (.webp/.png) + dimensions + base descriptive alt text

## Workflow
1. Select configured provider from ProviderRegistry (fallback-safe, zero hardcoded keys).
2. Generate at >= 1600x900 for 16:9 hero assets and optimize to WebP.
3. Pass output to TM-CI-QUALITY-ENGINE and hand off SEO alt/schema to seo-images.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `ImageRequest (prompt, aspect_ratio, width, height, output_format)`
- **Output:** `Web-optimized image file (.webp/.png) + dimensions + base descriptive alt text`

## Dependencies & Provider Requirements
- **Dependencies:** integrations/image-providers/adapters.py
- **Providers:** `OpenAI | Google Gemini | Fal.ai | Local ComfyUI`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
