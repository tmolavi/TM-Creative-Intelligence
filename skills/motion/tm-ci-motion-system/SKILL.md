---
id: TM-CI-MOTION-SYSTEM
name: tm-ci-motion-system
module: motion
version: "1.0.0"
description: "Defines motion tokens, easing curves, duration budgets, and purposeful UI micro-interactions."
triggers:
  - "motion design"
  - "ui animation"
  - "micro-interactions"
  - "motion tokens"
inputs:
  - "UI interaction specs and brand personality"
outputs:
  - "Motion token spec (durations 120-320ms, cubic-bezier curves) + CSS/Framer/Anime.js implementation"
dependencies:
  - "TM-CI-UX-ACCESSIBILITY"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Compatible with animejs-animation & design-spells"
---

# TM-CI-MOTION-SYSTEM: tm-ci-motion-system

## Purpose & Scope
Defines motion tokens, easing curves, duration budgets, and purposeful UI micro-interactions.

## Trigger Conditions
Activate this skill when the user request matches any of: `motion design`, `ui animation`, `micro-interactions`, `motion tokens`.

## Input Requirements
- UI interaction specs and brand personality

## Expected Outputs
- Motion token spec (durations 120-320ms, cubic-bezier curves) + CSS/Framer/Anime.js implementation

## Workflow
1. Animate only GPU-composited properties (transform, opacity).
2. Provide instant fallback under @media (prefers-reduced-motion: reduce).
3. Ensure motion clarifies state transitions rather than delaying user input.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `UI interaction specs and brand personality`
- **Output:** `Motion token spec (durations 120-320ms, cubic-bezier curves) + CSS/Framer/Anime.js implementation`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-UX-ACCESSIBILITY
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
