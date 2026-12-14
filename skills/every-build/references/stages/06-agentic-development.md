# Stage 6: Agentic Development

Agentic Development builds one sprint. A lead agent hands each task to a building agent that works in its own worktree and branch, writes tests with the feature, and opens a small pull request. Search foundations are built here, progress is logged after every task, secrets stay in `.env`, and technical documents are brought in sync before the sprint goes to verification.

## Purpose

- Turn a sprint plan into working, tested code without losing the decisions made in stages 2 to 5.
- Keep parallel agents from colliding, by isolating each one.
- Leave a trail (pull requests, a progress ledger, a sprint log) that a verifier and a future agent can follow.

## When to run

Run this stage once per sprint, when:

- The sprint file exists and stage 4's gate has passed.
- For interface work, stage 5's gate has passed.
- The previous sprint has closed in stage 7, or the user has allowed overlap.

Entry conditions:

- The repository is under version control with a clean main branch.
- The build, test, lint, and typecheck commands are known (from `tdd.md`, or discovered in step 1).

Lite mode simplifies the mechanics:

- One agent builds the tasks in order on a single branch. Worktrees and subagents are optional.
- `conventions.md` and the sprint log are not created; `progress.md` is still kept.
- Tests with the feature, small commits, the secrets rule, and the gate do not change.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| Sprint plan with tasks and acceptance checks | `docs/04-planning/sprints/sprint-NN.md` | Yes |
| Test plan | `docs/04-planning/test-plan.md` | Yes |
| Architecture, data model, API specification, ADRs | `docs/03-architecture/` | Yes |
| Design system, UX specification, inventory, motion plan | `docs/05-design/` | For interface tasks |
| Decision log | `docs/DECISIONS.md` | Yes |
| Progress ledger | `progress.md` | If present |
| AI specification, prompts, evaluations | `docs/ai/` | AI track only |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | The main agent | Reads the plan, dispatches tasks, reviews and merges pull requests, keeps the ledger |
| Builder | `sprint-executor` | Builds one task in one worktree, with tests, and opens a pull request |
| Approver | The user | Answers blocked questions; approves anything that changes product intent |

