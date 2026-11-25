---
id: TM-CI-COMPONENT-SYSTEM
name: tm-ci-component-system
module: design-engineering
version: "1.0.0"
description: "Builds reusable, accessible React + TypeScript + Tailwind + shadcn/ui component architectures."
triggers:
  - "component system"
  - "shadcn components"
  - "design system react"
  - "ui library"
inputs:
  - "Design tokens + required UI primitives"
outputs:
  - "Typed TypeScript/React components with variants (CVA), keyboard a11y, and Storybook/usage examples"
dependencies:
  - "TM-CI-DESIGN-TOKENS"
  - "TM-CI-UX-ACCESSIBILITY"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-COMPONENT-SYSTEM: tm-ci-component-system

## Purpose & Scope
Builds reusable, accessible React + TypeScript + Tailwind + shadcn/ui component architectures.

## Trigger Conditions
Activate this skill when the user request matches any of: `component system`, `shadcn components`, `design system react`, `ui library`.

## Input Requirements
- Design tokens + required UI primitives

## Expected Outputs
- Typed TypeScript/React components with variants (CVA), keyboard a11y, and Storybook/usage examples

## Workflow
1. Compose on Radix/shadcn primitives rather than reinventing focus/portal logic.
2. Enforce strict TypeScript props and accessible defaults.
3. Keep components small, composable, and SSR-safe for Next.js App Router.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Design tokens + required UI primitives`
- **Output:** `Typed TypeScript/React components with variants (CVA), keyboard a11y, and Storybook/usage examples`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-DESIGN-TOKENS, TM-CI-UX-ACCESSIBILITY
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
