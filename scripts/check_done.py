#!/usr/bin/env python3
"""DONE.md is valid only with SHA + verify command + evidence."""
from __future__ import annotations

import re
import sys
from pathlib import Path

SHA = re.compile(r"\b[0-9a-f]{7,40}\b", re.I)
VERIFY_HINT = re.compile(
    r"(python3 scripts/|pytest|pnpm |npm test|curl |exit\s*0|HTTP\s*\d{3})",
    re.I,
)


def check(path: Path) -> list[str]:
    errors: list[str] = []
    if not path.is_file():
        return [f"missing file: {path}"]
    text = path.read_text(encoding="utf-8")
    if "DONE" not in text.split("\n", 1)[0].upper() and "# DONE" not in text:
        errors.append("title should mark DONE")
    if not SHA.search(text):
        errors.append("no git SHA (7-40 hex)")
    if not VERIFY_HINT.search(text):
        errors.append("no verify command / exit 0 / HTTP status")
    if "works on my machine" in text.lower() and "Not enough" not in text:
        errors.append("prose-only claim")
    return errors


def main() -> int:
    if len(sys.argv) < 2:
        print("usage: check_done.py <DONE.md> [more...]")
        return 2
    failed = 0
    for arg in sys.argv[1:]:
        path = Path(arg)
        errs = check(path)
        if errs:
            failed += 1
            print(f"FAIL {path}")
            for e in errs:
                print(f"  - {e}")
        else:
            print(f"PASS {path}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
