# SEO / GEO & Creative Intelligence Interface Contract

`TM-Creative-Intelligence` and Molavi Digital Marketing Intelligence (`molavi-digital-marketing`, `seo-geo-master`, `molavi-pro-publisher-standard`) are **strictly separated by domain ownership** and communicate through explicit handoff contracts.

## Domain Ownership

| Creative Intelligence (`TM-CI-*`) | Digital Marketing / SEO-GEO |
| :--- | :--- |
| Visual hierarchy, art direction, layout grids | Keyword research & search intent |
| UI/UX research, wireframes, interaction design | Technical SEO, canonicals, robots, sitemaps |
| AI image generation, editing, series consistency | GEO / AI Visibility, LLM citations, RAG chunks |
| Design tokens, React/Tailwind/shadcn components | JSON-LD schema, E-E-A-T, CRO copywriting |
| Visual QA & Anti-Slop Gate | Core Web Vitals telemetry & GSC striking distance |

## Shared Workflow Interfaces

1. **SEO Landing Page (`TM-CI-LANDING-ARCHITECT` <-> `molavi-digital-marketing`)**
   - *Input from SEO/GEO*: Target intent, H1/H2 semantic outline, CTA offer, schema slot requirements.
   - *Output from Creative*: Semantic JSX/HTML (`<main>`, `<section>`, `<article>`), responsive Tailwind/shadcn layout, CLS-safe image containers.
2. **Editorial Visuals (`TM-CI-IMAGE-GENERATION` <-> `seo-images` & `molavi-pro-publisher-standard`)**
   - *Output from Creative*: Web-optimized `.webp` image, dimensions (`width`, `height`), base descriptive `alt` text.
   - *Handoff to SEO*: `seo-images` & `molavi-pro-publisher-standard` enrich `alt`, `ImageObject` JSON-LD, preload tags, and `hreflang`.
