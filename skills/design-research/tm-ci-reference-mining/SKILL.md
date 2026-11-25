---
id: TM-CI-REFERENCE-MINING
name: tm-ci-reference-mining
module: design-research
version: "1.0.0"
description: "Gathers and deconstructs high-craft visual references into reusable structural and typographic patterns."
triggers:
  - "design references"
  - "visual inspiration"
  - "reference mining"
inputs:
  - "Domain, product category, and target aesthetic"
outputs:
  - "Annotated Reference Matrix (3-5 references with layout, type, color, and interaction takeaways)"
dependencies:
  - "None"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Inspired by Leonxlnx/taste-skill (MIT)"
---

# TM-CI-REFERENCE-MINING: tm-ci-reference-mining

## Purpose & Scope
Gathers and deconstructs high-craft visual references into reusable structural and typographic patterns.

## Trigger Conditions
Activate this skill when the user request matches any of: `design references`, `visual inspiration`, `reference mining`.

## Input Requirements
- Domain, product category, and target aesthetic

## Expected Outputs
- Annotated Reference Matrix (3-5 references with layout, type, color, and interaction takeaways)

## Workflow
1. Select domain-authentic benchmarks (editorial, fintech, developer tools, luxury, etc.).
2. Extract structural ratios, type contrast, and spacing—never copy brand assets.
3. Synthesize into concrete parameters for TM-CI-ART-DIRECTION.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Domain, product category, and target aesthetic`
- **Output:** `Annotated Reference Matrix (3-5 references with layout, type, color, and interaction takeaways)`

## Dependencies & Provider Requirements
- **Dependencies:** None
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
