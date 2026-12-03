---
title: Documentation index
stage: all
status: approved
owner: maintainer
last_synced: 9d20c7e
---

# Documentation index

Purpose: one table that lists every document in this project, the stage that owns it, its status, and the commit it was last synced with.

## How to read this index

- **Status** is `draft`, `in-review`, or `approved`, copied from each document's front matter.
- **Last synced** is the commit at which the document was last confirmed to match the code.
- Folder numbers match stage numbers. Each folder has its own `README.md` with the gate result.

## Stage gates

| Stage | Folder | Gate | Result |
|---|---|---|---|
| 1 Discovery | [01-discovery/](01-discovery/README.md) | Every claim sourced; unknowns listed | passed, 2026-10-05 |
| 2 Requirements Definition | [02-requirements/](02-requirements/README.md) | User approves scope, non-goals, success measures | passed, 2026-10-06 |
| 3 Architecture and Systems Engineering | [03-architecture/](03-architecture/README.md) | User approves architecture; each significant choice is recorded | passed, 2026-10-07 |
| 4 Implementation Planning | [04-planning/](04-planning/README.md) | Every task has acceptance checks and fits one agent | passed, 2026-10-08 |
| 5 Design Engineering | [05-design/](05-design/README.md) | User approves design system and key screens; contrast passes WCAG 2.2 AA | passed, 2026-10-12 |
| 6 Agentic Development | no folder (see below) | Typecheck, lint, tests pass; site runs | passed for sprints 1 to 3 |
| 7 Independent Verification and Validation | [07-verification/](07-verification/README.md) | Zero open blockers; docs in sync | passed for sprints 1 to 3 |
| 8 Deployment Engineering and Operations | [08-operations/](08-operations/README.md) | Monitoring live; rollback tried once | passed, 2026-11-03 |
| 9 Growth Engineering | [09-growth/](09-growth/README.md) | Baseline metrics recorded before changes | passed, 2026-11-18 |

## Cross-stage documents

| Document | Purpose | Status | Last synced |
|---|---|---|---|
| [DECISIONS.md](DECISIONS.md) | Open and decided questions | approved | 9d20c7e |
| [CHANGELOG.md](CHANGELOG.md) | Amend and sync entries for the documents | approved | 9d20c7e |

## Documents by stage

| Document | Stage | Status | Last synced |
|---|---|---|---|
| [01-discovery/research-brief.md](01-discovery/research-brief.md) | 1 | approved | 1c0e4a2 |
| [02-requirements/prd.md](02-requirements/prd.md) | 2 | approved | 1c0e4a2 |
| [03-architecture/tdd.md](03-architecture/tdd.md) | 3 | approved | 9d20c7e |
| [03-architecture/infrastructure.md](03-architecture/infrastructure.md) | 3 | approved | 9d20c7e |
| [04-planning/roadmap.md](04-planning/roadmap.md) | 4 | approved | 3fa7b15 |
| [04-planning/sprints/sprint-01.md](04-planning/sprints/sprint-01.md) | 4 | approved | c42d08a |
| [04-planning/sprints/sprint-02.md](04-planning/sprints/sprint-02.md) | 4 | approved | e91a6d3 |
| [04-planning/sprints/sprint-03.md](04-planning/sprints/sprint-03.md) | 4 | approved | 3fa7b15 |
| [05-design/ux-spec.md](05-design/ux-spec.md) | 5 | approved | 1c0e4a2 |
| [05-design/design-system.md](05-design/design-system.md) | 5 | approved | 1c0e4a2 |
| [07-verification/sprint-01-qa.md](07-verification/sprint-01-qa.md) | 7 | approved | c42d08a |
| [07-verification/sprint-02-qa.md](07-verification/sprint-02-qa.md) | 7 | approved | e91a6d3 |
| [07-verification/sprint-03-qa.md](07-verification/sprint-03-qa.md) | 7 | approved | 3fa7b15 |
| [08-operations/deploy.md](08-operations/deploy.md) | 8 | approved | 9d20c7e |
| [09-growth/growth-plan.md](09-growth/growth-plan.md) | 9 | approved | 9d20c7e |

The requirements, the UX specification, and the design system show the commit at which development started (`1c0e4a2`). They describe intent and have not changed since they were approved.

## Documents not created

This project ran in lite mode, which creates only the documents it uses.

| Document | Reason | Where the content lives instead |
|---|---|---|
| `01-discovery/competitors.md`, `sources.md` | Small research scope | Sections of the research brief |
| `02-requirements/user-stories.md`, `personas.md` | Two user groups and six stories | Sections of the PRD |
| `03-architecture/add.md` | A static site has one component | "Architecture summary" in the technical design |
| `03-architecture/data-model.md` | No database | Data file shapes are in the technical design |
| `03-architecture/api-spec.md` | No API | Not applicable |
| `03-architecture/adr/` | Lite mode records architecture choices in the decision log | D-8 to D-11 in the decision log |
| `04-planning/test-plan.md` | Checks are short enough to live in each sprint plan | Sprint plans |
| `05-design/component-inventory.md`, `motion-plan.md` | Nine components and four transitions | Sections of the design system |
| `06-development/` (whole folder) | Conventions fit in the technical design; build record fits in the ledger | Technical design; `progress.md` at the project root |
| `07-verification/sprint-NN-design-qa.md` | One verifier covered both | "Design review" section of each QA report |
| `08-operations/operations.md`, `rollback.md` | One static deploy target | Sections of the deploy runbook |
| `09-growth/seo-audit.md`, `aeo-audit.md`, `baseline-metrics.md` | Five pages | Sections of the growth plan; search checks are in the sprint 3 QA report |
| `ai/` | The AI Engineering track is off | Not applicable |
