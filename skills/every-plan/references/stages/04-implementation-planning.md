# Stage 4: Implementation Planning

Implementation Planning breaks the approved design into sprints. Each sprint delivers a feature a user can see, each task inside it has acceptance checks and is small enough for one agent, tasks that can run in parallel are marked, and a test plan states how the work will be proven.

## Purpose

- Turn the architecture into an ordered list of work that agents can pick up without further design.
- Make "done" checkable: every task states the checks that prove it.
- Show progress early: every sprint ends with something a user can see working.

## When to run

Run this stage when:

- Stage 3 has passed its gate.
- A new sprint is needed after the planned ones finish, or an approved amendment changes scope.

Entry conditions:

- The architecture documents and ADRs are approved.
- User stories have IDs and acceptance criteria.

Stages 4 and 5 can overlap. The roadmap can be drafted before the design is approved, but tasks that build interface are finalized only after stage 5, because they reference the design system and the UX specification.

Lite mode writes less:

- One file, `docs/04-planning/sprints/sprint-01.md`, containing the goal, the tasks, and a short "how this is tested" section.
- `roadmap.md` and `test-plan.md` are not created.
- The gate is unchanged: every task has acceptance checks and fits one agent.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| PRD and user stories | `docs/02-requirements/` | Yes |
| Architecture, data model, API specification, infrastructure plan | `docs/03-architecture/` | Yes |
| Testing approach and conventions | `docs/03-architecture/tdd.md` | Yes |
| Design system and UX specification | `docs/05-design/` | For interface tasks |
| Decision log | `docs/DECISIONS.md` | Yes |
| Existing code | The repository | If present |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `planner` | Writes the roadmap, the sprint plans, and the test plan |
| Support | `architect` | Answers design questions and confirms task boundaries |
| Approver | The user | Confirms the sprint order and the first sprint's goal |

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `writing-plans` | [obra/superpowers](https://github.com/obra/superpowers) | A routine for writing step-by-step implementation plans |
| `planning-with-files` | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | File-based plan and progress tracking |
| `to-tickets` | [mattpocock/skills](https://github.com/mattpocock/skills) | Help splitting a specification into tickets |

## Procedure

### Step 1: Read first

1. Read `WORKFLOW.md`, this file, the PRD, the user stories, and everything in `docs/03-architecture/`.
2. Read the repository to see what already exists. Work that is already done is not planned again.
3. List the user stories by priority: must, should, could.
4. List the setup work the infrastructure plan requires before any feature can run.

### Step 2: Slice into sprints

1. Group work by user-visible feature, never by technical layer. "Sign up and sign in" is a sprint. "Database setup" is not.
2. Each sprint cuts through every layer it needs: schema, API, interface, tests. At the end, a user can do something they could not do before.
3. Write one sentence for each sprint that begins "When this sprint is done, a user can ...". If the sentence cannot be written, re-slice.
4. Order the sprints:
   - Sprint 1 is the thinnest path through the most important story, including project setup, CI, error tracking, and product analytics.
   - Next come the remaining "must" stories, riskiest first.
   - "Should" and "could" stories follow.
5. Size each sprint so it can be built and verified in one working session of the agent team. As a guide, 5 to 12 tasks. Split a sprint that needs more.
6. Record the order and the reason for it in `docs/04-planning/roadmap.md`.

### Step 3: Write the roadmap

`docs/04-planning/roadmap.md` contains:

1. A table of sprints: number, name, the "a user can" sentence, user stories covered, dependencies, status.
2. A coverage table: every "must" user story mapped to the sprint that delivers it. A story with no sprint is a gap.
3. What is deferred, and why.
4. Risks to the plan: unknowns, outside dependencies, open decisions with their owners.

### Step 4: Break sprints into tasks

For each sprint, write `docs/04-planning/sprints/sprint-NN.md`. Plan the next one or two sprints in full; later sprints stay as roadmap rows until they are near.

1. List the tasks needed to make the sprint's sentence true.
2. Size each task for one agent in one focused session: one concern, a handful of files, a reviewable diff. Split a task that touches unrelated areas.
3. Give each task an ID in the form `S01-T03`.
4. Write each task in this format:

   ```markdown
   ### S01-T03: Sign-up form submits and creates an account

   - Story: US-01
   - Depends on: S01-T01, S01-T02
   - Parallel: yes, with S01-T04
   - Files likely touched: sign-up screen, account creation operation, account tests
   - Read first: docs/03-architecture/api-spec.md (accounts), docs/05-design/ux-spec.md (sign-up)
   - Recommended skills (load if installed): tdd

   Acceptance checks:
   - [ ] Submitting a valid email and password creates one account and signs the user in.
   - [ ] Submitting an email that already exists shows the "already registered" message and creates nothing.
   - [ ] The form shows default, focus, error, loading, and disabled states.
   - [ ] The layout holds at 360, 768, and 1280 px widths.
   - [ ] Unit and integration tests for account creation pass.
   - [ ] Typecheck and lint pass.
   ```

5. Include non-feature tasks where the sprint needs them: migrations, seed data, CI, environment setup, analytics events, documentation updates.

### Step 5: Write acceptance checks

An acceptance check is a statement an independent verifier can mark pass or fail without asking the builder anything.

| Rule | Example |
|---|---|
| Observable behavior, not intent | "An expired link shows the expiry message", not "handle expired links properly" |
| One condition per check | Split "validates and saves and redirects" into three checks |
| Covers the failure paths | Invalid input, empty data, no permission, network error |
| Traces to its source | Each check maps to a story's acceptance criterion, an API rule, or a design rule |
| Names the proof | A test passes, a command exits zero, a screen shows a named state |

Every interface task carries the standing checks: all component states, the three widths (360, 768, 1280 px), keyboard operation, and contrast.

### Step 6: Mark dependencies and parallel tasks

1. For each task, list the tasks that must finish first.
2. Two tasks are parallelizable when neither depends on the other and they do not edit the same files. Mark them `Parallel: yes, with <IDs>`.
3. When two tasks need the same file, either order them or move the shared part into an earlier task that both depend on.
4. Tasks that define shared contracts (schema, types, API shapes, design tokens) come first and run alone.
5. Add a dependency summary to the sprint file:

   ```markdown
   ## Order of work
   1. S01-T01 (alone: schema and shared types)
   2. S01-T02, S01-T03, S01-T04 (parallel)
   3. S01-T05 (after T02 to T04: end-to-end test and wiring)
   ```

6. End each sprint file with an "Out of scope" list, so builders do not add work.

### Step 7: Write the test plan

`docs/04-planning/test-plan.md` states how the work is proven. Sections:

1. Test levels and what each covers:

   | Level | Covers | Written when |
   |---|---|---|
   | Unit | Pure logic, validation, calculations | With the task that adds the logic |
   | Integration | API operations against a real or local database; access rules | With the task that adds the operation |
   | End-to-end | The main user journeys through the running app | By the last task of each sprint |
   | Accessibility | Keyboard paths, labels, contrast, focus | With each interface task; rechecked in stage 7 |
   | Visual | Screens at 360, 768, and 1280 px in every state | Stage 7 |

2. The critical journeys that must have end-to-end tests, by story ID.
3. Test data: seed scripts, fixtures, test accounts. No production data in tests.
4. Environments: where each level runs (local, CI, staging).
5. The commands that run each level, and which run in CI.
6. What is not tested, and why.
7. The exit rule for a sprint: all acceptance checks pass, all tests pass, zero open blockers in the QA report.

### Step 8: Self-check and gate

1. Every "must" story appears in the coverage table.
2. Every task has at least two acceptance checks, at least one of them a failure path where one exists.
3. Give three tasks to a fresh subagent, with only the task text and the files it lists. Ask whether it could start without questions. Fix the tasks it could not start.
4. No two tasks marked parallel list the same files.
5. Add `last_synced: <commit>` front matter to each document.
6. Write `docs/04-planning/README.md` with the index, status, and gate result. Update `.everysprint/state.json`.
7. Show the user the roadmap table and the first sprint's sentence, and confirm the order.

## Interview

No interview. The planner asks the user to confirm the sprint order in step 8. Any product question that surfaces goes to `docs/DECISIONS.md` as an open decision; it is not answered by the planner.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/04-planning/README.md` | Index of files, status, gate result |
| `docs/04-planning/roadmap.md` | Sprint table, story coverage, deferred work, risks |
| `docs/04-planning/test-plan.md` | Test levels, critical journeys, data, environments, commands, exit rule |
| `docs/04-planning/sprints/sprint-01.md` | Goal, tasks with acceptance checks, order of work, out of scope |

Starting points are in [../templates/04-planning/](../templates/04-planning/).

## Gate

- [ ] Every sprint has a "a user can" sentence.
- [ ] Every "must" user story maps to a sprint.
- [ ] Every task has acceptance checks an independent verifier can mark pass or fail.
- [ ] Every task fits one agent: one concern, a reviewable diff.
- [ ] Dependencies are listed; parallelizable tasks are marked and share no files.
- [ ] The test plan names the critical journeys and the commands.
- [ ] Sprint 1 includes setup for CI, error tracking, and product analytics.
- [ ] The user has confirmed the sprint order.

## Design Engineering in this stage

On when the project has an interface. The track adds no new document here, but it changes how interface tasks are written:

- Each interface task lists the component states it must implement and links the screen in `docs/05-design/ux-spec.md`.
- Each interface sprint ends with a refinement task and a design verification task.
- Motion work is planned as tasks, from `docs/05-design/motion-plan.md`, not left to the builder's taste.

See [../tracks/design-engineering/07-interface-development.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/07-interface-development.md), [../tracks/design-engineering/08-refinement.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md), and [../tracks/design-engineering/09-design-verification.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/09-design-verification.md) for what those tasks contain.

## AI Engineering in this stage

On when the product calls a model. The track adds evaluation planning:

- An evaluation set and its pass threshold are planned as tasks before the prompt work they measure.
- Each AI task's acceptance checks include an evaluation result, not only "the feature works once".
- Guardrail and cost-limit tasks are placed in the same sprint as the feature they protect.

Follow [../tracks/ai-engineering/08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md). Evaluation files live in `docs/ai/evals/`.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Sprints sliced by layer | Sprint names are "backend", "frontend", "database" | Re-slice by user-visible feature |
| No visible result | The "a user can" sentence is missing or describes internals | Rewrite the sentence, then the sprint |
| Vague acceptance checks | Checks use "works", "properly", "handles" | Rewrite as observable behavior with a named proof |
| Tasks too large | A task lists many unrelated files or more than about eight checks | Split by concern |
| Hidden file conflicts | Parallel tasks list the same file | Order them, or extract a shared earlier task |
| Tests planned as a final sprint | A "testing" sprint exists at the end | Move each test into the task that adds the behavior |
| Planning far ahead in detail | Sprint 6 has full task lists before sprint 1 is built | Keep later sprints as roadmap rows |
| Setup forgotten | Sprint 1 has no CI, error tracking, or analytics task | Add them to sprint 1 |

## Hand-off

Stage 5 (Design Engineering) needs the roadmap, so key screens are chosen from the earliest sprints.

Stage 6 (Agentic Development) needs:

- `sprints/sprint-NN.md` for the sprint being built.
- `test-plan.md`.
- The dependency order and the parallel markings.

Continue with [05-design-engineering.md](https://github.com/kienserapio/everysprint/blob/main/stages/05-design-engineering.md).
