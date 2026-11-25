---
id: TM-CI-FRONTEND-VISUAL-QA
name: tm-ci-frontend-visual-QA
module: design-engineering
version: "1.0.0"
description: "Runs automated visual, DOM, layout, contrast, and responsive QA on implemented frontend code."
triggers:
  - "frontend visual qa"
  - "visual regression"
  - "ui bug check"
  - "layout qa"
inputs:
  - "Local dev URL or built Next.js/React components"
outputs:
  - "Visual QA checklist results across desktop/mobile and RTL/LTR with concrete CSS/JSX fixes"
dependencies:
  - "TM-CI-QUALITY-ENGINE"
providers:
  - "provider-independent (Chrome DevTools / Playwright optional)"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-FRONTEND-VISUAL-QA: tm-ci-frontend-visual-QA

## Purpose & Scope
Runs automated visual, DOM, layout, contrast, and responsive QA on implemented frontend code.

## Trigger Conditions
Activate this skill when the user request matches any of: `frontend visual qa`, `visual regression`, `ui bug check`, `layout qa`.

## Input Requirements
- Local dev URL or built Next.js/React components

## Expected Outputs
- Visual QA checklist results across desktop/mobile and RTL/LTR with concrete CSS/JSX fixes

## Workflow
1. Inspect rendered DOM for overflow, clipped text, broken images, and z-index collisions.
2. Test dark/light mode and RTL/LTR switching.
3. Verify zero console errors and CLS-safe image dimensions.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Local dev URL or built Next.js/React components`
- **Output:** `Visual QA checklist results across desktop/mobile and RTL/LTR with concrete CSS/JSX fixes`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-QUALITY-ENGINE
- **Providers:** `provider-independent (Chrome DevTools / Playwright optional)`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