The builder never verifies its own work for the gate of stage 7. That belongs to the independent verifier.

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `subagent-driven-development` | [obra/superpowers](https://github.com/obra/superpowers) | A routine for running a plan through subagents |
| `dispatching-parallel-agents` | [obra/superpowers](https://github.com/obra/superpowers) | Guidance on splitting independent work across agents |
| `using-git-worktrees` | [obra/superpowers](https://github.com/obra/superpowers) | Worktree setup and cleanup |
| `executing-plans` | [obra/superpowers](https://github.com/obra/superpowers) | Step-by-step plan execution with checkpoints |
| `systematic-debugging` | [obra/superpowers](https://github.com/obra/superpowers) | A method for finding root causes |
| `tdd` | [mattpocock/skills](https://github.com/mattpocock/skills) | A test-first loop |
| `shadcn` | [shadcn/ui](https://github.com/shadcn-ui/ui) | Component usage when that foundation is chosen |
| `emil-design-eng` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Interface polish and animation judgment |
| `mobile-native` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Phone behavior for web interfaces |
| `break-ui`, `fix-layout-shift`, `interrupt-ui` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Stress checks for data, loading, and motion |
| `better-ui` | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | Detail-level interface refinements |
| `vercel-react-best-practices` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React performance and structure guidance (web) |
| `vercel-react-native-skills` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | React Native guidance (mobile) |
| `schema` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Structured data guidance |
| `analytics` | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Event planning and naming |
| `prompt-engineering` | [CodeAlive-AI/ai-driven-development](https://github.com/CodeAlive-AI/ai-driven-development) | Prompt writing guidance (AI track) |

## Procedure

### Step 1: Read first and prepare

1. Read `WORKFLOW.md`, this file, the sprint file, the test plan, `tdd.md`, and `progress.md`.
2. Confirm the main branch is clean and that the install, build, typecheck, lint, and test commands run. Record the commands and their results.
3. If a command fails before any work starts, fix or report that first. Do not build on a broken base.
4. On the first sprint, write `docs/06-development/conventions.md`: branch naming, commit style, pull request rules, the commands, and the folder layout, taken from `tdd.md`.
5. Confirm `.env` is listed in `.gitignore` and that `.env.example` exists with names and no values.

### Step 2: Set up one worktree and branch per building agent

1. Follow the "Order of work" in the sprint file. Tasks marked parallel start together; tasks with dependencies wait.
2. Give each building agent its own worktree and its own branch. Two agents never share a working directory.

   ```bash
   git worktree add ../<project>-S01-T03 -b sprint-01/S01-T03-sign-up-form
   ```

3. Name branches `sprint-NN/<task-id>-<short-name>`.
4. Install dependencies in each worktree and copy the local `.env` into it. Never commit it.
5. If the agent's environment cannot create worktrees, run the tasks one at a time on separate branches.

### Step 3: Brief each builder

A subagent starts with no context. Its brief is everything it knows. Every brief lists the skills, the files, and the acceptance checks.

```markdown
# Brief: S01-T03 Sign-up form submits and creates an account

## Task
<the task text, copied in full from the sprint file>

## Worktree and branch
<path> on sprint-01/S01-T03-sign-up-form

## Recommended skills (load if installed)
tdd, shadcn

## Files to read first
- docs/03-architecture/api-spec.md (accounts section)
- docs/05-design/design-system.md
- docs/05-design/ux-spec.md (sign-up screen)
- docs/06-development/conventions.md

## Acceptance checks
<the checks, copied in full>

## Rules
- Write tests with the feature. Run typecheck, lint, and tests before reporting.
- Stay inside this task. Report anything else you find; do not fix it.
- Secrets only in .env. Never print, log, or commit a secret.
- If the task cannot be done as written, stop and report why.

## Report back
Files changed, commands run with results, each acceptance check with its evidence, anything unfinished.
```

Do not paste the lead's reasoning or conversation into the brief. Point to files.

### Step 4: Build each task with its tests

Each builder follows this loop:

1. Read the files in the brief. Read the code around the change before writing.
2. Write or update the tests that express the acceptance checks. Run them and see them fail for the right reason.
3. Write the smallest change that makes them pass.
4. Add the failure-path tests: invalid input, empty data, no permission, network error.
5. For interface work, use tokens from `design-system.md` and components from the inventory. Implement every state the task lists. Check the screen at 360, 768, and 1280 px.
6. Run typecheck, lint, and the full test suite. Fix what fails.
7. Run the app and exercise the change by hand or by script. A passing test suite is not proof that the app runs.
8. Check each acceptance check and note the evidence: a test name, a command result, a screenshot path.

Rules that hold throughout:

- Tests are written with the feature, never deferred to a later task.
- No acceptance check is weakened or skipped to make a task pass. If a check is wrong, stop and report it.
- No dependency is added unless the task or an ADR calls for it. A new significant dependency needs an ADR.
- The stack, the data model, and the API follow the stage 3 documents. A needed departure is reported to the lead, not improvised.

### Step 5: Build the search foundations

Growth work in stage 9 audits these; it does not add them late. For any public web surface, build them in the sprint that creates the pages:

| Foundation | What to build | How to check |
|---|---|---|
| Metadata | A unique title and description per page, canonical URL, language, and social preview tags | View the rendered source of each page |
| Structured data | JSON-LD using [schema.org](https://schema.org/) types that match the page content | Validate the JSON and confirm it describes what is visibly on the page |
| Sitemap and robots | A generated sitemap listing public pages; a robots file that does not block them | Fetch both from the running app |
| Semantic structure | One `h1` per page, ordered headings, descriptive link text, text alternatives for images | Inspect the document outline |
| Analytics events | The events for the success measures in the PRD, with consistent names and properties | Trigger each event and see it arrive |

For mobile apps and internal tools, build the analytics events and skip the web-only rows. Record the event list in the sprint log.

### Step 6: Open small pull requests

1. One task, one pull request. If a diff grows beyond what a reviewer can read in one sitting, split the task.
2. The pull request description contains the task ID, a summary, the acceptance checks with evidence, the commands run, and screenshots for interface changes.
3. The lead reviews each pull request against the task before merging: the diff matches the task, tests exist, nothing unrelated changed.
4. Merge in dependency order. Rebase or merge main into waiting branches, rerun the tests, then continue.
5. After a merge, remove the worktree and delete the branch.

   ```bash
   git worktree remove ../<project>-S01-T03
   ```

6. If the project has no remote or no pull request tooling, merge locally with one commit per task and keep the same description in the commit body.

### Step 7: Keep the progress ledger and the sprint log

1. Update `progress.md` at the repository root after every task, not at the end of the sprint. A new agent must be able to resume from it.

   ```markdown
   ## Sprint 01
   | Task | Status | Branch or PR | Notes |
   |---|---|---|---|
   | S01-T01 | merged | #12 | |
   | S01-T03 | in review | #14 | Waiting on T02 for the session helper |
   | S01-T05 | blocked | | Needs decision D-019 (password rules) |
   ```

2. Write `docs/06-development/sprint-logs/sprint-NN.md`: what was built, departures from the plan and why, new ADRs, problems found and how they were solved, the analytics event list, and known gaps.
3. Record blockers as soon as they appear. A product question goes to `docs/DECISIONS.md` as an open decision and to the user; the builder does not answer it.

### Step 8: Handle secrets

1. Secrets live only in `.env` locally and in the host's environment settings when deployed.
2. Never write a secret into source code, tests, documents, logs, commit messages, pull requests, or chat.
3. Add each new variable name to `.env.example` with a placeholder and a comment.
4. If a secret is needed and absent, ask the user to put it in `.env`. Do not ask them to paste it into the conversation.
5. If a secret is committed by mistake, stop, tell the user, and have it rotated. Removing the line is not enough.

### Step 9: Bring documents in sync

Before the sprint goes to stage 7, run `/every:sync` or do the same by hand:

1. Compare what was built with the technical documents: `tdd.md`, `data-model.md`, `api-spec.md`, `infrastructure.md`.
2. Update those documents to match the code. Technical documents follow what was built, so this needs no approval.
3. Set `last_synced: <commit>` in the front matter of each document checked.
4. If the build differs from the PRD, the user stories, or the design system, do not edit them. Those describe intent. Raise the difference with the user through `/every:amend`, and either change the code or get the change approved.
5. Append new decisions to `docs/DECISIONS.md`. It is append-only; earlier entries are never edited.
6. Add an entry to `docs/CHANGELOG.md` for the sprint.

### Step 10: Self-check and gate

1. On the merged main branch, run typecheck, lint, and the full test suite. Record the output.
2. Start the app from a clean install and walk the sprint's "a user can" sentence.
3. Confirm every task is merged or listed as carried over with a reason.
4. Write `docs/06-development/README.md` with the index, status, and gate result. Update `.everysprint/state.json`.
5. Hand the sprint to stage 7. Passing this gate does not close the sprint; stage 7 closes it.

## Interview

No interview. Questions that arise during building are recorded as open decisions in `docs/DECISIONS.md` and asked one at a time.

## Outputs

| File path in project | Contents |
|---|---|
| Source code and tests | The sprint's tasks, merged to the main branch |
| `progress.md` | Task status, updated after every task |
| `docs/06-development/README.md` | Index of files, status, gate result |
| `docs/06-development/conventions.md` | Branches, commits, pull requests, commands, layout |
| `docs/06-development/sprint-logs/sprint-01.md` | What was built, departures, problems, event list, gaps |
| `docs/03-architecture/*` (updated) | Technical documents synced to the code, with `last_synced` |
| `docs/DECISIONS.md`, `docs/CHANGELOG.md` | New decisions appended; sprint entry added |
| `.env.example` | Variable names, no values |

Starting points are in [../templates/06-development/](../templates/06-development/).

## Gate

- [ ] Typecheck passes on the main branch.
- [ ] Lint passes.
- [ ] All tests pass, and each task added tests for its behavior.
- [ ] The app starts from a clean install and the sprint's "a user can" sentence works.
- [ ] Every task is merged through its own pull request, or carried over with a reason.
- [ ] `progress.md` and the sprint log are current.
- [ ] Technical documents match the code and carry a current `last_synced`.
- [ ] No secret appears in the repository, the documents, or the logs.

## Design Engineering in this stage

On for interface tasks. The track adds how interface is built and refined:

- Build from tokens and inventory components; implement every state: [../tracks/design-engineering/07-interface-development.md](../tracks/design-engineering/07-interface-development.md).
- Run a refinement pass on each finished screen before the pull request: [../tracks/design-engineering/08-refinement.md](../tracks/design-engineering/08-refinement.md).
- Implement motion from the motion plan, with reduced-motion behavior: [../tracks/design-engineering/motion.md](../tracks/design-engineering/motion.md).
- Get press, hover, focus, and gesture response right: [../tracks/design-engineering/interaction-feel.md](../tracks/design-engineering/interaction-feel.md).
- Check library usage notes: [../tracks/design-engineering/libraries.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/libraries.md).

A builder that needs a token or component the design system lacks reports it. It does not invent one; the design system changes only with the user's approval.

## AI Engineering in this stage

On for tasks that call a model. The track adds how the AI layer is built:

| Work | Track file |
|---|---|
| Writing and versioning prompts in `docs/ai/prompts/` | [../tracks/ai-engineering/03-prompt-engineering.md](../tracks/ai-engineering/03-prompt-engineering.md) |
| Deciding what goes into the model's context | [../tracks/ai-engineering/04-context-engineering.md](../tracks/ai-engineering/04-context-engineering.md) |
| Building retrieval | [../tracks/ai-engineering/05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md) |
| Defining tools and agent loops | [../tracks/ai-engineering/06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) |
| Validating model output against a schema | [../tracks/ai-engineering/07-structured-outputs.md](../tracks/ai-engineering/07-structured-outputs.md) |
| Running the evaluation set with each prompt change | [../tracks/ai-engineering/08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md) |
| Building guardrails and limits with the feature | [../tracks/ai-engineering/09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |

A prompt change without an evaluation run is treated like a code change without tests.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Agents sharing a working directory | Unrelated changes appear in a diff; files change under an agent | One worktree and branch per agent |
| Thin subagent briefs | The builder asks basic questions or guesses conventions | Use the brief format: skills, files, acceptance checks |
| Tests deferred | A pull request has feature code and no tests | Reject it; tests come with the feature |
| Large pull requests | A diff spans several tasks | Split by task |
| Checks weakened to pass | A test or acceptance check was edited to match the code | Restore the check; fix the code or report the conflict |
| Ledger updated at the end | `progress.md` shows many tasks changing at once | Update after every task |
| Secrets in the repository or chat | A key appears in a diff, a log, or the conversation | Rotate it; move it to `.env`; add the name to `.env.example` |
| Search foundations skipped | Public pages have default titles and no sitemap | Add the foundation tasks to the sprint before it leaves stage 6 |
| Intent documents edited to match code | The PRD or design system changed in a build pull request | Revert; run `/every:amend` and ask the user |
| "Tests pass" taken as "app runs" | Nobody started the app | Start it and walk the sprint's sentence |

## Hand-off

Stage 7 (Independent Verification and Validation) needs:

- The sprint file with its acceptance checks.
- The diff for the sprint (the range of merged commits).
- The running app, or the commands to start it, with test accounts and seed data.
- The synced documents.

The verifier does not receive the builders' reasoning, conversations, or reports. Continue with [07-independent-verification-and-validation.md](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md).
