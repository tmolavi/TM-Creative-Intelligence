---
id: TM-CI-SOCIAL-POSTER
name: tm-ci-social-poster
module: visual-design
version: "1.0.0"
description: "Creates multi-platform social media covers, campaign posters, and carousels with consistent visual hierarchy."
triggers:
  - "social media design"
  - "marketing poster"
  - "carousel design"
  - "campaign creative"
inputs:
  - "Campaign message, platform aspect ratios (1:1, 4:5, 16:9, 9:16), brand DNA"
outputs:
  - "Platform-adapted layout specs and visual hierarchy templates"
dependencies:
  - "TM-CI-BRAND-DNA"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-SOCIAL-POSTER: tm-ci-social-poster

## Purpose & Scope
Creates multi-platform social media covers, campaign posters, and carousels with consistent visual hierarchy.

## Trigger Conditions
Activate this skill when the user request matches any of: `social media design`, `marketing poster`, `carousel design`, `campaign creative`.

## Input Requirements
- Campaign message, platform aspect ratios (1:1, 4:5, 16:9, 9:16), brand DNA

## Expected Outputs
- Platform-adapted layout specs and visual hierarchy templates

## Workflow
1. Establish 3-second focal hierarchy: Hook -> Proof -> Brand Anchor.
2. Adapt safe zones across LinkedIn, X, Instagram, and YouTube thumbnails.
3. Verify readability at mobile thumbnail scale.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Campaign message, platform aspect ratios (1:1, 4:5, 16:9, 9:16), brand DNA`
- **Output:** `Platform-adapted layout specs and visual hierarchy templates`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-BRAND-DNA
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
