# Open-Source Research Evaluation

**Date:** 2026-11-25  
**Scope:** Evaluation of the 9 required candidate repositories and ecosystem standards.

| Repository | Stars | License | Last Push | Security & Lock-in | Verdict |
| :--- | :---: | :--- | :--- | :--- | :--- |
| `anthropics/skills` | 200,306 | Mixed (Apache-2.0 / per-skill `LICENSE.txt`) | 2026-11-16 | Low risk; markdown skills | **Adopt patterns** (`frontend-design` already installed; use `SKILL.md` frontmatter convention) |
| `anthropics/claude-code` | 157,023 | Source-available / Proprietary | 2026-11-25 | N/A (CLI runtime) | `NOT_WORTH_INSTALLING` as skill pack; reference `.claude/skills/` adapter spec only |
| `anthropics/claude-plugins-official` | 48,173 | Apache-2.0 | 2026-11-25 | Low risk | **Reference** for plugin manifest & skill discovery conventions |
| `nextlevelbuilder/ui-ux-pro-max-skill` | 154,036 | MIT | 2026-11-24 | Low risk; Python/CSV data | `ALREADY_AVAILABLE` in all 3 environments; keep intact and integrate |
| `pbakaus/impeccable` | 116,653 | Apache-2.0 | 2026-11-25 | Low risk; pure prompt/design vocabulary | **High-value inspiration** — adopt design critique, polish, and anti-slop vocabulary with Apache-2.0 attribution |
| `Leonxlnx/taste-skill` | 121,404 | MIT | 2026-11-25 | Low risk; art direction + browser QA | **High-value inspiration** — adopt art direction & reference-driven visual QA patterns with MIT attribution |
| `ArnavPuri/designskills` | 21 | MIT | 2026-09-28 | Provider-locked to Gemini 3.1 Flash Image | **Partial reference** — extract structured image prompt patterns; remove Gemini lock-in |
| `anthropics/skills/tree/main/skills/frontend-design` | (part of `anthropics/skills`) | Apache-2.0 / Anthropic `LICENSE.txt` | 2026-11-16 | Low risk | `ALREADY_AVAILABLE` in all 3 environments |
| `sanky369/vibe-building-skills` | 39 | MIT | 2026-07-12 | Mixed scope (SaaS + marketing) | **Selective reference** — ignore marketing/SEO skills (protected by Molavi Digital Marketing); reference SaaS UI patterns |

## Key Architectural Takeaways from Research
1. **Impeccable + Taste Skill** prove that generic AI designs happen when agents lack *design vocabulary*, *explicit anti-patterns*, and *post-generation critique loops*.
2. **UI/UX Pro Max** proves that structured lookup tables (palettes, font pairings, layout archetypes) dramatically reduce hallucinated styling.
3. **Provider Independence** is the biggest gap in `ArnavPuri/designskills` and local `ai-studio-image` — our `integrations/image-providers/` layer must abstract OpenAI, Gemini, Fal, Anthropic Vision, and Local/ComfyUI behind a unified interface.
4. **MIT License Compatibility**: All original `TM-Creative-Intelligence` code, specs, and skills are MIT-licensed. Where ideas/vocabularies are inspired by Apache-2.0 (`pbakaus/impeccable`, `anthropics/claude-plugins-official`) or MIT (`Leonxlnx/taste-skill`, `nextlevelbuilder/ui-ux-pro-max-skill`), upstream attribution is preserved in `NOTICE` / `LICENSE` and individual skill metadata.
