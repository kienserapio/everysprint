---
title: Development conventions
stage: 6
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Development conventions

Purpose: the working rules for writing, committing, and reviewing code in this project, so that every agent's output looks like it came from one author.

<!-- This is a technical document: it follows how the repository actually works. Start from the conventions summary in docs/03-architecture/tdd.md and extend it as rules are learned. -->

## Before starting a task

1. Read `AGENTS.md` and `docs/DECISIONS.md`.
2. Read the task and its acceptance checks in the sprint plan.
3. Confirm the working tree is clean and the branch is up to date.
4. <project-specific step>

## Code style

| Topic | Rule | Enforced by |
|---|---|---|
| Formatting | <formatter and config> | <tool> |
| Linting | <linter and config> | <tool> |
| Naming: files | <rule> | <review \| lint> |
| Naming: code | <rule> | <review \| lint> |
| Imports | <order, aliases> | <tool> |
| Comments | <when to write one> | <review> |
| Types | <strictness, rules on escape hatches> | <typecheck> |

## Structure rules

<!-- Where new code goes. Refer to the module table in the technical design. -->

| Adding a | Put it in | Notes |
|---|---|---|
| <page or route> | <path> | <rule> |
| <component> | <path> | <check the component inventory first> |
| <data access function> | <path> | <rule> |
| <test> | <path> | <naming rule> |

## Interface rules

<!-- Delete if the project has no interface. -->

- Use tokens from the design system. Do not write raw color, spacing, radius, or duration values.
- Every interactive element implements every state that applies to it.
- Check the layout at 360, 768, and 1280 pixels wide before reporting a task as built.
- <project-specific rule>

## Testing rules

| Rule | Detail |
|---|---|
| What needs a test | <rule> |
| Where tests live | <path and naming> |
| What must not be mocked | <rule> |
| When a test is flaky | <fix it or remove it; do not retry until it passes> |

## Version control

| Topic | Rule |
|---|---|
| Trunk | <branch name> |
| Branch names | <pattern, for example `sprint-NN/task-id-short-name`> |
| Commit messages | <format> |
| Commit size | <one logical change per commit> |
| Merging | <method, and who merges> |
| Parallel work | <one branch or worktree per building agent> |

## Dependencies

1. Check whether an existing dependency already does the job.
2. <how a new dependency is proposed and approved>
3. Record significant additions as an ADR.

## Secrets and configuration

- Secrets live in `.env` locally and in the host's environment settings.
- `.env` is never committed. `.env.example` lists every variable name without values.
- <project-specific rule>

## Definition of built

A task is built when all of these are true:

- [ ] Every acceptance check for the task passes
- [ ] Typecheck, lint, and tests pass
- [ ] The application runs
- [ ] `progress.md` is updated with evidence
- [ ] The sprint log has an entry for the task
- [ ] Any technical document the change affects is updated, or the drift is reported

A task is verified only when the independent verifier says so.

## Lessons learned

<!-- Rules added because something went wrong. Each names the sprint it came from. -->

| Rule | Reason | From |
|---|---|---|
| <rule> | <what happened> | <sprint NN> |
