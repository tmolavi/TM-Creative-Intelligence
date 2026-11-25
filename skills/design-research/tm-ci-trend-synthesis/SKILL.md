---
id: TM-CI-TREND-SYNTHESIS
name: tm-ci-trend-synthesis
module: design-research
version: "1.0.0"
description: "Filters modern UI/visual trends by durability, accessibility, and production viability—rejecting short-lived gimmicks."
triggers:
  - "design trends"
  - "trend synthesis"
  - "modern ui patterns"
inputs:
  - "Product domain and target year/platform"
outputs:
  - "Durable Pattern Brief distinguishing timeless craft from risky fads"
dependencies:
  - "TM-CI-QUALITY-ENGINE"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-TREND-SYNTHESIS: tm-ci-trend-synthesis

## Purpose & Scope
Filters modern UI/visual trends by durability, accessibility, and production viability—rejecting short-lived gimmicks.

## Trigger Conditions
Activate this skill when the user request matches any of: `design trends`, `trend synthesis`, `modern ui patterns`.

## Input Requirements
- Product domain and target year/platform

## Expected Outputs
- Durable Pattern Brief distinguishing timeless craft from risky fads

## Workflow
1. Evaluate candidate patterns against WCAG 2.2 AA, Core Web Vitals, and maintenance cost.
2. Adopt durable advances (CSS Grid subgrid, container queries, logical properties, variable fonts).
3. Reject readability-harming fads.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Product domain and target year/platform`
- **Output:** `Durable Pattern Brief distinguishing timeless craft from risky fads`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-QUALITY-ENGINE
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
