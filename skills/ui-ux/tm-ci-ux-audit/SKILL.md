---
id: TM-CI-UX-AUDIT
name: tm-ci-ux-audit
module: ui-ux
version: "1.0.0"
description: "Performs Nielsen heuristic evaluation, cognitive load analysis, and conversion-friction auditing on existing interfaces."
triggers:
  - "ux audit"
  - "heuristic evaluation"
  - "usability review"
  - "cognitive load"
inputs:
  - "Target URL, screenshots, or frontend component code"
outputs:
  - "Severity-ranked UX Audit Report (Critical/Major/Minor) with concrete remediation diffs"
dependencies:
  - "TM-CI-QUALITY-ENGINE"
providers:
  - "provider-independent (optional vision-qa)"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Inspired by pbakaus/impeccable (Apache-2.0) & Nielsen Heuristics"
---

# TM-CI-UX-AUDIT: tm-ci-ux-audit

## Purpose & Scope
Performs Nielsen heuristic evaluation, cognitive load analysis, and conversion-friction auditing on existing interfaces.

## Trigger Conditions
Activate this skill when the user request matches any of: `ux audit`, `heuristic evaluation`, `usability review`, `cognitive load`.

## Input Requirements
- Target URL, screenshots, or frontend component code

## Expected Outputs
- Severity-ranked UX Audit Report (Critical/Major/Minor) with concrete remediation diffs

## Workflow
1. Evaluate against all 10 Nielsen usability heuristics + Fitts's/Hick's laws.
2. Inspect form friction, unclear CTAs, feedback latency, and mobile ergonomics.
3. Produce prioritized fixes without altering SEO/GEO semantic tags.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Target URL, screenshots, or frontend component code`
- **Output:** `Severity-ranked UX Audit Report (Critical/Major/Minor) with concrete remediation diffs`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-QUALITY-ENGINE
- **Providers:** `provider-independent (optional vision-qa)`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
