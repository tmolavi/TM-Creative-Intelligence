---
id: TM-CI-ANTI-SLOP-GATE
name: tm-ci-anti-slop-gate
module: creative-qa
version: "1.0.0"
description: "Detects and eliminates stereotypical AI design clichés before delivery."
triggers:
  - "anti slop"
  - "generic ai design check"
  - "polish ui"
inputs:
  - "Generated UI code, landing page, or visual prompt"
outputs:
  - "Pass/Fail Anti-Slop Audit + concrete replacements for cliché patterns"
dependencies:
  - "TM-CI-QUALITY-ENGINE"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Inspired by pbakaus/impeccable (Apache-2.0) & Leonxlnx/taste-skill (MIT)"
---

# TM-CI-ANTI-SLOP-GATE: tm-ci-anti-slop-gate

## Purpose & Scope
Detects and eliminates stereotypical AI design clichés before delivery.

## Trigger Conditions
Activate this skill when the user request matches any of: `anti slop`, `generic ai design check`, `polish ui`.

## Input Requirements
- Generated UI code, landing page, or visual prompt

## Expected Outputs
- Pass/Fail Anti-Slop Audit + concrete replacements for cliché patterns

## Workflow
1. Flag gratuitous purple-indigo gradients, unmotivated glassmorphism, and identical 3-card icon grids.
2. Flag cliché stock portraits and meaningless floating badges.
3. Replace with intentional typography, real structural hierarchy, and authentic domain visuals.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Generated UI code, landing page, or visual prompt`
- **Output:** `Pass/Fail Anti-Slop Audit + concrete replacements for cliché patterns`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-QUALITY-ENGINE
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
