---
id: TM-CI-IMAGE-PROMPT-ENGINE
name: tm-ci-image-prompt-engine
module: image-intelligence
version: "1.0.0"
description: "Constructs structured, camera-and-lighting-aware image prompts without provider lock-in."
triggers:
  - "image prompt"
  - "prompt engineering for images"
  - "cinematic prompt"
inputs:
  - "Subject, art direction, aspect ratio, and target style"
outputs:
  - "Provider-neutral structured prompt + negative prompt + seed/style parameters"
dependencies:
  - "TM-CI-ART-DIRECTION"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Inspired by ArnavPuri/designskills (MIT) & flux-image-master"
---

# TM-CI-IMAGE-PROMPT-ENGINE: tm-ci-image-prompt-engine

## Purpose & Scope
Constructs structured, camera-and-lighting-aware image prompts without provider lock-in.

## Trigger Conditions
Activate this skill when the user request matches any of: `image prompt`, `prompt engineering for images`, `cinematic prompt`.

## Input Requirements
- Subject, art direction, aspect ratio, and target style

## Expected Outputs
- Provider-neutral structured prompt + negative prompt + seed/style parameters

## Workflow
1. Decompose prompt into Subject, Composition, Lighting, Materiality, Camera/Lens, and Negative Constraints.
2. Strip buzzwords ('hyperrealistic 8k trending on artstation') in favor of concrete physical descriptors.
3. Compile to target adapter format (Gemini, OpenAI, Fal, or ComfyUI).

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Subject, art direction, aspect ratio, and target style`
- **Output:** `Provider-neutral structured prompt + negative prompt + seed/style parameters`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-ART-DIRECTION
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
