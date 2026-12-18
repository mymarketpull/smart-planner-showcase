#!/usr/bin/env python3
"""Относительные ссылки в Markdown вне код-блоков. Битая цель — ошибка."""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

RE_MD_LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
RE_REF_DEF = re.compile(r"^\s*\[[^\]]+\]:\s*(\S+)", re.M)
RE_FENCE = re.compile(r"^(```+|~~~+)")
SKIP_PREFIX = ("#", "mailto:", "tel:", "data:", "javascript:", "http://", "https://", "//")


def repo_root(start: Path) -> Path:
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"],
            cwd=start if start.is_dir() else start.parent,
            text=True,
        )
        return Path(out.strip())
    except (subprocess.CalledProcessError, FileNotFoundError):
        return Path.cwd()


def strip_fences(text: str) -> str:
    lines = text.splitlines(keepends=True)
    out: list[str] = []
    fence: str | None = None
    for line in lines:
        match = RE_FENCE.match(line)
        if match:
            marker = match.group(1)[0]
            if fence is None:
                fence = marker
                continue
            if line.startswith(fence):
                fence = None
                continue
        if fence is None:
            out.append(line)
    return "".join(out)


def join_rel(base: str, url: str) -> str:
    raw = url.lstrip("/") if url.startswith("/") else (f"{base}/{url}" if base else url)
    parts: list[str] = []
    for part in raw.replace("\\", "/").split("/"):
        if part in ("", "."):
            continue
        if part == "..":
            if parts:
                parts.pop()
            continue
        parts.append(part)
    return "/".join(parts)


def classify(src_rel: str, raw: str) -> str | None:
    url = unquote(raw.strip().strip("<>").strip())
    if not url or len(url) > 300:
        return None
    if any(ch in url for ch in "*{}<>|$"):
        return None
    low = url.lower()
    if low.startswith(SKIP_PREFIX) or "://" in url:
        return None
    if re.match(r"^[a-zA-Z]:", url):
        return None
    url = url.split("#", 1)[0].split("?", 1)[0].strip()
    if not url:
        return None
    parent = str(Path(src_rel).parent).replace("\\", "/")
    if parent == ".":
        parent = ""
    return join_rel(parent, url)


def dead_in(root: Path, path: Path) -> list[tuple[str, str]]:
    rel = path.relative_to(root).as_posix()
    text = strip_fences(path.read_text(encoding="utf-8", errors="replace"))
    found = RE_MD_LINK.findall(text) + RE_REF_DEF.findall(text)
    dead: list[tuple[str, str]] = []
    seen: set[str] = set()
    for raw in found:
        target = classify(rel, raw)
        if not target or target in seen:
            continue
        seen.add(target)
        if (root / target).exists():
            continue
        dead.append((raw, target))
    return dead


def tracked_md(root: Path) -> list[Path]:
    try:
        out = subprocess.check_output(["git", "ls-files", "-z", "*.md"], cwd=root)
    except (subprocess.CalledProcessError, FileNotFoundError):
        return sorted(root.rglob("*.md"))
    files = []
    for raw in out.split(b"\0"):
        if raw:
            files.append(root / raw.decode("utf-8", "surrogateescape"))
    return files


def main(argv: list[str]) -> int:
    root = repo_root(Path.cwd())
    if argv:
        files = [Path(name) if Path(name).is_absolute() else root / name for name in argv]
    else:
        files = tracked_md(root)
    errors = 0
    for path in files:
        if path.suffix.lower() != ".md" or not path.is_file():
            continue
        try:
            path.relative_to(root)
        except ValueError:
            continue
        for raw, target in dead_in(root, path):
            errors += 1
            rel = path.relative_to(root).as_posix()
            print(f"{rel}: нет файла для ссылки ({raw}) → {target}", file=sys.stderr)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
