# TM-Creative-Intelligence

**Universal Creative, Design & Visual Intelligence Ecosystem for AI Agents**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.0-emerald.svg)](VERSION)
[![Skills](https://img.shields.io/badge/canonical%20skills-32-indigo.svg)](#modules)

> **Documentation:** [English](README.md) | [فارسی](README.fa.md) | [Türkçe](README.tr.md) | [Azərbaycanca](README.az.md) | [العربية](README.ar.md)

---

## What is TM-Creative-Intelligence?

`TM-Creative-Intelligence` is a modular, provider-independent creative intelligence layer built for the **TM / Molavi Brand OS** ecosystem. It equips autonomous AI agents—**Antigravity**, **Main Hermes**, **Hermes Personal Desktop**, and **Claude Code-compatible runtimes**—with production-grade UI/UX architecture, art direction, AI image intelligence, design engineering, motion direction, brand governance, and anti-slop quality assurance.

## Why It Exists

Most AI-generated interfaces and visuals suffer from predictable "AI slop": repetitive 3-card SaaS grids, gratuitous purple-indigo gradients, unmotivated glassmorphism, weak typography, and vendor-locked image scripts. `TM-Creative-Intelligence` solves this by combining:

1. **A 12-Dimension Creative Quality Engine** (`standards/design-quality/CREATIVE-QUALITY-ENGINE.md`) with a mandatory 10-step creative loop and Anti-Slop Gate.
2. **Strict Domain Separation from SEO/GEO** (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`) so existing SEO, GEO, and Digital Marketing engines (`molavi-digital-marketing`, `seo-geo-master`, `molavi-pro-publisher-standard`) remain completely independent and intact.
3. **Provider-Independent Image Adapters** (`integrations/image-providers/`) supporting OpenAI, Google Gemini, Fal.ai, Anthropic Vision, and Local ComfyUI with zero hardcoded keys.
4. **Environment-Isolated Deployment** across Antigravity, Main Hermes (server), and Hermes Personal Desktop (Mac Studio).

---

## Architecture

```mermaid
flowchart TB
    Canonical["Canonical Skills (32 TM-CI-* Skills across 9 Modules)"]
    QE["Creative Quality Engine (12-Dimension Scorer + Anti-Slop Gate)"]
    DNA["Brand Context (Molavi Brand DNA / External Client DNA)"]
    Providers["Provider-Independent Image Adapters (Gemini | OpenAI | Fal | ComfyUI | Anthropic Vision)"]
    SEOGEO["SEO/GEO Interface Contract (molavi-digital-marketing | seo-images | molavi-pro-publisher-standard)"]

    Canonical --> QE
    Canonical --> DNA
    Canonical --> Providers
    Canonical <--> SEOGEO

    Canonical --> AG["Antigravity Adapter"]
    Canonical --> MH["Main Hermes Adapter"]
    Canonical --> MAC["Hermes Personal Desktop Adapter"]
    Canonical --> CC["Claude Code / Universal Adapter"]
```

---

## Modules

| Module | Directory | Skills | Focus |
| :--- | :--- | :---: | :--- |
| **A. UI/UX Intelligence** | `skills/ui-ux/` | 4 | User research, IA/wireframes, heuristic UX audit, WCAG 2.2 AA accessibility |
| **B. Visual Design** | `skills/visual-design/` | 4 | Art direction, typography & grids, editorial visuals, social/poster design |
| **C. Image Intelligence** | `skills/image-intelligence/` | 4 | Structured prompting, provider-independent generation, editing, series consistency |
| **D. Web Design** | `skills/web-design/` | 4 | Landing page architecture, SaaS dashboards, responsive layouts, conversion UX |
| **E. Design Engineering** | `skills/design-engineering/` | 4 | W3C/Tailwind v4 tokens, React/shadcn components, Figma-to-Code, visual QA |
| **F. Motion Intelligence** | `skills/motion/` | 3 | Motion tokens & micro-interactions, storyboarding, budgeted 3D (Three.js/Spline) |
| **G. Brand Intelligence** | `skills/brand-intelligence/` | 3 | External Brand DNA, visual brand auditing, isolated Molavi Brand DNA |
| **H. Creative QA** | `skills/creative-qa/` | 3 | 12-dimension Quality Engine, Anti-Slop Gate, RTL/LTR bidirectional QA |
| **I. Design Research** | `skills/design-research/` | 3 | Reference mining, competitive visual positioning, durable trend synthesis |

---

## Installation

### 1. Clone & Validate
```bash
git clone https://github.com/tmolavi/TM-Creative-Intelligence.git
cd TM-Creative-Intelligence
python3 scripts/validate_skills.py
python3 scripts/build_adapters.py
pytest
```

### 2. Deploy to Target Environments
- **Antigravity**: Copy `adapters/antigravity/tm-creative-intelligence` to `~/.gemini/config/skills/tm-creative-intelligence`
- **Main Hermes**: Copy `adapters/hermes/creative/tm-creative-intelligence` to `~/.hermes/skills/creative/tm-creative-intelligence`
- **Hermes Personal Desktop (Mac)**: Copy `adapters/hermes/creative/tm-creative-intelligence` to `~/.hermes/skills/creative/tm-creative-intelligence` on your Mac (never copy server `.env` credentials)
- **Claude Code**: Copy `adapters/claude-code/.claude/skills/tm-creative-intelligence` to `.claude/skills/tm-creative-intelligence`

See localized guides: [English](docs/en/INSTALLATION.md) · [فارسی](docs/fa/INSTALLATION.md) · [Türkçe](docs/tr/INSTALLATION.md) · [Azərbaycan](docs/az/INSTALLATION.md) · [العربية](docs/ar/INSTALLATION.md).

---

## Provider Adapters & Security

All image/vision adapters in `integrations/image-providers/adapters.py` read credentials exclusively from runtime environment variables (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `ANTHROPIC_API_KEY`, `COMFYUI_URL`). Zero secrets or session files are stored in this repository. See [SECURITY.md](SECURITY.md).

## Roadmap & Contributing

- [ROADMAP.md](ROADMAP.md)
- [CONTRIBUTING.md](CONTRIBUTING.md)
- [CHANGELOG.md](CHANGELOG.md)

## AI Models, APIs & Integrations

All image, vision, and LLM adapters in `TM-Creative-Intelligence` are **provider-agnostic** (`GEMINI_API_KEY`, `OPENAI_API_KEY`, `FAL_KEY`, `ANTHROPIC_API_KEY`, `COMFYUI_URL`) with zero hardcoded keys and local ComfyUI/FLUX support. See [`docs/MOLAVI-AI-MODEL-API-STANDARD.md`](docs/MOLAVI-AI-MODEL-API-STANDARD.md) for the full provider matrix and `.env` configuration templates.

## Related Research & Articles

- **[Creative Intelligence: SEO & GEO Design Integration](https://molavi.pro/notes/creative-intelligence-seo-geo-integration)** — How visual design systems integrate with SEO/GEO without breaking semantic crawlability.
- **[TM-Creative-Intelligence: Universal Visual Layer](https://molavi.pro/notes/tm-creative-intelligence-universal-layer)** — Architectural overview of the 12-dimension Creative Quality Engine and Anti-Slop Gate.

## License

MIT License — see [LICENSE](LICENSE) for full terms and upstream attributions (`anthropics/skills`, `pbakaus/impeccable`, `Leonxlnx/taste-skill`, `nextlevelbuilder/ui-ux-pro-max-skill`).

<!-- ECOSYSTEM_INTEGRATION_START -->
## Architecture & Ecosystem Integration

- **Ecosystem Layer**: `Layer 5: Runtime & Applications`
- **Role**: Creative, design, and visual intelligence layer consuming `molavi-agentic-os` skill contracts and `tm-second-brain` memory.
- **Core OS**: [`molavi-agentic-os`](https://github.com/tmolavi/molavi-agentic-os) | **Evolving Memory**: [`tm-second-brain`](https://github.com/tmolavi/tm-second-brain) | **MCP GEO Facade**: [`mcp-geo-server`](https://github.com/tmolavi/mcp-geo-server)
<!-- ECOSYSTEM_INTEGRATION_END -->
