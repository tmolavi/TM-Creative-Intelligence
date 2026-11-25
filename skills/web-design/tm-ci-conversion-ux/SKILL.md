---
id: TM-CI-CONVERSION-UX
name: tm-ci-conversion-ux
module: web-design
version: "1.0.0"
description: "Optimizes visual hierarchy, trust signals, form ergonomics, and CTA clarity without dark patterns."
triggers:
  - "conversion ux"
  - "form ux"
  - "cta hierarchy"
  - "trust design"
inputs:
  - "Landing or checkout/signup flow + CRO brief from digital marketing"
outputs:
  - "UX friction fixes, progressive form layout, and accessible CTA hierarchy"
dependencies:
  - "standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-CONVERSION-UX: tm-ci-conversion-ux

## Purpose & Scope
Optimizes visual hierarchy, trust signals, form ergonomics, and CTA clarity without dark patterns.

## Trigger Conditions
Activate this skill when the user request matches any of: `conversion ux`, `form ux`, `cta hierarchy`, `trust design`.

## Input Requirements
- Landing or checkout/signup flow + CRO brief from digital marketing

## Expected Outputs
- UX friction fixes, progressive form layout, and accessible CTA hierarchy

## Workflow
1. Reduce cognitive load around primary conversion actions.
2. Use inline validation, clear error recovery, and transparent pricing/trust blocks.
3. Defer offer copywriting to cro-sales-maximizer when in Molavi Marketing mode.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Landing or checkout/signup flow + CRO brief from digital marketing`
- **Output:** `UX friction fixes, progressive form layout, and accessible CTA hierarchy`

## Dependencies & Provider Requirements
- **Dependencies:** standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
