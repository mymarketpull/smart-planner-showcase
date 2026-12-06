# Smart Planner

**Smart Planner** is an AI-assisted task time-blocking planner for Bitrix24 CRM.

It turns a portal task backlog into calendar time slots: each task gets a start time and a duration, not only a deadline. An AI-assisted smart plan can propose a layout; you confirm or edit it before anything lands on the calendar (human-in-the-loop, not an autopilot).

Public product surface: [app.marketpull.ru](https://app.marketpull.ru)  
Bitrix24 Market card: **TODO** — paste the public Market listing URL when available  
[Русская версия README](README.ru.md)

## Key features

- **Backlog + calendar in one view** — tasks on the left, day/week slots on the right
- **Drag-and-drop scheduling** — drop a task onto a free hour; stretch or move slots to reshape the day
- **Smart plan (HITL)** — the app proposes a layout by priority and free time; slots appear only after your confirmation
- **Plan / actual analytics** — compare planned hours with time spent
- **Working hours & break** — free capacity for planning follows your schedule settings
- **Current-task panel** — mark what you are working on and use the task timer when enabled

## Screenshots

> **TODO (owner):** add non-sensitive product screenshots under `docs/screenshots/` (synthetic demo data only). Suggested frames: week with slots + backlog; smart-plan proposal; drag from backlog; plan/actual report.

| Placeholder | Intended shot |
| ----------- | ------------- |
| ![TODO: week + backlog](docs/screenshots/TODO-week-backlog.svg) | Week calendar with backlog |
| ![TODO: smart plan](docs/screenshots/TODO-smart-plan.svg) | Smart plan proposal before confirm |
| ![TODO: drag-and-drop](docs/screenshots/TODO-drag-drop.svg) | Dragging a task onto a slot |

Placeholder image files are SVG stubs so links resolve; replace them with real PNG/JPEG captures.

## Demo video

> **TODO (owner):** add a short walkthrough (link or file). Suggested: install → first drag → smart plan confirm → plan/actual.

## Try it

- Live app: [https://app.marketpull.ru](https://app.marketpull.ru)
- Local static UI demo (mock data, no CRM): open [`demo/index.html`](demo/index.html) or run the Playwright suite (see below)

## Architecture (high level)

See [`docs/architecture.md`](docs/architecture.md) for a one-diagram overview (user, Bitrix24 iframe, frontend, API, AI planning, storage).

## Agent guidance & quality checks

- [`AGENTS.md`](AGENTS.md) — how agents should work in this showcase repo
- [`.cursor/rules/`](.cursor/rules/) — generic engineering rules (anonymized)
- [`.repo-guard/`](.repo-guard/) — lightweight tracked-file checks (size, junk suffixes, BOM, Markdown links)

## Local demo & e2e

```bash
npm install
npx playwright install chromium
npm test
```

Tests serve `demo/` and cover drag-and-drop of a backlog task onto a time slot, plus a basic UI smoke check. CI: [`.github/workflows/e2e.yml`](.github/workflows/e2e.yml).

## What this repository is

A **public-ready showcase**: product story, high-level architecture sketch, agent hygiene, and a tiny interactive demo. It does **not** contain the production planning engine, CRM connectors, deploy configs, or customer data.
