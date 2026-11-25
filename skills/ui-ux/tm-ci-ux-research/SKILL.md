---
id: TM-CI-UX-RESEARCH
name: tm-ci-ux-research
module: ui-ux
version: "1.0.0"
description: "Synthesizes user research, personas, jobs-to-be-done, and user journey maps before UI design begins."
triggers:
  - "user research"
  - "user journey map"
  - "persona design"
  - "jtbd"
inputs:
  - "Product brief, target audience, or existing user feedback/analytics"
outputs:
  - "Structured Persona Matrix, Jobs-to-be-Done map, and end-to-end User Journey Map (Markdown/Mermaid)"
dependencies:
  - "None (upstream discovery skill)"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-UX-RESEARCH: tm-ci-ux-research

## Purpose & Scope
Synthesizes user research, personas, jobs-to-be-done, and user journey maps before UI design begins.

## Trigger Conditions
Activate this skill when the user request matches any of: `user research`, `user journey map`, `persona design`, `jtbd`.

## Input Requirements
- Product brief, target audience, or existing user feedback/analytics

## Expected Outputs
- Structured Persona Matrix, Jobs-to-be-Done map, and end-to-end User Journey Map (Markdown/Mermaid)

## Workflow
1. Define research goal and primary user segments.
2. Map emotional highs/lows, friction points, and drop-off risks across discovery -> onboarding -> core task -> retention.
3. Output actionable UX requirements for TM-CI-UX-ARCHITECTURE.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Product brief, target audience, or existing user feedback/analytics`
- **Output:** `Structured Persona Matrix, Jobs-to-be-Done map, and end-to-end User Journey Map (Markdown/Mermaid)`

## Dependencies & Provider Requirements
- **Dependencies:** None (upstream discovery skill)
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
