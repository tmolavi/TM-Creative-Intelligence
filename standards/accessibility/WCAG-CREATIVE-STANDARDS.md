# WCAG & Creative Accessibility Standards

All UI, web, and visual outputs must satisfy **WCAG 2.2 AA** (and AAA where feasible for editorial reading):

- **Contrast**: Minimum `4.5:1` for normal text, `3.0:1` for large text (`>=18pt` or `14pt bold`) and UI components/graphical objects.
- **Typography**: Minimum `16px` body font size; `1.5–1.75` line-height for LTR, `1.7–1.9` for Persian/Arabic RTL (`Vazirmatn` / `IBM Plex Sans Arabic` / system fallbacks).
- **Focus & Keyboard**: Visible `:focus-visible` outlines (`>= 2px` offset ring), logical tab order, zero keyboard traps.
- **Touch Targets**: Minimum `44x44px` interactive hit area on mobile/touch viewports.
- **Motion**: Honor `prefers-reduced-motion: reduce`; keep UI micro-interactions between `120ms–320ms`.
- **RTL/LTR Parity**: Use CSS logical properties (`margin-inline-start`, `padding-inline-end`, `text-align: start`) so `fa`/`ar` RTL and `en`/`tr`/`az` LTR render cleanly without mirrored icon bugs.
- **Media**: Explicit `width` and `height` attributes (prevent CLS), descriptive `alt` text (coordinated with `seo-images`).
