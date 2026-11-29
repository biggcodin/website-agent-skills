#!/usr/bin/env python3
"""generate_catalog.py — Regenerate docs/skill-catalog.md from skill metadata.

The catalog is machine-generated so it can never drift from the actual skill
files. Run after adding, renaming, or removing skills, then commit the result
together with the skill changes.

Usage:
  python3 scripts/generate_catalog.py [--root PATH]

Validation note: `python3 scripts/validate_skills.py` also verifies that the
committed catalog matches what this script would generate (CATALOG check).
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate_skills import (  # noqa: E402
    build_catalog, collect_skills,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    args = parser.parse_args()

    root = Path(args.root).resolve()
    skills = collect_skills(root)
    catalog = build_catalog(root, skills)
    out = root / "docs" / "skill-catalog.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(catalog, encoding="utf-8")
    total = sum(len(v) for k, v in skills.items() if k != "_broken")
    print(f"wrote {out.relative_to(root)} ({total} skills indexed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
