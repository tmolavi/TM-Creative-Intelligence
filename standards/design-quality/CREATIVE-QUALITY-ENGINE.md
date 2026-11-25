# Creative Quality Engine

The **Creative Quality Engine** eliminates generic AI-looking designs ("AI slop": excessive purple-blue gradients, gratuitous glassmorphism, repetitive 3-card SaaS grids, weak typography, and ungrounded layouts).

## 1. The 10-Step Creative Production Loop

1. **Understand the Objective**: Clarify business goal, conversion or editorial intent, and technical constraints.
2. **Identify Target Audience**: Define user persona, locale (`fa`/`en`/`tr`/`az`/`ar`), script direction (RTL/LTR), and device context.
3. **Research References**: Consult `TM-CI-REFERENCE-MINING` and domain-authentic visual patterns.
4. **Define Creative Direction**: Choose the appropriate visual paradigm (Editorial Minimalism, Cinematic Tech, Swiss Grid, Industrial Brutalism, or Modern SaaS).
5. **Select Visual Language**: Lock typography scale, color palette (with semantic tokens), spacing rhythm, and surface treatment.
6. **Produce Initial Design**: Build semantic structure, layout, or visual prompt/asset.
7. **Critical Review**: Run the 12-dimension Creative Quality Rubric (`scripts/score_creative_quality.py`).
8. **Identify Weaknesses**: Flag any dimension scoring `< 7/10` or triggering an Anti-Slop violation.
9. **Refine & Elevate**: Fix hierarchy, contrast, negative space, responsiveness, or composition.
10. **Deliver Production Output**: Export clean code/tokens/assets with verification evidence.

## 2. 12-Dimension Scoring Rubric (0–10 per dimension, 120 max)

| # | Dimension | Weight | Minimum Passing Score |
| :---: | :--- | :---: | :---: |
| 1 | Visual Hierarchy | 1.2x | 7 |
| 2 | Typography Quality | 1.1x | 7 |
| 3 | Color Harmony | 1.0x | 7 |
| 4 | Composition & Balance | 1.1x | 7 |
| 5 | Spacing & Negative Space | 1.0x | 7 |
| 6 | System Consistency | 1.0x | 7 |
| 7 | Accessibility (WCAG 2.2 AA) | 1.2x | 8 |
| 8 | Usability & Clarity | 1.1x | 7 |
| 9 | Responsiveness (Mobile/Desktop/RTL) | 1.0x | 7 |
| 10 | Brand Alignment | 1.0x | 7 |
| 11 | Originality (Non-Generic) | 1.1x | 7 |
| 12 | Production Readiness | 1.0x | 8 |

**Release Gate:** Weighted average >= `7.5/10` and zero critical Anti-Slop or Accessibility failures.
