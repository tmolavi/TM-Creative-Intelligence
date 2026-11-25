# Canonical Skill Specification (`TM-CI` Standard v1.0)

Every skill in `TM-Creative-Intelligence` is authored once in canonical Markdown + YAML frontmatter under `skills/<module>/<skill-slug>/SKILL.md` and compiled into environment-specific adapters (`antigravity`, `hermes`, `claude-code`, `universal`).

## Required YAML Frontmatter Fields

```yaml
id: TM-CI-EXAMPLE-SKILL          # Unique TM-CI-* identifier
name: tm-ci-example-skill        # Kebab-case skill slug
module: ui-ux                    # One of the 9 logical modules
version: "1.0.0"
description: "..."               # Concise, trigger-ready description
triggers:
  - "trigger phrase 1"
inputs:
  - "Required input description"
outputs:
  - "Expected output artifact"
dependencies:
  - "Optional upstream skill or tool"
providers:
  - "provider-independent"       # or list of compatible providers
compatibility:
  - antigravity
  - hermes
  - claude-code
license: "MIT"
attribution: "Original TM-Creative-Intelligence (or upstream notice)"
```

## Required Markdown Body Sections

1. `## Purpose & Scope`
2. `## Trigger Conditions`
3. `## Input Requirements`
4. `## Expected Outputs`
5. `## Workflow`
6. `## Quality Standards`
7. `## Examples`
8. `## Dependencies & Provider Requirements`
9. `## Testing Instructions`
