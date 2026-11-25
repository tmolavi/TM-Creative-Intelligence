# Upgrade Opportunities

**Date:** 2026-11-25  

| Existing Skill | Current Limitation | Upgrade Strategy |
| :--- | :--- | :--- |
| `ui-visual-validator` | Lacks structured scoring and anti-slop criteria | Complement/upgrade via `TM-CI-QUALITY-ENGINE` (12-dimension rubric) and `TM-CI-ANTI-SLOP-GATE` |
| `ai-studio-image` & `image-studio` | Portuguese-only docs; hardcoded to Gemini / Stability | Replace workflow dependency with provider-independent `TM-CI-IMAGE-GENERATION` + Python provider adapters |
| `flux-image-master` | Missing on Mac Studio; Flux-only | Wrap Flux prompt patterns inside `TM-CI-IMAGE-PROMPT-ENGINE` for universal provider use |
| `persian-modern-ui-ux` | Present on Antigravity & Main Hermes, missing on Mac Studio | Sync/bridge with `TM-CI-RTL-LTR-QA` and deploy RTL QA to Mac Studio |
| `ui-ux-pro-max` | Strong base, but lacks Molavi Brand DNA and automated QA scoring | Keep `ui-ux-pro-max` intact; layer `TM-CI-MOLAVI-BRAND-CONTEXT` and `TM-CI-QUALITY-ENGINE` on top |
| `frontend-design` | Great aesthetic guidance, lacks tokenized Next.js/Tailwind v4/shadcn output contract | Keep `frontend-design` intact; pair with `TM-CI-DESIGN-TOKENS` and `TM-CI-COMPONENT-SYSTEM` |
