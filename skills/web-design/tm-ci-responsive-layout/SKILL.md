---
id: TM-CI-RESPONSIVE-LAYOUT
name: tm-ci-responsive-layout
module: web-design
version: "1.0.0"
description: "Engineers fluid mobile-first, tablet, and desktop layouts using CSS Grid, Flexbox, and container queries."
triggers:
  - "responsive design"
  - "mobile-first"
  - "container queries"
  - "breakpoint layout"
inputs:
  - "Target components or page layout"
outputs:
  - "Fluid responsive CSS/Tailwind implementation verified across 375px, 768px, 1280px, 1536px"
dependencies:
  - "TM-CI-TYPOGRAPHY-GRID"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-RESPONSIVE-LAYOUT: tm-ci-responsive-layout

## Purpose & Scope
Engineers fluid mobile-first, tablet, and desktop layouts using CSS Grid, Flexbox, and container queries.

## Trigger Conditions
Activate this skill when the user request matches any of: `responsive design`, `mobile-first`, `container queries`, `breakpoint layout`.

## Input Requirements
- Target components or page layout

## Expected Outputs
- Fluid responsive CSS/Tailwind implementation verified across 375px, 768px, 1280px, 1536px

## Workflow
1. Start from 375px mobile viewport with zero horizontal overflow.
2. Use CSS logical properties (ps/pe/ms/me) for automatic RTL/LTR support.
3. Reserve explicit media aspect ratios to guarantee CLS <= 0.1.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Target components or page layout`
- **Output:** `Fluid responsive CSS/Tailwind implementation verified across 375px, 768px, 1280px, 1536px`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-TYPOGRAPHY-GRID
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
