---
id: TM-CI-BRAND-AUDIT
name: tm-ci-brand-audit
module: brand-intelligence
version: "1.0.0"
description: "Audits websites, decks, and social channels for visual brand consistency and multi-platform drift."
triggers:
  - "brand audit"
  - "visual consistency"
  - "brand drift check"
inputs:
  - "Brand DNA spec + sample URLs/screenshots/assets"
outputs:
  - "Brand Consistency Scorecard + remediation list for off-brand colors, fonts, or imagery"
dependencies:
  - "TM-CI-BRAND-DNA"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-BRAND-AUDIT: tm-ci-brand-audit

## Purpose & Scope
Audits websites, decks, and social channels for visual brand consistency and multi-platform drift.

## Trigger Conditions
Activate this skill when the user request matches any of: `brand audit`, `visual consistency`, `brand drift check`.

## Input Requirements
- Brand DNA spec + sample URLs/screenshots/assets

## Expected Outputs
- Brand Consistency Scorecard + remediation list for off-brand colors, fonts, or imagery

## Workflow
1. Compare live typography, hexes, spacing, and imagery against Brand DNA.
2. Flag inconsistent icon styles, mismatched aspect ratios, and outdated logos.
3. Output actionable alignment fixes.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Brand DNA spec + sample URLs/screenshots/assets`
- **Output:** `Brand Consistency Scorecard + remediation list for off-brand colors, fonts, or imagery`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-BRAND-DNA
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
