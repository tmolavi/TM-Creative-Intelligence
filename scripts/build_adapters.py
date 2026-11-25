#!/usr/bin/env python3
"""Compile canonical TM-CI-* skills into environment adapters."""
from __future__ import annotations

import json
import pathlib
import re
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
ADAPTERS_DIR = ROOT / "adapters"


def parse_skill(path: pathlib.Path) -> Dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        raise ValueError(f"Invalid frontmatter in {path}")
    fm_raw, body = match.group(1), match.group(2)
    meta: Dict[str, Any] = {}
    current_key = None
    for line in fm_raw.splitlines():
        if re.match(r"^[a-zA-Z0-9_-]+:", line):
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip().strip("\"'")
            if v == "":
                meta[k] = []
                current_key = k
            else:
                meta[k] = v
                current_key = None
        elif line.strip().startswith("- ") and current_key:
            meta[current_key].append(line.strip()[2:].strip().strip("\"'"))
    return {"meta": meta, "body": body.strip(), "source": str(path.relative_to(ROOT))}


def build() -> int:
    skills = [parse_skill(p) for p in sorted(SKILLS_DIR.rglob("SKILL.md"))]

    # 1. Universal JSON manifest
    uni_dir = ADAPTERS_DIR / "universal"
    uni_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "name": "TM-Creative-Intelligence",
        "version": (ROOT / "VERSION").read_text(encoding="utf-8").strip(),
        "total_skills": len(skills),
        "skills": [s["meta"] | {"source": s["source"]} for s in skills],
    }
    (uni_dir / "skills-manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 2. Antigravity master orchestrator adapter
    ag_dir = ADAPTERS_DIR / "antigravity" / "tm-creative-intelligence"
    ag_dir.mkdir(parents=True, exist_ok=True)
    skill_lines = "\n".join(f"- `{s['meta']['id']}` (`{s['meta']['module']}`): {s['meta']['description']}" for s in skills)
    (ag_dir / "SKILL.md").write_text(
        f"""---
name: tm-creative-intelligence
description: "Universal Creative, Design & Visual Intelligence Ecosystem (32 TM-CI-* skills across UI/UX, Visual Design, Image Intelligence, Web Design, Design Engineering, Motion, Brand Intelligence, Creative QA, and Design Research)."
version: "{manifest['version']}"
license: MIT
---

# TM-Creative-Intelligence (Antigravity Adapter)

Master creative orchestrator for Antigravity. Preserves all existing SEO/GEO skills (`molavi-digital-marketing`, `seo-geo-master`).

## Available Skills ({len(skills)})
{skill_lines}
""",
        encoding="utf-8",
    )

    # 3. Hermes adapter (for Main Hermes & Hermes Personal Desktop)
    hermes_dir = ADAPTERS_DIR / "hermes" / "creative" / "tm-creative-intelligence"
    hermes_dir.mkdir(parents=True, exist_ok=True)
    (hermes_dir / "SKILL.md").write_text(
        f"""---
name: tm-creative-intelligence
description: "Universal Creative, Design & Visual Intelligence Ecosystem for Hermes (UI/UX, Visual Design, Provider-Independent Image Intelligence, Web & Design Engineering, Motion, Brand DNA, Creative QA)."
metadata:
  hermes:
    tags: [creative, ui-ux, design-system, image-intelligence, brand-dna, creative-qa]
    version: "{manifest['version']}"
---

# TM-Creative-Intelligence (Hermes Adapter)

Provider-independent creative intelligence suite for Main Hermes and Hermes Personal Desktop.
Respects existing `seo/`, `geo-aeo-visibility/`, and `digital-marketing/` boundaries.

## Skill Catalog ({len(skills)})
{skill_lines}
""",
        encoding="utf-8",
    )

    # 4. Claude Code adapter
    cc_dir = ADAPTERS_DIR / "claude-code" / ".claude" / "skills" / "tm-creative-intelligence"
    cc_dir.mkdir(parents=True, exist_ok=True)
    (cc_dir / "SKILL.md").write_text(
        f"""---
name: tm-creative-intelligence
description: "TM-Creative-Intelligence adapter for Claude Code environments."
---

# TM-Creative-Intelligence (Claude Code Adapter)

## Skill Catalog ({len(skills)})
{skill_lines}
""",
        encoding="utf-8",
    )

    print(f"Built adapters for {len(skills)} canonical skills.")
    return len(skills)


if __name__ == "__main__":
    build()
