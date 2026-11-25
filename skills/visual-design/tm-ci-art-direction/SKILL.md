---
id: TM-CI-ART-DIRECTION
name: tm-ci-art-direction
module: visual-design
version: "1.0.0"
description: "Establishes non-generic visual direction, mood, lighting, surface language, and aesthetic system for a project."
triggers:
  - "art direction"
  - "visual direction"
  - "creative direction"
  - "aesthetic system"
inputs:
  - "Project domain, audience, and brand context (Molavi vs external client)"
outputs:
  - "Art Direction Brief: visual paradigm, color mood, typography voice, and anti-patterns list"
dependencies:
  - "TM-CI-BRAND-DNA"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Inspired by Leonxlnx/taste-skill (MIT) & pbakaus/impeccable (Apache-2.0)"
---

# TM-CI-ART-DIRECTION: tm-ci-art-direction

## Purpose & Scope
Establishes non-generic visual direction, mood, lighting, surface language, and aesthetic system for a project.

## Trigger Conditions
Activate this skill when the user request matches any of: `art direction`, `visual direction`, `creative direction`, `aesthetic system`.

## Input Requirements
- Project domain, audience, and brand context (Molavi vs external client)

## Expected Outputs
- Art Direction Brief: visual paradigm, color mood, typography voice, and anti-patterns list

## Workflow
1. Select the right paradigm (Editorial Minimalism, Swiss Grid, Cinematic Tech, Industrial Brutalism, Modern SaaS).
2. Define strict 'Never Do' anti-slop rules for the project.
3. Lock lighting, depth, and negative-space ratios.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Project domain, audience, and brand context (Molavi vs external client)`
- **Output:** `Art Direction Brief: visual paradigm, color mood, typography voice, and anti-patterns list`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-BRAND-DNA
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
