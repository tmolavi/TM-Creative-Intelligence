---
id: TM-CI-UX-ARCHITECTURE
name: tm-ci-ux-architecture
module: ui-ux
version: "1.0.0"
description: "Designs information architecture, navigation hierarchies, task flows, and low-fidelity wireframes."
triggers:
  - "information architecture"
  - "wireframe"
  - "user flow"
  - "sitemap ux"
inputs:
  - "User journey map or product requirements"
outputs:
  - "IA hierarchy, navigation tree, and ASCII/Mermaid wireframes with state matrices (empty, loading, error, success)"
dependencies:
  - "TM-CI-UX-RESEARCH"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-UX-ARCHITECTURE: tm-ci-ux-architecture

## Purpose & Scope
Designs information architecture, navigation hierarchies, task flows, and low-fidelity wireframes.

## Trigger Conditions
Activate this skill when the user request matches any of: `information architecture`, `wireframe`, `user flow`, `sitemap ux`.

## Input Requirements
- User journey map or product requirements

## Expected Outputs
- IA hierarchy, navigation tree, and ASCII/Mermaid wireframes with state matrices (empty, loading, error, success)

## Workflow
1. Group content and features by mental model rather than internal org chart.
2. Design primary, secondary, and utility navigation with <= 7 top-level items.
3. Specify all 4 UI states (empty, loading, error, populated) for every view.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `User journey map or product requirements`
- **Output:** `IA hierarchy, navigation tree, and ASCII/Mermaid wireframes with state matrices (empty, loading, error, success)`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-UX-RESEARCH
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
