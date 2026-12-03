---
title: Technical design document
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Technical design document

Purpose: how the code is organized and written, in enough detail that any agent can add a feature without asking where things go.

<!-- This is a technical document: it follows the code. Sync updates it automatically when the code changes. Keep it accurate rather than aspirational. -->

## Repository structure

<!-- The directory tree to two or three levels, with one line saying what each directory holds. -->

```text
<root>/
  <dir>/        <what lives here>
  <dir>/        <what lives here>
```

## Modules and interfaces

<!-- One row per module. The interface is what other modules may call; everything else is private. -->

| Module | Location | Public interface | May depend on | Must not depend on |
|---|---|---|---|---|
| <module> | <path> | <functions, components, or routes it exposes> | <modules> | <modules> |

## Data access patterns

<!-- How code reads and writes data: where queries live, how they are validated, how transactions and migrations are handled. Write "No data store" if there is none. -->

## State management

<!-- Where state lives (server, URL, client memory, device storage), which is the source of truth for each kind of state, and how it is kept in sync. -->

| State | Source of truth | Lifetime | Notes |
|---|---|---|---|
| <kind of state> | <location> | <request \| session \| persistent> | <caching or sync rule> |

## Error handling

<!-- How errors are raised, caught, logged, and shown. What the user sees for expected failures and for unexpected ones. What is retried. -->

| Error class | Handled where | User sees | Logged |
|---|---|---|---|
| <validation \| not found \| permission \| dependency \| unexpected> | <layer> | <message or state> | <yes, with what context> |

## Testing approach

<!-- What is tested at each level and what is deliberately not tested. The full plan lives in docs/04-planning/test-plan.md. -->

| Level | What it covers | Tool | Runs when |
|---|---|---|---|
| Unit | <scope> | <tool> | <every commit \| pull request> |
| Integration | <scope> | <tool> | <when> |
| End to end | <scope> | <tool> | <when> |

## Conventions

<!-- Summary only. The working copy lives in docs/06-development/conventions.md once development starts. -->

| Topic | Rule |
|---|---|
| Naming | <files, components, functions, database objects> |
| Formatting and linting | <tools and config files> |
| Commits | <message format> |
| Branches | <trunk name, branch naming, merge method> |
| Dependencies | <how a new one is approved> |

## Build and run commands

```bash
<install dependencies>
<run locally>
<typecheck>
<lint>
<test>
<build for production>
```

## Environment variables

<!-- Names and purposes only. Never values. -->

| Variable | Purpose | Required in | Secret |
|---|---|---|---|
| `<NAME>` | <what it configures> | <local \| staging \| production> | <yes \| no> |

## Known deviations

<!-- Places where the code does not follow this document, and the plan for each. Sync adds rows here when it finds drift it cannot resolve. -->

| Deviation | Reason | Plan |
|---|---|---|
| <what differs> | <why> | <fix, or accept and update this document> |
