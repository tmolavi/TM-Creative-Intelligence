# Existing Capabilities Audit — All Three Environments

**Audit Date:** 2026-11-25  
**Auditor:** TM-Creative-Intelligence Autonomous Architecture Team  
**Scope:** Read-only inspection of Antigravity, Main Hermes, and Hermes Personal Desktop (`mac-studio`)

---

## 1. Environment Summary

| Environment | Host / OS | Skills Root | Total Skills Found | Creative / UI-UX / Media Skills | SEO / GEO / Marketing Skills |
| :--- | :--- | :--- | :---: | :---: | :---: |
| **Antigravity** | `ubuntu-8gb-hel1-1` (Linux ARM64) | `/home/taqi/.gemini/config/skills/` | 278 | 36 | 24 |
| **Main Hermes** | `ubuntu-8gb-hel1-1` (Linux ARM64) | `/home/taqi/.hermes/skills/` | 288 | 31 | 26 |
| **Hermes Personal Desktop** | `taghis-Laptop.local` (`mac-studio`, Darwin ARM64) | `/Users/taghimolavi/.hermes/skills/` | 220 | 26 | 22 |

---

## 2. Antigravity Inventory (Creative, Visual, UI/UX, Motion, Image)

| Skill Name | Category | Status / Quality | License / Source | Notes |
| :--- | :--- | :--- | :--- | :--- |
| `ui-ux-pro-max` | UI/UX & Design System | `ALREADY_AVAILABLE` (High) | MIT (`nextlevelbuilder/ui-ux-pro-max-skill`) | Includes `data/` & `scripts/`; strong web/dashboard/mobile design intelligence |
| `frontend-design` | Frontend Visual Craft | `ALREADY_AVAILABLE` (High) | Apache-2.0 / Anthropic (`LICENSE.txt`) | Strong anti-slop frontend design direction |
| `high-end-visual-design` | Visual Design | `ALREADY_AVAILABLE` (Medium-High) | Local / Curated | Agency-grade typography, spatial rhythm, soft depth |
| `minimalist-ui` | Visual Design | `ALREADY_AVAILABLE` (Medium-High) | Local / Curated | Editorial warm monochrome, crisp borders, bento layouts |
| `industrial-brutalist-ui` | Visual Design | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Tactical telemetry UIs, rigid grids |
| `baseline-ui` | Creative QA | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Validates animation durations, typography scale, a11y |
| `design-spells` | Motion / Micro-interactions | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Micro-interactions and personality details |
| `ui-ux-designer` | UI/UX | `DUPLICATE` | Local / Curated | Overlaps heavily with `ui-ux-pro-max` |
| `ui-visual-validator` | Creative QA | `NEEDS_UPGRADE` | Local / Curated | Lacks structured 12-dimension Creative Quality Engine scoring |
| `web-design-guidelines` | Creative QA | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Web interface guidelines review |
| `ui-a11y`, `ui-page`, `ui-pattern`, `ui-review`, `ui-skills`, `ui-tokens` | Design System (StyleSeed) | `OPTIONAL` | Local / StyleSeed Toss | Tied specifically to StyleSeed Toss primitives; not universal |
| `tailwind-design-system`, `tailwind-patterns` | Design Engineering | `ALREADY_AVAILABLE` (High) | Local / Curated | Tailwind v4 CSS-first tokens, container queries |
| `shadcn`, `radix-ui-design-system` | Design Engineering | `ALREADY_AVAILABLE` (High) | Local / Curated | Component library & Radix primitives |
| `ai-studio-image` | AI Image | `NEEDS_UPGRADE` | Portuguese / External | Narrow focus (influencer photos), Portuguese docs, Gemini-only |
| `image-studio` | AI Image | `NEEDS_UPGRADE` | Portuguese / External | Routes between `ai-studio-image` and `stability-ai`, lacks multi-provider adapters |
| `flux-image-master` | AI Image | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Flux-focused prompt engineering; lacks OpenAI/Gemini/Fal unified adapter |
| `fal-generate`, `fal-image-edit`, `fal-upscale`, `fal-audio`, `fal-workflow` | AI Image / Media | `ALREADY_AVAILABLE` (High) | Fal.ai | Provider-specific to Fal.ai |
| `gemini-api-cli` | Multimodal / Image / TTS | `ALREADY_AVAILABLE` (High) | Google Gemini Plugin | Supports image generation, TTS, video, audio |
| `canvas-design`, `draw`, `article-illustrations` | Visual / Vector | `ALREADY_AVAILABLE` (Medium) | Local / Curated | `article-illustrations` is tied to "Grav character IP" (`INCOMPATIBLE` with Molavi Brand DNA) |
| `threejs-*` (7 skills), `spline-3d-integration`, `animejs-animation`, `claude-d3js-skill` | Motion / 3D / DataViz | `ALREADY_AVAILABLE` (High) | Local / Curated | Strong technical coverage for 3D, D3, and Anime.js |
| `persian-modern-ui-ux` | RTL / Persian UI | `ALREADY_AVAILABLE` (High) | Local / TM | Persian modern UI/UX & RTL standards |
| `TM-neural-hud-video-studio` (repo + skill) | Motion / Video | `ALREADY_AVAILABLE` (High) | MIT (`tmolavi`) | Neural HUD video studio |
| `wordpress-site-design`, `landing-page-generator` | Web Design | `ALREADY_AVAILABLE` (Medium) | Local / Curated | Note: `landing-page-generator` crosses into PAS/AIDA marketing copy |

