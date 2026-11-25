---
id: TM-CI-RTL-LTR-QA
name: tm-ci-rtl-ltr-qa
module: creative-qa
version: "1.0.0"
description: "Validates bidirectional (RTL Persian/Arabic & LTR English/Turkish/Azerbaijani) UI and editorial layouts."
triggers:
  - "rtl qa"
  - "bidi check"
  - "persian arabic ui qa"
  - "multilingual layout"
inputs:
  - "Multilingual UI or content templates (fa, en, tr, az, ar)"
outputs:
  - "RTL/LTR Parity Report verifying logical CSS, directional icons, and font line-heights"
dependencies:
  - "standards/accessibility/WCAG-CREATIVE-STANDARDS.md"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Compatible with persian-modern-ui-ux"
---

# TM-CI-RTL-LTR-QA: tm-ci-rtl-ltr-qa

## Purpose & Scope
Validates bidirectional (RTL Persian/Arabic & LTR English/Turkish/Azerbaijani) UI and editorial layouts.

## Trigger Conditions
Activate this skill when the user request matches any of: `rtl qa`, `bidi check`, `persian arabic ui qa`, `multilingual layout`.

## Input Requirements
- Multilingual UI or content templates (fa, en, tr, az, ar)

## Expected Outputs
- RTL/LTR Parity Report verifying logical CSS, directional icons, and font line-heights

## Workflow
1. Verify dir='rtl' on fa/ar and dir='ltr' on en/tr/az.
2. Check that directional icons (arrows, chevrons) mirror appropriately while media/code blocks stay LTR.
3. Verify Persian/Arabic line-height >= 1.7 and zero clipped diacritics.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Multilingual UI or content templates (fa, en, tr, az, ar)`
- **Output:** `RTL/LTR Parity Report verifying logical CSS, directional icons, and font line-heights`

## Dependencies & Provider Requirements
- **Dependencies:** standards/accessibility/WCAG-CREATIVE-STANDARDS.md
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
