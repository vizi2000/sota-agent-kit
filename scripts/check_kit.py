#!/usr/bin/env python3
"""Fail if required kit files are missing. No network."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    "README.md",
    "CHANGELOG.md",
    "LICENSE",
    "AGENTS.md",
    ".env.example",
    "rules/CONSTITUTION.md",
    ".planning/STATE.md",
    "templates/STATE_TEMPLATE.md",
    "templates/DONE_TEMPLATE.md",
    "templates/VIBING_DIARY_TEMPLATE.md",
    "templates/PROJECT_MANIFEST_TEMPLATE.md",
    "templates/README.template.md",
    "templates/AGENTS_HEADER.md",
    "src/autocheck.py",
    "src/autocheck.ts",
    "scripts/check_done.py",
]


def main() -> int:
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    if missing:
        print("FAIL missing files:")
        for p in missing:
            print(f"  {p}")
        return 1
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    if "## [0.1.0]" not in changelog:
        print("FAIL CHANGELOG.md has no [0.1.0] heading")
        return 1
    print(f"PASS {len(REQUIRED)} files present, CHANGELOG has 0.1.0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
