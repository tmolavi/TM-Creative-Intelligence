# Creative Gap Analysis

**Project:** TM-Creative-Intelligence  
**Date:** 2026-11-25  

---

## 1. Classification Matrix

| Capability Area | Classification | Current State | Action Required |
| :--- | :--- | :--- | :--- |
| **UI/UX Research & Journey Mapping** | `MISSING` | No dedicated user research, persona, or journey mapping skill in any environment | Build `TM-CI-UX-RESEARCH` & `TM-CI-UX-ARCHITECTURE` |
| **Heuristic Evaluation & UX Auditing** | `NEEDS_UPGRADE` | Fragmented across `ui-review` (StyleSeed-locked) and `web-design-guidelines` | Build unified `TM-CI-UX-AUDIT` |
| **Accessibility (WCAG 2.2 AA/AAA + RTL)** | `NEEDS_UPGRADE` | `ui-a11y` is StyleSeed-only; `flutter_a11y_agent` is Flutter-only | Build `TM-CI-UX-ACCESSIBILITY` & `TM-CI-RTL-LTR-QA` |
| **Art Direction & Visual Hierarchy** | `NEEDS_UPGRADE` | Scattered across `high-end-visual-design`, `minimalist-ui`, `frontend-design` | Build `TM-CI-ART-DIRECTION` & `TM-CI-TYPOGRAPHY-GRID` |
| **Editorial, Poster & Social Visuals** | `MISSING` | `baoyu-infographic` exists in Hermes only; `article-illustrations` is Grav-IP locked | Build `TM-CI-EDITORIAL-VISUAL` & `TM-CI-SOCIAL-POSTER` |
| **Provider-Independent Image Intelligence** | `MISSING` | `fal-*`, `ai-studio-image`, `flux-image-master` are fragmented and provider-locked | Build `TM-CI-IMAGE-*` + Python provider adapter layer |
| **Image Consistency & Brand Visual Series** | `MISSING` | No character/style/palette consistency workflow across series | Build `TM-CI-IMAGE-CONSISTENCY` |
| **Landing Page & SaaS Dashboard Architecture** | `ALREADY_AVAILABLE` / `NEEDS_UPGRADE` | `ui-ux-pro-max` + `landing-page-generator` exist; `landing-page-generator` mixes marketing copy | Build `TM-CI-LANDING-ARCHITECT` & `TM-CI-SAAS-DASHBOARD` with clean SEO/GEO interface |
| **Design Tokens & Figma-to-Code** | `NEEDS_UPGRADE` | `ui-tokens` is StyleSeed-locked; `tailwind-design-system` lacks Figma token bridge | Build `TM-CI-DESIGN-TOKENS` & `TM-CI-FIGMA-TO-CODE` |
| **Motion Storyboarding & Video Direction** | `NEEDS_UPGRADE` | `manim-video` / `TM-neural-hud-video-studio` are specialized; no general storyboarder | Build `TM-CI-STORYBOARD-VIDEO` & `TM-CI-MOTION-SYSTEM` |
| **Brand Identity, DNA & Visual Auditing** | `MISSING` | No brand guideline generator or visual brand auditor exists anywhere | Build `TM-CI-BRAND-DNA`, `TM-CI-BRAND-AUDIT`, `TM-CI-MOLAVI-BRAND-CONTEXT` |
| **Creative Quality Engine (Anti-Slop Gate)** | `MISSING` | No 12-dimension scoring rubric or 10-step creative loop | Build `TM-CI-QUALITY-ENGINE` & `TM-CI-ANTI-SLOP-GATE` |
| **Design Research & Reference Mining** | `MISSING` | No structured competitive visual audit or reference synthesis workflow | Build `TM-CI-REFERENCE-MINING`, `TM-CI-COMPETITIVE-VISUAL`, `TM-CI-TREND-SYNTHESIS` |
| **Grav Character IP (`article-illustrations`)** | `INCOMPATIBLE` | Hardcoded to third-party "Grav" character IP | Do not deploy to Molavi Brand workflows |
| **StyleSeed Toss (`ui-page`, `ui-pattern`)** | `OPTIONAL` | Coupled to StyleSeed Toss component library | Keep in Antigravity if needed; do not force into TM-Creative-Intelligence core |
| **Duplicate UI/UX (`ui-ux-designer`)** | `DUPLICATE` | Redundant with `ui-ux-pro-max` | Deprecate in favor of `ui-ux-pro-max` + `TM-CI-UX-*` |
| **Claude Code CLI Repo** | `NOT_WORTH_INSTALLING` | Terminal agent runtime, not a portable creative skill pack | Reference only for `.claude/skills` adapter spec |
