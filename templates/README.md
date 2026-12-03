# Templates

Starting points for every document the kit writes into a project. The folder mirrors the project's documentation layout, so a template's path tells an agent where its output goes.

## How the paths map

| Template folder | Destination in the project |
|---|---|
| `root/` | The project root and the top of `docs/` (see the table below) |
| `01-discovery/` to `09-growth/` | `docs/01-discovery/` to `docs/09-growth/` |
| `ai/` | `docs/ai/` (AI Engineering track only) |

Files with `00` in the name are patterns to copy with the next number: `sprint-00-template.md` becomes `sprint-01.md`, `sprint-00-qa.md` becomes `sprint-01-qa.md`, and `adr/0000-template.md` becomes `adr/0001-<decision>.md`.

## How to use a template

1. Copy the template to its destination. Create the folder only when a file goes into it.
2. Fill in the front matter: `title`, `stage`, `status`, `owner`, and `last_synced`.
3. Replace every `<placeholder>`. Remove the guidance comments once a section is written.
4. Delete sections and table rows that do not apply, and say why in the stage index when a whole document is skipped.
5. Update the stage folder's `README.md` and `docs/README.md` with the new document and its status.

Lite mode creates only the documents it uses. Full mode creates every document that applies to the project type.

## Conventions

| Convention | Rule |
|---|---|
| Front matter | Every document starts with `title`, `stage`, `status`, `owner`, and `last_synced` |
| Status | `draft`, then `in-review`, then `approved` |
| `last_synced` | The commit at which the document was last confirmed to match the code |
| Placeholders | Written as `<text in angle brackets>` |
| Guidance | Written as HTML comments, which do not render |
| Paths | Templates name other project files by path in code formatting; they resolve once the file is in the project |
| Stage index | Every stage folder has a `README.md` listing its files, their status, and the gate result |

The agent rule files (`AGENTS.md`, `CLAUDE.md`), the ledger (`progress.md`), and `state.json` are not documents and carry no front matter.

## Root templates

| Template | Destination | What it is for |
|---|---|---|
| [root/AGENTS.md](root/AGENTS.md) | `AGENTS.md` | Project rules for every agent: state, commands, document links, rules |
| [root/CLAUDE.md](root/CLAUDE.md) | `CLAUDE.md` | Two lines that import `AGENTS.md` |
| [root/progress.md](root/progress.md) | `progress.md` | Progress ledger: sprint, task, status, evidence, date |
| [root/state.json](root/state.json) | `.everysprint/state.json` | Machine-readable project state: mode, tracks, current stage, gates |
| [root/docs-README.md](root/docs-README.md) | `docs/README.md` | Index of every document, its stage, status, and last sync |
| [root/DECISIONS.md](root/DECISIONS.md) | `docs/DECISIONS.md` | Append-only decision log: open and decided |
| [root/CHANGELOG.md](root/CHANGELOG.md) | `docs/CHANGELOG.md` | Record of amend and sync changes to the documents |
| [root/SUBAGENT-BRIEFS.md](root/SUBAGENT-BRIEFS.md) | Not copied; used from the kit | Copyable briefs for the researcher, sprint executor, independent verifier, and design refiner |

### State file fields

| Field | Values |
|---|---|
| `kitVersion` | The kit version that created the file |
| `mode` | `lite` or `full` |
| `projectType` | A short label for the kind of project |
| `tracks.design`, `tracks.ai` | `true` or `false` |
| `chatStyle` | `focus` or `standard` |
| `currentStage` | `1` to `9` |
| `gates` | For each of `"1"` to `"9"`: `pending`, `passed`, or `waived` |
| `currentSprint` | The sprint number in progress, or `null` |
| `lastSyncCommit` | The commit of the last document sync, or `null` |

## Stage 1: Discovery

| Template | What it is for |
|---|---|
| [01-discovery/README.md](01-discovery/README.md) | Stage index and gate result |
| [01-discovery/research-brief.md](01-discovery/research-brief.md) | Research questions, sourced findings, opportunities, and unknowns |
| [01-discovery/competitors.md](01-discovery/competitors.md) | Alternatives users have today, compared by job, and the gaps |
| [01-discovery/sources.md](01-discovery/sources.md) | Every source cited, with the date it was checked |

## Stage 2: Requirements Definition

| Template | What it is for |
|---|---|
| [02-requirements/README.md](02-requirements/README.md) | Stage index and gate result |
| [02-requirements/prd.md](02-requirements/prd.md) | Product requirements: problem, goals, non-goals, scope. Product decisions only |
| [02-requirements/user-stories.md](02-requirements/user-stories.md) | Stories with acceptance criteria |
| [02-requirements/personas.md](02-requirements/personas.md) | Who the product is for, based on the research |

## Stage 3: Architecture and Systems Engineering

