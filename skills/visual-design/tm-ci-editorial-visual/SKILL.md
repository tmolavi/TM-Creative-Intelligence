---
id: TM-CI-EDITORIAL-VISUAL
name: tm-ci-editorial-visual
module: visual-design
version: "1.0.0"
description: "Designs publication-grade editorial covers, technical diagrams, and infographics with clean hierarchy."
triggers:
  - "editorial visual"
  - "article cover"
  - "infographic design"
  - "technical diagram"
inputs:
  - "Article topic, key takeaway, and brand context"
outputs:
  - "Structured visual brief + diagram/cover specification with 7-10% safe padding"
dependencies:
  - "TM-CI-MOLAVI-BRAND-CONTEXT"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-EDITORIAL-VISUAL: tm-ci-editorial-visual

## Purpose & Scope
Designs publication-grade editorial covers, technical diagrams, and infographics with clean hierarchy.

## Trigger Conditions
Activate this skill when the user request matches any of: `editorial visual`, `article cover`, `infographic design`, `technical diagram`.

## Input Requirements
- Article topic, key takeaway, and brand context

## Expected Outputs
- Structured visual brief + diagram/cover specification with 7-10% safe padding

## Workflow
1. Distill the article's core thesis into one clear visual metaphor or architectural diagram.
2. Enforce 7-10% safe padding and zero cluttered text overlays.
3. Coordinate alt text and dimensions with seo-images.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Article topic, key takeaway, and brand context`
- **Output:** `Structured visual brief + diagram/cover specification with 7-10% safe padding`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-MOLAVI-BRAND-CONTEXT
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
