# Larkspur Bakery website

A five-page static marketing website that tells neighbors when Larkspur Bakery is open, what it sells, and how to order a custom cake.

This file holds the rules every coding agent follows in this repository. Detail belongs in `docs/`.

## Project state

| Field | Value |
|---|---|
| Current stage | 9 (Growth Engineering) |
| Mode | lite |
| Project type | marketing site |
| Design Engineering track | on |
| AI Engineering track | off |
| Design system source | [docs/05-design/design-system.md](docs/05-design/design-system.md) |

The machine-readable copy of this state is `.everysprint/state.json`. If the two disagree, `state.json` wins and this table is corrected.

## Commands

```bash
npm install        # install dependencies
npm run dev        # run locally
npm run check      # typecheck templates and scripts
npm run lint       # lint and format check
npm test           # data validation, time logic, and link tests
npm run build      # production build into dist/
npm run preview    # serve the production build locally
```

## Documents

| Need | Read |
|---|---|
| Index of every document and its status | [docs/README.md](docs/README.md) |
| What has been decided, and what is still open | [docs/DECISIONS.md](docs/DECISIONS.md) |
| What changed in the documents, and why | [docs/CHANGELOG.md](docs/CHANGELOG.md) |
| Requirements | [docs/02-requirements/prd.md](docs/02-requirements/prd.md) |
| Technical design | [docs/03-architecture/tdd.md](docs/03-architecture/tdd.md) |
| Sprint plans | [docs/04-planning/roadmap.md](docs/04-planning/roadmap.md) |
| Progress and evidence per task | [progress.md](progress.md) |

## Rules

1. Read `docs/DECISIONS.md` before asking the owner anything. Do not ask a question it already answers.
2. A sprint closes only after an independent verifier, with fresh context, passes it. The agent that built the work does not verify it.
3. Secrets live only in `.env` locally and in the host's environment settings. This project currently has no secrets; keep it that way unless a decision says otherwise.
4. Work on one task at a time and stay inside its scope.
5. Technical documents follow the code. The requirements and the design system change only with the owner's approval.
6. `docs/DECISIONS.md` is append-only.
7. Update `progress.md` when a task changes status, with evidence that can be checked.

## Project-specific constraints

- Opening hours, the address, and the phone number exist in exactly one place each: `src/data/hours.json` and `src/data/contact.json`. Never type them into a page or component.
- The site sets no cookies and collects no personal data (D-6). Do not add a form, an embed, or a third-party script without a new decision.
- Use design tokens only. No raw color, spacing, radius, or duration values in components.
- Photographs come from the bakery. Do not add stock or generated images (D-15).