| Template | What it is for |
|---|---|
| [03-architecture/README.md](03-architecture/README.md) | Stage index, ADR list, and gate result |
| [03-architecture/add.md](03-architecture/add.md) | Architecture design document: components, data flow, stack, security, failure modes |
| [03-architecture/tdd.md](03-architecture/tdd.md) | Technical design document: structure, modules, error handling, conventions, commands |
| [03-architecture/data-model.md](03-architecture/data-model.md) | Entities, relationships, access rules, lifecycle, migrations |
| [03-architecture/api-spec.md](03-architecture/api-spec.md) | Endpoints, requests, responses, errors, and external APIs |
| [03-architecture/infrastructure.md](03-architecture/infrastructure.md) | Add-when table for each infrastructure layer, scale and cost questions, operations checklist |
| [03-architecture/adr/0000-template.md](03-architecture/adr/0000-template.md) | One architecture decision record |

## Stage 4: Implementation Planning

| Template | What it is for |
|---|---|
| [04-planning/README.md](04-planning/README.md) | Stage index, sprint list, and gate result |
| [04-planning/roadmap.md](04-planning/roadmap.md) | Sprints in order, milestones, and requirement traceability |
| [04-planning/test-plan.md](04-planning/test-plan.md) | Test levels, critical flows, manual checks, entry and exit conditions |
| [04-planning/sprints/sprint-00-template.md](04-planning/sprints/sprint-00-template.md) | One sprint plan: tasks sized for one agent, each with acceptance checks |

## Stage 5: Design Engineering

| Template | What it is for |
|---|---|
| [05-design/README.md](05-design/README.md) | Stage index and gate result |
| [05-design/ux-spec.md](05-design/ux-spec.md) | Site map, flows, and screen-by-screen content, states, and responsive behavior |
| [05-design/design-system.md](05-design/design-system.md) | Tokens, components, states, and accessibility rules. Prescribes no look of its own |
| [05-design/component-inventory.md](05-design/component-inventory.md) | Every component, its source, and where it is used |
| [05-design/motion-plan.md](05-design/motion-plan.md) | What moves, why, and with which tokens |

## Stage 6: Agentic Development

| Template | What it is for |
|---|---|
| [06-development/README.md](06-development/README.md) | Stage index, sprint log list, and gate result per sprint |
| [06-development/conventions.md](06-development/conventions.md) | Working rules for code style, structure, version control, and the definition of built |
| [06-development/sprint-logs/sprint-00-template.md](06-development/sprint-logs/sprint-00-template.md) | One sprint log: what each task changed, with evidence |

## Stage 7: Independent Verification and Validation

| Template | What it is for |
|---|---|
| [07-verification/README.md](07-verification/README.md) | Stage index and gate result per sprint |
| [07-verification/sprint-00-qa.md](07-verification/sprint-00-qa.md) | The independent verifier's report: checks, evidence, blockers, re-verification, verdict |
| [07-verification/sprint-00-design-qa.md](07-verification/sprint-00-design-qa.md) | The design verifier's report: token compliance, states, responsive review, findings |

## Stage 8: Deployment Engineering and Operations

| Template | What it is for |
|---|---|
| [08-operations/README.md](08-operations/README.md) | Stage index and gate result |
| [08-operations/deploy.md](08-operations/deploy.md) | Deploy runbook: environments, domain, steps, smoke checks, release record |
| [08-operations/operations.md](08-operations/operations.md) | Operations runbook: monitoring, alerts, routine tasks, incident response |
| [08-operations/rollback.md](08-operations/rollback.md) | Rollback runbook and the rehearsal record |

## Stage 9: Growth Engineering

| Template | What it is for |
|---|---|
| [09-growth/README.md](09-growth/README.md) | Stage index and gate result |
| [09-growth/growth-plan.md](09-growth/growth-plan.md) | Goals, audience, channels, experiments, guardrails |
| [09-growth/seo-audit.md](09-growth/seo-audit.md) | Search engine audit: crawling, on-page, structured data, performance, findings |
| [09-growth/aeo-audit.md](09-growth/aeo-audit.md) | Answer engine audit: answerability, machine-readable signals, citation tests |
| [09-growth/baseline-metrics.md](09-growth/baseline-metrics.md) | Measurements recorded before any growth change |

## AI Engineering track

Used only when the product calls a model.

| Template | What it is for |
|---|---|
| [ai/README.md](ai/README.md) | Track index and the checks it adds to stage gates |
| [ai/ai-spec.md](ai/ai-spec.md) | AI specification: framing, models, context, retrieval, tools, evaluation, guardrails, cost |
| [ai/prompts/README.md](ai/prompts/README.md) | Prompt index, file format, variables, and change history |
| [ai/evals/README.md](ai/evals/README.md) | Evaluation suites, case format, thresholds, and results |

## Worked example

A project filled in from these templates, in lite mode, is in [examples/sample-project](../examples/sample-project/README.md).
