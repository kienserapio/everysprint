# Sample project: Larkspur Bakery website

This folder shows what a project's documents look like after running EverySprint from start to finish. It contains documents only. There is no application source code.

Larkspur Bakery is invented for this example. The business, the town, the address, the phone number, the people, and every measurement are fictional. Addresses use `example.com`.

## What the project is

A five-page marketing website for a neighborhood bakery: Home, Menu, Our story, Visit, and Custom orders. It is a static site with no accounts, no forms, and no database.

## How it was run

| Setting | Value |
|---|---|
| Mode | Lite |
| Project type | Marketing site |
| Design Engineering track | On (the project has an interface) |
| AI Engineering track | Off (the product does not call a model) |
| Chat style | Focus |
| Sprints | 3 |
| Gates | All nine passed |

Lite mode creates only the documents it uses. The table in [docs/README.md](docs/README.md) lists which documents were skipped and where their content went instead.

## Commands, in the order they were run

| # | Command | What happened | Main output |
|---|---|---|---|
| 1 | `/every:setup` | Chose lite mode and tracks; created the rule files and state file | [AGENTS.md](AGENTS.md), [.everysprint/state.json](.everysprint/state.json) |
| 2 | `/every:discover` | Researched the problem with the owner's records and a review of similar sites | [research-brief.md](docs/01-discovery/research-brief.md) |
| 3 | `/every:define` | Interviewed the owner, logged the answers, wrote the requirements | [prd.md](docs/02-requirements/prd.md), [DECISIONS.md](docs/DECISIONS.md) |
| 4 | `/every:architect` | Interviewed the owner on scale and upkeep; wrote the technical design | [tdd.md](docs/03-architecture/tdd.md), [infrastructure.md](docs/03-architecture/infrastructure.md) |
| 5 | `/every:plan` | Split the work into three sprints with acceptance checks | [roadmap.md](docs/04-planning/roadmap.md) |
| 6 | `/every:design` | Interviewed the owner on look and feel; wrote the design documents | [ux-spec.md](docs/05-design/ux-spec.md), [design-system.md](docs/05-design/design-system.md) |
| 7 | `/every:build` | Built sprint 1 | [sprint-01.md](docs/04-planning/sprints/sprint-01.md), [progress.md](progress.md) |
| 8 | `/every:verify` | Independent verifier failed sprint 1 with one blocker | [sprint-01-qa.md](docs/07-verification/sprint-01-qa.md) |
| 9 | `/every:build` | Fixed the blocker | [progress.md](progress.md) |
| 10 | `/every:verify` | Re-verified sprint 1: passed | [sprint-01-qa.md](docs/07-verification/sprint-01-qa.md) |
| 11 | `/every:build`, `/every:verify` | Built and verified sprint 2 | [sprint-02-qa.md](docs/07-verification/sprint-02-qa.md) |
| 12 | `/every:build`, `/every:verify` | Built and verified sprint 3 | [sprint-03-qa.md](docs/07-verification/sprint-03-qa.md) |
| 13 | `/every:ship` | Released to production; rehearsed a rollback | [deploy.md](docs/08-operations/deploy.md) |
| 14 | `/every:grow` | Recorded two weeks of baseline metrics, then wrote the growth plan | [growth-plan.md](docs/09-growth/growth-plan.md) |
| 15 | `/every:sync` | Confirmed the technical documents match the code | [CHANGELOG.md](docs/CHANGELOG.md) |

`/every:status` was used between steps to see the current stage and gate results.

## Folder tree

```text
sample-project/
  README.md                      this file (not part of a real project's output)
  AGENTS.md                      project rules for agents
  CLAUDE.md                      imports AGENTS.md
  progress.md                    progress ledger
  .everysprint/
    state.json                   mode, tracks, current stage, gate results
  docs/
    README.md                    index of every document
    DECISIONS.md                 decision log
    CHANGELOG.md                 amend and sync entries
    01-discovery/
      README.md
      research-brief.md
    02-requirements/
      README.md
      prd.md
    03-architecture/
      README.md
      tdd.md
      infrastructure.md
    04-planning/
      README.md
      roadmap.md
      sprints/
        sprint-01.md
        sprint-02.md
        sprint-03.md
    05-design/
      README.md
      ux-spec.md
      design-system.md
    07-verification/
      README.md
      sprint-01-qa.md
      sprint-02-qa.md
      sprint-03-qa.md
    08-operations/
      README.md
      deploy.md
    09-growth/
      README.md
      growth-plan.md
```

There is no `06-development/` folder. In lite mode this project kept its build record in `progress.md`, and empty folders are not created.

## Things to notice

- **Decisions come first.** Every document traces its choices to a row in the decision log. Agents read that log before asking the owner anything.
- **A failed check is normal.** Sprint 1 failed verification once. The verifier reported the problem and did not fix it; the builder fixed it; the verifier checked again.
- **Product documents stay put.** After approval, the requirements and the design system did not change. The technical documents were synced to the code after each sprint.
- **The design system is specific to this bakery.** Its colors and fonts are one invented look. The kit's own template prescribes none.

## Notes on this example

- Dates and commit identifiers inside the documents are part of the fiction.
- Vendor names for hosting, analytics, and uptime monitoring are left out on purpose. A real project names them.
- Screenshot files referenced by the verification reports are not included.
- The two external links in the documents, to the WCAG 2.2 recommendation and to schema.org, were checked 2026-12-03.
