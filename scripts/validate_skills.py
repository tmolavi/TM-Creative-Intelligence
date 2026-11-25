#!/usr/bin/env python3
"""Validate all canonical TM-Creative-Intelligence skills."""
from __future__ import annotations

import pathlib
import re
import sys
from typing import Dict, List, Set

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

REQUIRED_FRONTMATTER = [
    "id",
    "name",
    "module",
    "version",
    "description",
    "triggers",
    "inputs",
    "outputs",
    "dependencies",
    "providers",
    "compatibility",
    "license",
    "attribution",
]

REQUIRED_SECTIONS = [
    "## Purpose & Scope",
    "## Trigger Conditions",
    "## Input Requirements",
    "## Expected Outputs",
    "## Workflow",
    "## Quality Standards",
    "## Examples",
    "## Dependencies & Provider Requirements",
    "## Testing Instructions",
]

SECRET_PATTERNS = [
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z\-_]{30,}"),
    re.compile(r"ghp_[A-Za-z0-9]{30,}"),
]


def parse_frontmatter(text: str) -> Dict[str, str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return {}
    fm: Dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line and not line.startswith(" ") and not line.startswith("-"):
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip("\"'")
    return fm


def validate_all() -> List[str]:
    errors: List[str] = []
    seen_ids: Set[str] = set()
    skill_files = sorted(SKILLS_DIR.rglob("SKILL.md"))

    if not skill_files:
        return ["No canonical SKILL.md files found under skills/"]

    for path in skill_files:
        rel = path.relative_to(ROOT)
        text = path.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if not fm:
            errors.append(f"{rel}: Missing YAML frontmatter")
            continue

        for key in REQUIRED_FRONTMATTER:
            if key not in fm:
                errors.append(f"{rel}: Missing frontmatter field '{key}'")

        skill_id = fm.get("id", "")
        if not skill_id.startswith("TM-CI-"):
            errors.append(f"{rel}: id '{skill_id}' must start with 'TM-CI-'")
        elif skill_id in seen_ids:
            errors.append(f"{rel}: Duplicate skill id '{skill_id}'")
        seen_ids.add(skill_id)

        for section in REQUIRED_SECTIONS:
            if section not in text:
                errors.append(f"{rel}: Missing section '{section}'")

        for pat in SECRET_PATTERNS:
            if pat.search(text):
                errors.append(f"{rel}: Potential secret pattern detected")

    return errors


if __name__ == "__main__":
    errs = validate_all()
    count = len(list(SKILLS_DIR.rglob("SKILL.md")))
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"OK: Validated {count} canonical TM-CI-* skills with 0 errors.")
