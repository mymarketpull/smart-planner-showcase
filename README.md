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

## Demo

![Smart Planner: drag a task onto the calendar, then run Smart plan](docs/media/demo.gif)

Full walkthrough (~73 s, no sound): [`docs/media/demo.mp4`](docs/media/demo.mp4) — backlog and empty week → drag two tasks onto slots → select six tasks and run **Smart plan** → Eisenhower matrix → plan / actual report.

## Screenshots

All captures use a test employee account with neutral demo tasks.

| Screenshot | What it shows |
| ---------- | ------------- |
| ![Week + backlog](docs/screenshots/week-backlog.png) | Backlog on the left, empty week 7–13 Dec on the right |
| ![Drag-and-drop](docs/screenshots/drag-drop.png) | Two tasks dragged from the backlog onto time slots |
| ![Smart plan dialog](docs/screenshots/smart-plan-dialog.png) | Smart plan: choose period, plan profile and mode |
| ![Smart plan result](docs/screenshots/smart-plan.png) | The week after Smart plan placed the selected tasks |
| ![Eisenhower matrix](docs/screenshots/matrix.png) | Eisenhower matrix of the backlog |
| ![Plan / actual](docs/screenshots/plan-fact.png) | Plan / actual analytics for the week |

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
