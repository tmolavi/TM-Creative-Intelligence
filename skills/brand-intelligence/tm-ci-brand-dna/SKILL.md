---
id: TM-CI-BRAND-DNA
name: tm-ci-brand-dna
module: brand-intelligence
version: "1.0.0"
description: "Extracts or authors comprehensive Brand Identity & Visual Guidelines for any external project or product."
triggers:
  - "brand guidelines"
  - "brand identity"
  - "visual identity"
  - "brand dna"
inputs:
  - "Company/product positioning, values, audience, and existing assets"
outputs:
  - "Brand DNA Specification (Logo rules, Color system, Typography, Imagery style, Tone, Do/Don't)"
dependencies:
  - "None"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-BRAND-DNA: tm-ci-brand-dna

## Purpose & Scope
Extracts or authors comprehensive Brand Identity & Visual Guidelines for any external project or product.

## Trigger Conditions
Activate this skill when the user request matches any of: `brand guidelines`, `brand identity`, `visual identity`, `brand dna`.

## Input Requirements
- Company/product positioning, values, audience, and existing assets

## Expected Outputs
- Brand DNA Specification (Logo rules, Color system, Typography, Imagery style, Tone, Do/Don't)

## Workflow
1. Keep external client Brand DNA strictly separate from Molavi Brand DNA.
2. Define primary/secondary palettes with WCAG-verified text pairings.
3. Document logo clear-space, minimum sizes, and co-branding rules.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Company/product positioning, values, audience, and existing assets`
- **Output:** `Brand DNA Specification (Logo rules, Color system, Typography, Imagery style, Tone, Do/Don't)`

## Dependencies & Provider Requirements
- **Dependencies:** None
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
