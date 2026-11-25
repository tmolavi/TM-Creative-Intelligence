---
id: TM-CI-DESIGN-TOKENS
name: tm-ci-design-tokens
module: design-engineering
version: "1.0.0"
description: "Generates W3C Design Tokens JSON, Tailwind CSS v4 @theme variables, and dark/light semantic palettes."
triggers:
  - "design tokens"
  - "tailwind theme"
  - "css variables"
  - "color tokens"
inputs:
  - "Brand palette, typography scale, spacing/radius preferences"
outputs:
  - "tokens.json + globals.css (@theme) with semantic light/dark surfaces"
dependencies:
  - "TM-CI-ART-DIRECTION"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-DESIGN-TOKENS: tm-ci-design-tokens

## Purpose & Scope
Generates W3C Design Tokens JSON, Tailwind CSS v4 @theme variables, and dark/light semantic palettes.

## Trigger Conditions
Activate this skill when the user request matches any of: `design tokens`, `tailwind theme`, `css variables`, `color tokens`.

## Input Requirements
- Brand palette, typography scale, spacing/radius preferences

## Expected Outputs
- tokens.json + globals.css (@theme) with semantic light/dark surfaces

## Workflow
1. Define primitive tokens first, then semantic aliases (--bg-surface, --text-primary, --accent).
2. Validate WCAG contrast for every foreground/background token pair.
3. Export Tailwind v4 @theme block and JSON.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Brand palette, typography scale, spacing/radius preferences`
- **Output:** `tokens.json + globals.css (@theme) with semantic light/dark surfaces`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-ART-DIRECTION
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
