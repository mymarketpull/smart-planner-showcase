#!/usr/bin/env python3
"""Tracked-file checks: size, *.log/*.bak, BOM."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024
BOM = b"\xef\xbb\xbf"
TEXT_SUFFIXES = {
    ".md",
    ".mdc",
    ".py",
    ".yml",
    ".yaml",
    ".toml",
    ".json",
    ".txt",
    ".sh",
    ".html",
    ".css",
    ".js",
    ".ts",
}
JUNK_SUFFIXES = {".log", ".bak"}


def repo_root() -> Path:
    out = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True)
    return Path(out.strip())


def tracked(root: Path) -> list[str]:
    out = subprocess.check_output(["git", "ls-files", "-z"], cwd=root)
    return [raw.decode("utf-8", "surrogateescape") for raw in out.split(b"\0") if raw]


def allowlist(root: Path) -> set[str]:
    path = root / ".repo-guard" / "large-file-allowlist.txt"
    if not path.is_file():
        return set()
    allowed = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            allowed.add(line.replace("\\", "/"))
    return allowed


def main() -> int:
    root = repo_root()
    allowed = allowlist(root)
    errors = 0
    for rel in tracked(root):
        path = root / rel
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in JUNK_SUFFIXES:
            errors += 1
            print(f"forbidden {rel}", file=sys.stderr)
        head = path.read_bytes()[:3]
        if suffix in TEXT_SUFFIXES and head.startswith(BOM):
            errors += 1
            print(f"BOM {rel}", file=sys.stderr)
        size = path.stat().st_size
        if size > MAX_BYTES and rel not in allowed:
            errors += 1
            print(f"over 1 MiB ({size} bytes): {rel}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
