#!/usr/bin/env python3
"""Простой агрегат corrections.jsonl -> секция Автоанализ в lessons.md."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path


def _fmt_last(r: dict) -> str:
    sym = (r.get("symptom") or "")[:100]
    bits = [r.get("ts", "?")]
    if r.get("fault"):
        bits.append(f"fault:{r['fault']}")
    if r.get("edge"):
        bits.append(str(r["edge"]))
    bits.append(sym)
    return "- " + " · ".join(bits)


# Повторяющийся симптом. Закрытые не лечить новым always-on правилом.
_CLOSED = {
    "powershell-shell": "rule: .cursor/rules/windows-shell.mdc",
    "agent-log-cwd": "code: project_root() от __file__",
    "skill-path-cursor-guide": "обход: subagent cursor-guide, не выдуманный путь",
    "drive-desktop-ini": "code: scripts/scrub_git_desktop_ini.py",
    "workspace-cyrillic-shell": "code: scripts/git_repo_status.py по одному репозиторию",
    "hook-tool-unknown": "hook читает payload.tool_name; пустое имя — namespace+toolName",
}

_PS_MARKERS = (
    "heredoc",
    "&&",
    "@{u}",
    "py -c",
    "py -3 -c",
    "redirectionnotsupported",
    "parsererror",
    "<<eof",
    "eof-in-commit",
    "hashtable",
)


def repeat_key(row: dict) -> str | None:
    """Грубая корзина для журнала. None — одиночный случай, в повторы не входит."""
    text = f"{row.get('symptom') or ''} {row.get('mode') or ''}".lower()
    if "desktop.ini" in text:
        return "drive-desktop-ini"
    if "agent_log" in text and ("cwd" in text or "вместо" in text):
        return "agent-log-cwd"
    if (
        "tool unknown" in text
        or "unknown tool" in text
        or "failed tool unknown" in text
    ):
        return "hook-tool-unknown"
    if "cursor-guide" in text and "skill" in text:
        return "skill-path-cursor-guide"
    if "403" in text and ("remote ssh" in text or "api2.cursor.sh" in text):
        return "cursor-ssh-403"
    if "кирилл" in text and "shell exit" in text:
        return "workspace-cyrillic-shell"
    if any(mark in text for mark in _PS_MARKERS):
        return "powershell-shell"
    if "powershell" in text and any(
        mark in text
        for mark in ("не работает", "ломает", "parse error", "syntax error", "parsererror")
    ):
        return "powershell-shell"
    return None


def repeat_lines(rows: list[dict]) -> list[str]:
    groups: dict[str, list[dict]] = {}
    for row in rows:
        key = repeat_key(row)
        if key:
            groups.setdefault(key, []).append(row)
    picked = [(key, items) for key, items in groups.items() if len(items) >= 3]
    if not picked:
        return []
    picked.sort(key=lambda pair: (-len(pair[1]), pair[0]))
    out = [
        "Повторы (≥3). Чинить сторону fault. Общее правило «будь внимательнее» не добавлять:",
        "",
    ]
    for key, items in picked:
        fault = Counter(r.get("fault") or "?" for r in items).most_common(1)[0][0]
        closed = _CLOSED.get(key)
        state = f"закрыто: {closed}" if closed else "открыто"
        out.append(f"- `{key}`: {len(items)} · чаще fault:{fault} · {state}")
    out.append("")
    return out


def project_root() -> Path:
    """Корень репозитория — каталог со scripts/, не текущий cwd."""
    return Path(__file__).resolve().parents[1]


def main() -> int:
    root = project_root()
    agent = root / "data" / "agent"
    corr = agent / "corrections.jsonl"
    lessons = agent / "lessons.md"
    agent.mkdir(parents=True, exist_ok=True)

    rows = []
    if corr.exists():
        for line in corr.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue

    cats = Counter(r.get("category") or "general" for r in rows)
    faults = Counter(r.get("fault") for r in rows if r.get("fault"))
    edges = Counter(r.get("edge") for r in rows if r.get("edge"))
    lines = [
        "# Lessons (agent)",
        "",
        "Обновляется через `py -3 scripts/agent_analyze.py`.",
        "",
        "## Автоанализ",
        "",
        f"Всего corrections: **{len(rows)}**",
        "",
    ]
    if cats:
        lines.append("По category:")
        lines.append("")
        for k, v in cats.most_common():
            lines.append(f"- `{k}`: {v}")
        lines.append("")
    if faults:
        lines.append("По fault (model vs harness / env / user):")
        lines.append("")
        for k, v in faults.most_common():
            lines.append(f"- `{k}`: {v}")
        lines.append("")
    if edges:
        lines.append("По edge (стык):")
        lines.append("")
        for k, v in edges.most_common():
            lines.append(f"- `{k}`: {v}")
        lines.append("")
    lines.extend(repeat_lines(rows))
    if rows:
        lines.append("Последние 5:")
        lines.append("")
        for r in rows[-5:]:
            lines.append(_fmt_last(r))
        lines.append("")
    else:
        lines.append("_Пока пусто — появятся после corrections._")
        lines.append("")

    lessons.write_text("\n".join(lines), encoding="utf-8")
    print(f"[ok] wrote {lessons} ({len(rows)} corrections)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
