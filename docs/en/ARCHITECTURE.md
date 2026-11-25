# Architecture Guide (English)

## 1. Canonical-First Design
Every skill lives in `skills/<module>/<skill-slug>/SKILL.md` following `standards/skill-specification/CANONICAL-SKILL-SPEC.md`. The compiler (`scripts/build_adapters.py`) generates target adapters without duplicating source logic:
- `adapters/antigravity/`
- `adapters/hermes/`
- `adapters/claude-code/`
- `adapters/universal/skills-manifest.json`

## 2. Creative Quality Engine & Brand Isolation
- **Creative Quality Engine** (`standards/design-quality/CREATIVE-QUALITY-ENGINE.md` & `scripts/score_creative_quality.py`) enforces a weighted passing score `>= 7.5/10` and zero Anti-Slop violations.
- **Molavi Brand DNA** (`standards/brand-guidelines/MOLAVI-BRAND-DNA.md`) is strictly scoped to `molavi.pro` and TM Brand OS deliverables; external projects use `TM-CI-BRAND-DNA`.

## 3. SEO/GEO Interface Contract
Creative Intelligence owns visual craft, UX, design tokens, and asset generation. Digital Marketing owns keyword research, search intent, technical SEO, GEO citations, and CRO copy.
