---
id: TM-CI-TYPOGRAPHY-GRID
name: tm-ci-typography-grid
module: visual-design
version: "1.0.0"
description: "Designs modular type scales, multilingual font pairings (Latin/Persian/Arabic), and 12-column/bento grid systems."
triggers:
  - "typography scale"
  - "font pairing"
  - "grid system"
  - "editorial layout"
inputs:
  - "Target languages (fa/en/tr/az/ar) and viewport targets"
outputs:
  - "CSS/Tailwind typography scale + grid specification with RTL/LTR line-height parity"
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

# TM-CI-TYPOGRAPHY-GRID: tm-ci-typography-grid

## Purpose & Scope
Designs modular type scales, multilingual font pairings (Latin/Persian/Arabic), and 12-column/bento grid systems.

## Trigger Conditions
Activate this skill when the user request matches any of: `typography scale`, `font pairing`, `grid system`, `editorial layout`.

## Input Requirements
- Target languages (fa/en/tr/az/ar) and viewport targets

## Expected Outputs
- CSS/Tailwind typography scale + grid specification with RTL/LTR line-height parity

## Workflow
1. Pair display and body fonts (e.g., Plus Jakarta Sans + Inter; Vazirmatn for fa; IBM Plex Sans Arabic for ar).
2. Set modular scale (1.25 Major Third or 1.333 Perfect Fourth) with clamp() fluid sizing.
3. Define 12-column desktop, 8-column tablet, and 4-column mobile grids.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Target languages (fa/en/tr/az/ar) and viewport targets`
- **Output:** `CSS/Tailwind typography scale + grid specification with RTL/LTR line-height parity`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-ART-DIRECTION
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
