---
id: TM-CI-QUALITY-ENGINE
name: tm-ci-quality-engine
module: creative-qa
version: "1.0.0"
description: "Scores any design, UI, or visual asset across the 12-dimension Creative Quality Rubric (0-10)."
triggers:
  - "creative quality"
  - "design review"
  - "score design"
  - "quality engine"
inputs:
  - "Design artifact (code, wireframe, image, or layout)"
outputs:
  - "12-Dimension Weighted Score Report (Pass >= 7.5/10) + prioritized improvement actions"
dependencies:
  - "scripts/score_creative_quality.py"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-QUALITY-ENGINE: tm-ci-quality-engine

## Purpose & Scope
Scores any design, UI, or visual asset across the 12-dimension Creative Quality Rubric (0-10).

## Trigger Conditions
Activate this skill when the user request matches any of: `creative quality`, `design review`, `score design`, `quality engine`.

## Input Requirements
- Design artifact (code, wireframe, image, or layout)

## Expected Outputs
- 12-Dimension Weighted Score Report (Pass >= 7.5/10) + prioritized improvement actions

## Workflow
1. Evaluate all 12 dimensions: Hierarchy, Typography, Color, Composition, Spacing, Consistency, A11y, Usability, Responsiveness, Brand, Originality, Production.
2. Fail any output with Accessibility < 8 or Production Readiness < 8.
3. Iterate through steps 7-9 of the Creative Loop until passing.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Design artifact (code, wireframe, image, or layout)`
- **Output:** `12-Dimension Weighted Score Report (Pass >= 7.5/10) + prioritized improvement actions`

## Dependencies & Provider Requirements
- **Dependencies:** scripts/score_creative_quality.py
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
