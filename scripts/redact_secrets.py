#!/usr/bin/env python3
"""Вырезает токены вебхуков Битрикс24 и похожие секреты из ответов API перед записью.

Канон pmc: templates/universal/scripts/redact_secrets.py.

  from redact_secrets import redact, dump_json
  dump_json(path, data)                          # пишет JSON уже без токенов
  python scripts/redact_secrets.py file.json ... # чистит файлы на месте
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

MARK = "<redacted>"
_PATTERNS = [
    # /rest/<id>/<токен>/ — обычный и экранированный в JSON (\/rest\/1\/...\/)
    (re.compile(r"(\\?/rest\\?/\d{1,7}\\?/)[A-Za-z0-9]{8,40}(?=\\?/)", re.I), r"\g<1>" + MARK),
    (re.compile(r"([?&](?:auth|access_token|refresh_token|key|api_key|token)=)[^&\s\"'<>]+", re.I), r"\g<1>" + MARK),
    (re.compile(r"\bsk-(?:or-|proj-)?[A-Za-z0-9_-]{16,}"), "sk-" + MARK),
    (re.compile(r"\bfc-[A-Za-z0-9]{20,}"), "fc-" + MARK),
]


def redact_text(text: str) -> str:
    for rx, repl in _PATTERNS:
        text = rx.sub(repl, text)
    return text


def redact(obj: Any) -> Any:
    if isinstance(obj, str):
        return redact_text(obj)
    if isinstance(obj, list):
        return [redact(x) for x in obj]
    if isinstance(obj, dict):
        return {k: redact(v) for k, v in obj.items()}
    return obj


def dump_json(path: str | Path, data: Any, **kw: Any) -> None:
    kw.setdefault("ensure_ascii", False)
    kw.setdefault("indent", 2)
    Path(path).write_text(json.dumps(redact(data), **kw), encoding="utf-8")


def main(argv: list[str]) -> int:
    changed = 0
    for name in argv:
        p = Path(name)
        old = p.read_text(encoding="utf-8")
        new = redact_text(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
            changed += 1
            print(f"очищен {p}")
    print(f"очищено файлов: {changed}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
