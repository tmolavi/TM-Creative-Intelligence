---
id: TM-CI-UX-ACCESSIBILITY
name: tm-ci-ux-accessibility
module: ui-ux
version: "1.0.0"
description: "Audits and enforces WCAG 2.2 AA/AAA accessibility, keyboard navigation, ARIA semantics, and contrast ratios."
triggers:
  - "accessibility audit"
  - "wcag 2.2"
  - "a11y check"
  - "contrast audit"
inputs:
  - "HTML/JSX/CSS source or live DOM"
outputs:
  - "WCAG 2.2 AA compliance report + accessible ARIA/focus/contrast patches"
dependencies:
  - "standards/accessibility/WCAG-CREATIVE-STANDARDS.md"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-UX-ACCESSIBILITY: tm-ci-ux-accessibility

## Purpose & Scope
Audits and enforces WCAG 2.2 AA/AAA accessibility, keyboard navigation, ARIA semantics, and contrast ratios.

## Trigger Conditions
Activate this skill when the user request matches any of: `accessibility audit`, `wcag 2.2`, `a11y check`, `contrast audit`.

## Input Requirements
- HTML/JSX/CSS source or live DOM

## Expected Outputs
- WCAG 2.2 AA compliance report + accessible ARIA/focus/contrast patches

## Workflow
1. Verify contrast >= 4.5:1 (normal) and >= 3.0:1 (large/UI).
2. Audit keyboard tab order, :focus-visible rings, and landmark roles.
3. Verify touch targets >= 44x44px and prefers-reduced-motion support.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `HTML/JSX/CSS source or live DOM`
- **Output:** `WCAG 2.2 AA compliance report + accessible ARIA/focus/contrast patches`

## Dependencies & Provider Requirements
- **Dependencies:** standards/accessibility/WCAG-CREATIVE-STANDARDS.md
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
