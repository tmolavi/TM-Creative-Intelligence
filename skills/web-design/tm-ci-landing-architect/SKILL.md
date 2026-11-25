---
id: TM-CI-LANDING-ARCHITECT
name: tm-ci-landing-architect
module: web-design
version: "1.0.0"
description: "Architects high-craft, conversion-focused landing pages for Next.js/React/Tailwind while honoring SEO/GEO interfaces."
triggers:
  - "landing page design"
  - "website design"
  - "hero section"
  - "saas landing"
inputs:
  - "Product/offer brief + SEO semantic outline (from molavi-digital-marketing if SEO-targeted)"
outputs:
  - "Responsive Next.js/Tailwind section architecture with semantic HTML landmarks"
dependencies:
  - "standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Compatible with ui-ux-pro-max (MIT) & frontend-design (Apache-2.0)"
---

# TM-CI-LANDING-ARCHITECT: tm-ci-landing-architect

## Purpose & Scope
Architects high-craft, conversion-focused landing pages for Next.js/React/Tailwind while honoring SEO/GEO interfaces.

## Trigger Conditions
Activate this skill when the user request matches any of: `landing page design`, `website design`, `hero section`, `saas landing`.

## Input Requirements
- Product/offer brief + SEO semantic outline (from molavi-digital-marketing if SEO-targeted)

## Expected Outputs
- Responsive Next.js/Tailwind section architecture with semantic HTML landmarks

## Workflow
1. Consume SEO H1/H2/schema slots without altering search strategy.
2. Design above-the-fold clarity: Value Proposition + Visual Proof + Primary CTA.
3. Eliminate generic 3-column icon-box clichés.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Product/offer brief + SEO semantic outline (from molavi-digital-marketing if SEO-targeted)`
- **Output:** `Responsive Next.js/Tailwind section architecture with semantic HTML landmarks`

## Dependencies & Provider Requirements
- **Dependencies:** standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