---

## 3. Main Hermes Inventory (`/home/taqi/.hermes/skills/`)

Main Hermes has 288 skills organized into subdirectories (`creative/`, `ui-ux/`, `media/`, `seo/`, `geo-aeo-visibility/`, `digital-marketing/`, `codex-imports/`, etc.):
- **`ui-ux/`**: `baseline-ui`, `design-spells`, `frontend-design`, `high-end-visual-design`, `industrial-brutalist-ui`, `magic-ui-generator`, `minimalist-ui`, `persian-modern-ui-ux`, `stitch-ui-design`, `ui-ux-pro-max`, `web-design-guidelines`.
- **`creative/`**: `architecture-diagram`, `ascii-art`, `ascii-video`, `baoyu-infographic`, `claude-design`, `comfyui`, `design-md`, `excalidraw`, `flux-image-master`, `humanizer`, `manim-video`, `p5js`, `popular-web-designs`, `pretext`, `sketch`, `songwriting-and-ai-music`, `touchdesigner-mcp`.
- **`media/`**: `gif-search`, `songsee`, `voice-studio`, `youtube-content`, `inten-visual-media-pipeline`.
- **`codex-imports/`**: `molavi-pro-publisher-standard`, `hatch-pet`, `e2e-playwright-testing`, `playwright`, `playwright-interactive`, `react-vite-best-practices`.
- **Missing in Main Hermes**: Unified Creative Quality Engine, Molavi Brand DNA module, provider-independent Image Intelligence adapter, Figma-to-Code / Design Tokens bridge, Brand Audit, and Creative–SEO/GEO interface contract.

---

## 4. Hermes Personal Desktop Inventory (`mac-studio`, `/Users/taghimolavi/.hermes/skills/`)

Mac Studio has 220 skills:
- **`ui-ux/`**: Same core 10 skills as Main Hermes, **except** `persian-modern-ui-ux` is missing on Mac Studio.
- **`creative/`**: Same 16 skills as Main Hermes, **except** `flux-image-master` is missing on Mac Studio.
- **`media/`**: `gif-search`, `songsee`, `voice-studio`, `youtube-content` (missing `inten-visual-media-pipeline`).
- **Environment isolation**: Mac Studio `.env` has its own local configuration (`gateway.pid`, `mac_voice_worker.py`, `mac_brain_sync.sh`) and must remain completely independent of Finland server credentials.
