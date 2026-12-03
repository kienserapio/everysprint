---
title: User stories
stage: 2
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# User stories

Purpose: each thing a user needs to do, written so that it can be planned as tasks and checked as done.

<!-- One story per user goal. Acceptance criteria describe observable behavior, not implementation. Each story links to a requirement in prd.md. -->

## Story map

| ID | Story | Persona | Requirement | Priority | Release |
|---|---|---|---|---|---|
| US-1 | <short title> | <persona> | <FR-n> | <must \| should \| could> | <first \| later> |

## Stories

### US-1: <short title>

**As a** <persona>, **I want** <capability>, **so that** <outcome>.

**Acceptance criteria**

<!-- Given / when / then. Cover the normal path, at least one edge case, and the failure path. -->

1. Given <starting state>, when <action>, then <observable result>.
2. Given <edge case>, when <action>, then <observable result>.
3. Given <failure condition>, when <action>, then <what the user sees and can do next>.

**Notes**

- Out of scope for this story: <what it does not cover>
- Depends on: <US-n or "nothing">
- Open questions: <decision ID or "none">

<!-- Copy the block above for each story. -->

## Stories deferred

| Story | Reason | Revisit when |
|---|---|---|
| <short title> | <why it is not in the first release> | <condition> |
