---
id: TM-CI-3D-CREATIVE
name: tm-ci-3d-creative
module: motion
version: "1.0.0"
description: "Integrates lightweight 3D scenes, shaders, and interactive spatial visuals using Three.js or Spline."
triggers:
  - "3d visual"
  - "threejs creative"
  - "spline scene"
  - "webgl ui"
inputs:
  - "Scene concept and performance budget"
outputs:
  - "Performance-budgeted 3D integration plan + lazy-loaded React wrapper"
dependencies:
  - "TM-CI-QUALITY-ENGINE"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Compatible with threejs-* & spline-3d-integration"
---

# TM-CI-3D-CREATIVE: tm-ci-3d-creative

## Purpose & Scope
Integrates lightweight 3D scenes, shaders, and interactive spatial visuals using Three.js or Spline.

## Trigger Conditions
Activate this skill when the user request matches any of: `3d visual`, `threejs creative`, `spline scene`, `webgl ui`.

## Input Requirements
- Scene concept and performance budget

## Expected Outputs
- Performance-budgeted 3D integration plan + lazy-loaded React wrapper

## Workflow
1. Lazy-load 3D canvases below or async to protect LCP.
2. Provide static fallback image for low-power/reduced-motion devices.
3. Cap polygon/draw-call budgets for mobile 60fps.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Scene concept and performance budget`
- **Output:** `Performance-budgeted 3D integration plan + lazy-loaded React wrapper`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-QUALITY-ENGINE
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
