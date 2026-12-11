# repo-guard

Копия набора из `templates/repo-guard` репозитория pmc.
Файл в чужом репозитории не правят: правка идёт в шаблон pmc, затем `tools/sync_templates.py`.

CI `guard` на self-hosted **`mp-guard`** (analytics .10). Все workflow — только self-hosted, без `ubuntu-latest`. Канон: [`docs/ops/github-actions-self-hosted.md`](../../docs/ops/github-actions-self-hosted.md).

Что проверяется:

- gitleaks (история git и pre-commit);
- файлы больше 1 МиБ;
- запрет `*.log` и `*.bak`;
- BOM в текстовых файлах (запрет); у `tools/**/*.ps1` наоборот BOM обязателен (PS 5.1);
- относительные ссылки в Markdown (pre-commit и lychee `--offline` в CI).

Исключение по размеру для уже лежащего в git файла — строка пути в `.repo-guard/large-file-allowlist.txt`. Новые большие файлы туда не добавлять без причины в комментарии.
