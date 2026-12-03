---
title: Documentation changelog
stage: all
status: approved
owner: maintainer
last_synced: 9d20c7e
---

# Documentation changelog

Purpose: a dated record of every change made to the documents after their first approval, by an amend or a sync.

Newest entry first. This file records document changes, not code releases.

## Entry types

| Type | Meaning | Approval |
|---|---|---|
| `amend` | Intent changed: scope, requirements, architecture, or design. | The owner approves before product documents or the design system change. |
| `sync` | A technical document was brought in line with what was built. | Automatic for technical documents; reported to the owner. |

No `amend` entries exist. The requirements and the design system have not changed since approval.

## Entries

### 2026-11-18 - sync - after launch and baseline

- **Commit:** `9d20c7e`
- **Trigger:** `/every:sync` after the growth plan was written
- **Approved by:** automatic (technical documents)
- **Decision:** none

| Document | Change |
|---|---|
| [03-architecture/infrastructure.md](03-architecture/infrastructure.md) | Operations checklist completed; scale answers revisited with two weeks of real traffic |
| [03-architecture/tdd.md](03-architecture/tdd.md) | Confirmed against the code; no content change |
| [08-operations/deploy.md](08-operations/deploy.md) | Release record updated with the 2026-11-10 menu update |

### 2026-10-29 - sync - sprint 3

- **Commit:** `3fa7b15`
- **Trigger:** Sprint 3 verified
- **Approved by:** automatic (technical documents)
- **Decision:** none

| Document | Change |
|---|---|
| [03-architecture/tdd.md](03-architecture/tdd.md) | Added the `StructuredData` and `Analytics` components to the module table; added the analytics site identifier to the environment variables; test count updated to 31 |
| [03-architecture/infrastructure.md](03-architecture/infrastructure.md) | Product analytics row filled in |

### 2026-10-22 - sync - sprint 2

- **Commit:** `e91a6d3`
- **Trigger:** Sprint 2 verified
- **Approved by:** automatic (technical documents)
- **Decision:** none

| Document | Change |
|---|---|
| [03-architecture/tdd.md](03-architecture/tdd.md) | Added the `menu.json` shape, the `MenuSection`, `MenuItem`, and `PhotoFigure` components, and the photograph rules |

### 2026-10-16 - sync - sprint 1 and the blocker fix

- **Commit:** `c42d08a`
- **Trigger:** Sprint 1 re-verified after blocker B-1
- **Approved by:** automatic (technical documents)
- **Decision:** D-17

| Document | Change |
|---|---|
| [03-architecture/tdd.md](03-architecture/tdd.md) | "State management" now says that today's weekday is computed in the browser; added `src/scripts/today.js` to the module table; added a lesson to the conventions |
| [04-planning/sprints/sprint-01.md](04-planning/sprints/sprint-01.md) | Acceptance check for S01-T4 reworded to name the visitor's day and the bakery's time zone |
