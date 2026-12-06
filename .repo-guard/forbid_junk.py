#!/usr/bin/env python3
"""Forbid adding *.log and *.bak. Intended for pre-commit style hooks."""
from __future__ import annotations

import sys
from pathlib import Path

BAD = {".log", ".bak"}


def main(argv: list[str]) -> int:
    bad = [name for name in argv if Path(name).suffix.lower() in BAD]
    if not bad:
        return 0
    print("Forbidden file suffixes *.log and *.bak:", file=sys.stderr)
    for name in bad:
        print(f"  {name}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
