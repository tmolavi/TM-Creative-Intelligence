#!/usr/bin/env python3
"""Validate 5-language documentation parity (fa, en, tr, az, ar)."""
from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ["fa", "en", "tr", "az", "ar"]
REQUIRED_FILES = ["README.md", "ARCHITECTURE.md", "INSTALLATION.md"]


def validate_i18n() -> list[str]:
    errors: list[str] = []
    for lang in LANGS:
        lang_dir = ROOT / "docs" / lang
        if not lang_dir.is_dir():
            errors.append(f"Missing docs/{lang}/ directory")
            continue
        for fname in REQUIRED_FILES:
            fpath = lang_dir / fname
            if not fpath.is_file():
                errors.append(f"Missing docs/{lang}/{fname}")
            elif len(fpath.read_text(encoding="utf-8").strip()) < 200:
                errors.append(f"Incomplete/placeholder content in docs/{lang}/{fname}")
    return errors


if __name__ == "__main__":
    errs = validate_i18n()
    if errs:
        for e in errs:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"OK: All {len(LANGS)} languages ({', '.join(LANGS)}) validated.")
