# repo-guard

Lightweight quality checks adapted for this showcase repository (generic engineering only).

What is checked:

- tracked files larger than 1 MiB (unless listed in `large-file-allowlist.txt`);
- forbidden `*.log` and `*.bak` among tracked files;
- UTF-8 BOM in common text suffixes (must be absent);
- relative Markdown links that point at missing files.

## Commands

```bash
python3 .repo-guard/check_tracked.py
python3 .repo-guard/check_relative_md_links.py
python3 .repo-guard/forbid_junk.py path/to/file.log   # used as a pre-commit style filter
```
