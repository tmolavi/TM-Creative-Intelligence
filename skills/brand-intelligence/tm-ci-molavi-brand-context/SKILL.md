---
id: TM-CI-MOLAVI-BRAND-CONTEXT
name: tm-ci-molavi-brand-context
module: brand-intelligence
version: "1.0.0"
description: "Applies Taqi Molavi / Molavi.pro visual identity exclusively to official TM & Molavi.pro deliverables."
triggers:
  - "molavi brand"
  - "molavi.pro visual"
  - "tm brand dna"
inputs:
  - "Official Molavi.pro article, repo asset, or TM ecosystem UI task"
outputs:
  - "Molavi-aligned art direction, 16:9 editorial cover specs (7-10% safe padding), and typography rules"
dependencies:
  - "standards/brand-guidelines/MOLAVI-BRAND-DNA.md"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-MOLAVI-BRAND-CONTEXT: tm-ci-molavi-brand-context

## Purpose & Scope
Applies Taqi Molavi / Molavi.pro visual identity exclusively to official TM & Molavi.pro deliverables.

## Trigger Conditions
Activate this skill when the user request matches any of: `molavi brand`, `molavi.pro visual`, `tm brand dna`.

## Input Requirements
- Official Molavi.pro article, repo asset, or TM ecosystem UI task

## Expected Outputs
- Molavi-aligned art direction, 16:9 editorial cover specs (7-10% safe padding), and typography rules

## Workflow
1. Verify task actually belongs to Molavi.pro / TM Brand OS (never force on external clients).
2. Apply minimalist cinematic tech editorial palette and generous negative space.
3. Place subtle Molavi.pro signature in bottom-right safe zone when appropriate.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Official Molavi.pro article, repo asset, or TM ecosystem UI task`
- **Output:** `Molavi-aligned art direction, 16:9 editorial cover specs (7-10% safe padding), and typography rules`

## Dependencies & Provider Requirements
- **Dependencies:** standards/brand-guidelines/MOLAVI-BRAND-DNA.md
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
