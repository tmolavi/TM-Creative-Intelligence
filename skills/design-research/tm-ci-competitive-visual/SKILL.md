---
id: TM-CI-COMPETITIVE-VISUAL
name: tm-ci-competitive-visual
module: design-research
version: "1.0.0"
description: "Performs visual positioning audits across competitors to identify differentiation opportunities."
triggers:
  - "competitive visual audit"
  - "competitor design analysis"
  - "visual differentiation"
inputs:
  - "2-5 competitor URLs or screenshots + client positioning"
outputs:
  - "Competitive Visual Landscape Map + clear visual differentiation strategy"
dependencies:
  - "TM-CI-REFERENCE-MINING"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-COMPETITIVE-VISUAL: tm-ci-competitive-visual

## Purpose & Scope
Performs visual positioning audits across competitors to identify differentiation opportunities.

## Trigger Conditions
Activate this skill when the user request matches any of: `competitive visual audit`, `competitor design analysis`, `visual differentiation`.

## Input Requirements
- 2-5 competitor URLs or screenshots + client positioning

## Expected Outputs
- Competitive Visual Landscape Map + clear visual differentiation strategy

## Workflow
1. Map competitor palettes, typography, hero patterns, and density.
2. Identify overused industry clichés to avoid.
3. Recommend a distinct visual territory.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `2-5 competitor URLs or screenshots + client positioning`
- **Output:** `Competitive Visual Landscape Map + clear visual differentiation strategy`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-REFERENCE-MINING
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
