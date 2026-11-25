# Contributing to TM-Creative-Intelligence

Thank you for contributing to **TM-Creative-Intelligence**!

## Guidelines
1. **Canonical Format First**: Every skill must follow `standards/skill-specification/CANONICAL-SKILL-SPEC.md` and carry a unique `TM-CI-*` identifier.
2. **Preserve SEO/GEO Boundaries**: Do not add keyword research, technical SEO auditing, or GEO citation logic inside creative skills. Use `standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`.
3. **Provider Independence**: Never hardcode a single AI vendor or API key. Use `integrations/image-providers/`.
4. **Quality & Validation**: Run `python3 scripts/validate_skills.py`, `python3 scripts/validate_i18n.py`, and `pytest` before opening a pull request.
5. **License Compatibility**: Only contribute MIT-compatible or Apache-2.0-compatible material with explicit attribution.
