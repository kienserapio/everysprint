# Progress ledger

One row per task. Evidence is something another agent can check: a command and its result, a file path, a commit, or a report.

Status values: `todo`, `in-progress`, `blocked`, `built`, `verified`.

A task is `built` when its builder says the acceptance checks pass. It is `verified` only when the independent verifier's report says so.

## Sprint 1: foundation, Home, and Visit

| Sprint | Task | Status | Evidence | Date |
|---|---|---|---|---|
| 01 | S01-T1 Scaffold, tokens, fonts, base layout | verified | Commit `4d7a1b0`; `npm run build` clean; [sprint-01-qa.md](docs/07-verification/sprint-01-qa.md) | 2026-10-16 |
| 01 | S01-T2 Shared data files and validation tests | verified | Commit `82f0c3e`; `npm test` 9 passed; QA report | 2026-10-16 |
| 01 | S01-T3 Home page | verified | Commit `b3c95d7`; fix in `c42d08a`; QA report, blocker B-1 re-verified | 2026-10-16 |
| 01 | S01-T4 Visit page | verified | Commit `7be31f9`; fix in `c42d08a`; `npm test` 15 passed; QA report, blocker B-1 re-verified | 2026-10-16 |
| 01 | S01-T5 Continuous integration and preview deploys | verified | Commit `5e18a44`; pipeline green on pull request 3; QA report | 2026-10-16 |

Sprint 1 was built on 2026-10-14, failed verification on 2026-10-15 with one blocker (B-1), was fixed the same day, and passed re-verification on 2026-10-16.

## Sprint 2: Menu, Our story, and Custom orders

| Sprint | Task | Status | Evidence | Date |
|---|---|---|---|---|
| 02 | S02-T1 Menu data and validation tests | verified | Commit `0a6e2f1`; `npm test` 24 passed; [sprint-02-qa.md](docs/07-verification/sprint-02-qa.md) | 2026-10-22 |
| 02 | S02-T2 Menu page | verified | Commit `d81b7c9`; QA report | 2026-10-22 |
| 02 | S02-T3 Our story page | verified | Commit `6f4c0de`; QA report | 2026-10-22 |
| 02 | S02-T4 Custom orders page | verified | Commit `a17d5b2`; QA report | 2026-10-22 |
| 02 | S02-T5 Photographs: responsive sizes and alternative text | verified | Commit `e91a6d3`; 12 of 12 photographs have alternative text; QA report | 2026-10-22 |

## Sprint 3: search, performance, accessibility, and launch readiness

| Sprint | Task | Status | Evidence | Date |
|---|---|---|---|---|
| 03 | S03-T1 Page titles, descriptions, canonical addresses, sharing tags | verified | Commit `2c9e7a8`; [sprint-03-qa.md](docs/07-verification/sprint-03-qa.md) | 2026-10-29 |
| 03 | S03-T2 Structured data, sitemap, robots file | verified | Commit `f05b3d6`; `npm test` 31 passed; QA report | 2026-10-29 |
| 03 | S03-T3 Performance pass | verified | Commit `91d4e0c`; lab results in QA report | 2026-10-29 |
| 03 | S03-T4 Accessibility pass | verified | Commit `b7a2f63`; QA report | 2026-10-29 |
| 03 | S03-T5 Not-found page | verified | Commit `c8e1d47`; QA report | 2026-10-29 |
| 03 | S03-T6 Analytics and three click events | verified | Commit `3fa7b15`; test events received on preview; QA report | 2026-10-29 |

## After the sprints

| Stage | Item | Status | Evidence | Date |
|---|---|---|---|---|
| 8 | First production release | done | Release record in [deploy.md](docs/08-operations/deploy.md); commit `3fa7b15` | 2026-11-03 |
| 8 | Rollback rehearsal | done | Rehearsal record in [deploy.md](docs/08-operations/deploy.md) | 2026-11-03 |
| 8 | Uptime alert test | done | Test alert received by both recipients; [deploy.md](docs/08-operations/deploy.md) | 2026-11-03 |
| 9 | Baseline metrics recorded | done | [growth-plan.md](docs/09-growth/growth-plan.md), window 2026-11-04 to 2026-11-17 | 2026-11-18 |
| 9 | Document sync | done | [CHANGELOG.md](docs/CHANGELOG.md); commit `9d20c7e` | 2026-11-18 |
