---
title: Documentation index
stage: all
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Documentation index

Purpose: one table that lists every document in this project, the stage that owns it, its status, and the commit it was last synced with.

<!-- Destination in a project: docs/README.md. Keep only the rows for documents that exist. Lite mode creates fewer documents; delete the rest. -->

## How to read this index

- **Status** is `draft`, `in-review`, or `approved`, copied from each document's front matter.
- **Last synced** is the commit at which the document was last confirmed to match the code.
- Folder numbers match stage numbers. Each folder has its own `README.md` with the gate result.

## Stage gates

| Stage | Folder | Gate | Result |
|---|---|---|---|
| 1 Discovery | `01-discovery/` | Every claim sourced; unknowns listed | <pending \| passed \| waived> |
| 2 Requirements Definition | `02-requirements/` | User approves scope, non-goals, success measures | <result> |
| 3 Architecture and Systems Engineering | `03-architecture/` | User approves architecture; each significant choice has an ADR | <result> |
| 4 Implementation Planning | `04-planning/` | Every task has acceptance checks and fits one agent | <result> |
| 5 Design Engineering | `05-design/` | User approves design system and key screens; contrast passes WCAG 2.2 AA | <result> |
| 6 Agentic Development | `06-development/` | Typecheck, lint, tests pass; app runs | <result> |
| 7 Independent Verification and Validation | `07-verification/` | Zero open blockers; docs in sync | <result> |
| 8 Deployment Engineering and Operations | `08-operations/` | Monitoring live; rollback tried once | <result> |
| 9 Growth Engineering | `09-growth/` | Baseline metrics recorded before changes | <result> |

## Cross-stage documents

| Document | Purpose | Status | Last synced |
|---|---|---|---|
| `DECISIONS.md` | Open and decided questions | <status> | <commit> |
| `CHANGELOG.md` | Amend and sync entries for the documents | <status> | <commit> |

## Documents by stage

| Document | Stage | Status | Last synced |
|---|---|---|---|
| `01-discovery/research-brief.md` | 1 | <status> | <commit> |
| `01-discovery/competitors.md` | 1 | <status> | <commit> |
| `01-discovery/sources.md` | 1 | <status> | <commit> |
| `02-requirements/prd.md` | 2 | <status> | <commit> |
| `02-requirements/user-stories.md` | 2 | <status> | <commit> |
| `02-requirements/personas.md` | 2 | <status> | <commit> |
| `03-architecture/add.md` | 3 | <status> | <commit> |
| `03-architecture/tdd.md` | 3 | <status> | <commit> |
| `03-architecture/data-model.md` | 3 | <status> | <commit> |
| `03-architecture/api-spec.md` | 3 | <status> | <commit> |
| `03-architecture/infrastructure.md` | 3 | <status> | <commit> |
| `03-architecture/adr/` | 3 onward | <count> records | <commit> |
| `04-planning/roadmap.md` | 4 | <status> | <commit> |
| `04-planning/test-plan.md` | 4 | <status> | <commit> |
| `04-planning/sprints/` | 4 | <count> sprint plans | <commit> |
| `05-design/ux-spec.md` | 5 | <status> | <commit> |
| `05-design/design-system.md` | 5 | <status> | <commit> |
| `05-design/component-inventory.md` | 5 | <status> | <commit> |
| `05-design/motion-plan.md` | 5 | <status> | <commit> |
| `06-development/conventions.md` | 6 | <status> | <commit> |
| `06-development/sprint-logs/` | 6 | <count> logs | <commit> |
| `07-verification/` | 7 | <count> reports | <commit> |
| `08-operations/deploy.md` | 8 | <status> | <commit> |
| `08-operations/operations.md` | 8 | <status> | <commit> |
| `08-operations/rollback.md` | 8 | <status> | <commit> |
| `09-growth/growth-plan.md` | 9 | <status> | <commit> |
| `09-growth/seo-audit.md` | 9 | <status> | <commit> |
| `09-growth/aeo-audit.md` | 9 | <status> | <commit> |
| `09-growth/baseline-metrics.md` | 9 | <status> | <commit> |
| `ai/ai-spec.md` | AI track | <status> | <commit> |

## Documents not created

<!-- List documents this project skipped and why, so nobody looks for them. Example: "data-model.md: the project has no database." -->

| Document | Reason |
|---|---|
| <path> | <reason> |
