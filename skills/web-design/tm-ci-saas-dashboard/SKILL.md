---
id: TM-CI-SAAS-DASHBOARD
name: tm-ci-saas-dashboard
module: web-design
version: "1.0.0"
description: "Designs data-dense, scannable SaaS dashboards, admin consoles, and KPI workspaces."
triggers:
  - "dashboard design"
  - "saas ui"
  - "admin interface"
  - "kpi workspace"
inputs:
  - "Metrics/entities, user roles, and primary workflows"
outputs:
  - "Dashboard layout spec + React/shadcn component hierarchy + data-table/chart patterns"
dependencies:
  - "TM-CI-UX-ARCHITECTURE"
providers:
  - "provider-independent"
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (MIT)"
---

# TM-CI-SAAS-DASHBOARD: tm-ci-saas-dashboard

## Purpose & Scope
Designs data-dense, scannable SaaS dashboards, admin consoles, and KPI workspaces.

## Trigger Conditions
Activate this skill when the user request matches any of: `dashboard design`, `saas ui`, `admin interface`, `kpi workspace`.

## Input Requirements
- Metrics/entities, user roles, and primary workflows

## Expected Outputs
- Dashboard layout spec + React/shadcn component hierarchy + data-table/chart patterns

## Workflow
1. Prioritize information hierarchy: Summary KPIs -> Primary Trend -> Actionable Table.
2. Enforce tabular-nums for all metrics and clean empty/loading skeletons.
3. Support keyboard shortcuts and responsive drawer navigation.

## Quality Standards
- Must pass `TM-CI-QUALITY-ENGINE` with weighted score `>= 7.5/10`.
- Must preserve existing SEO/GEO/Digital Marketing boundaries (`standards/seo-geo-interfaces/SEO-GEO-CREATIVE-INTERFACE.md`).
- Must satisfy `standards/accessibility/WCAG-CREATIVE-STANDARDS.md`.

## Examples
- **Input:** `Metrics/entities, user roles, and primary workflows`
- **Output:** `Dashboard layout spec + React/shadcn component hierarchy + data-table/chart patterns`

## Dependencies & Provider Requirements
- **Dependencies:** TM-CI-UX-ARCHITECTURE
- **Providers:** `provider-independent`

## Testing Instructions
Run `python3 scripts/validate_skills.py` and `pytest tests/test_skills.py` to verify schema compliance and adapter compilation.
