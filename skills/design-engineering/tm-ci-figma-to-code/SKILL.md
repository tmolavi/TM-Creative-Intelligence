---
id: TM-CI-FIGMA-TO-CODE
name: tm-ci-figma-to-code
module: design-engineering
version: "1.0.0"
description: "Translates Figma frames, auto-layout specs, and design variables into clean Next.js/Tailwind components."
triggers:
  - "figma to code"
  - "figma implementation"
  - "design to development"
inputs:
  - "Figma specs, exported JSON/tokens, or reference screenshots"
outputs:
  - "Production React/TypeScript/Tailwind code matching spacing, tokens, and responsive behavior"
dependencies:
  - "TM-CI-DESIGN-TOKENS"
  - "TM-CI-COMPONENT-SYSTEM"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-FIGMA-TO-CODE: tm-ci-figma-to-code

## Purpose & Scope
Translates Figma frames, auto-layout specs, and design variables into clean Next.js/Tailwind components.

## Trigger Conditions
Activate this skill when the user request matches any of: `figma to code`, `figma implementation`, `design to development`.

## Input Requirements
- Figma specs, exported JSON/tokens, or reference screenshots

## Expected Outputs
- Production React/TypeScript/Tailwind code matching spacing, tokens, and responsive behavior

## Workflow
1. Map Figma variables directly to semantic CSS tokens—never hardcode magic hexes.
2. Convert Figma Auto Layout to Flexbox/Grid with responsive wrap/stack rules.
3. Verify visual parity via TM-CI-FRONTEND-VISUAL-QA.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Figma specs, exported JSON/tokens, or reference screenshots`
- **Output:** `Production React/TypeScript/Tailwind code matching spacing, tokens, and responsive behavior`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-DESIGN-TOKENS, TM-CI-COMPONENT-SYSTEM
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
