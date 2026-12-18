#!/usr/bin/env python3
"""Минимальная запись correction в data/agent/corrections.jsonl (+ auto-analyze)."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

FAULT_CHOICES = ("model", "harness", "env", "user", "other")


def project_root() -> Path:
    """Корень репозитория — каталог со scripts/, не текущий cwd."""
    return Path(__file__).resolve().parents[1]


def run_analyze(root: Path) -> None:
    script = root / "scripts" / "agent_analyze.py"
    if not script.is_file():
        return
    try:
        subprocess.run(
            [sys.executable, str(script)],
            cwd=str(root),
            check=False,
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.TimeoutExpired):
        return


def main() -> int:
    ap = argparse.ArgumentParser(description="Запись correction для agent self-improve")
    ap.add_argument("cmd", choices=["correction"], help="correction")
    ap.add_argument("--symptom", required=True)
    ap.add_argument("--user-fix", required=True)
    ap.add_argument("--category", default="general")
    ap.add_argument("--tags", default="", help="через запятую")
    ap.add_argument(
        "--fault",
        choices=FAULT_CHOICES,
        default="",
        help="сторона вины: model|harness|env|user|other",
    )
    ap.add_argument(
        "--edge",
        default="",
        help="стык, напр. model-tool, model-context, model-memory, model-owner",
    )
    ap.add_argument(
        "--mode",
        default="",
        help="имя режима отказа (коротко)",
    )
    ap.add_argument(
        "--no-analyze",
        action="store_true",
        help="не вызывать agent_analyze.py после записи",
    )
    ap.add_argument(
        "--source",
        default="agent",
        help="кто записал (по умолчанию agent — автономно)",
    )
    args = ap.parse_args()

    root = project_root()
    out_dir = root / "data" / "agent"
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "corrections.jsonl"

    row = {
        "ts": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "symptom": args.symptom,
        "user_fix": args.user_fix,
        "category": args.category,
        "source": args.source or "agent",
    }
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    if tags:
        row["tags"] = tags
    if args.fault:
        row["fault"] = args.fault
    if args.edge.strip():
        row["edge"] = args.edge.strip()
    if args.mode.strip():
        row["mode"] = args.mode.strip()

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"[ok] appended -> {path}")

    if not args.no_analyze:
        run_analyze(root)
        print("[ok] analyze refreshed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
