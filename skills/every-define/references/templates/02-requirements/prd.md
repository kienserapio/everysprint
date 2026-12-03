---
title: Product requirements document
stage: 2
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Product requirements document

Purpose: what the product must do, for whom, and how success is measured, so that every later stage builds the same thing.

<!-- Product decisions only. Do not name endpoints, database tables, libraries, frameworks, or hosting providers here; those belong in the technical design. Every statement should trace to a decision in docs/DECISIONS.md or a finding in the research brief. -->

## Summary

<!-- Three or four sentences: what this is, who it is for, the problem it removes, and what the first release delivers. -->

## Problem and users

### Problem

<!-- What goes wrong today, for whom, and what it costs them. Reference the research findings. -->

### Users

<!-- One line per user group. Full detail lives in personas.md. -->

| User | What they are doing right before they use this | What they use today |
|---|---|---|
| <user group> | <situation> | <current workaround> |

### Other people who touch it

<!-- Administrators, staff, support, clients, reviewers. Write "None" if there are none. -->

## Goals and success measures

<!-- Each goal has a measure with a number and a date. "Improve engagement" is not a measure. -->

| Goal | Measure | Baseline | Target | By when | How it is measured |
|---|---|---|---|---|---|
| <goal> | <metric> | <current value or "unknown"> | <number> | <date> | <tool or method> |

## Non-goals

<!-- What the first release deliberately does not do. Be specific; non-goals prevent scope creep more than goals do. -->

| Non-goal | Reason | Revisit when |
|---|---|---|
| <thing that is out> | <why> | <condition or "never"> |

## Requirements

<!-- Numbered, testable statements of behavior from the user's point of view. Priority: must, should, could. Stories and acceptance criteria live in user-stories.md. -->

### Functional requirements

| ID | Requirement | Priority | Story |
|---|---|---|---|
| FR-1 | <The user can ...> | <must \| should \| could> | <US-n> |

### Quality requirements

<!-- Speed as the user feels it, accessibility level, supported devices and browsers, languages, availability, privacy. State each as an outcome, not a technique. -->

| ID | Requirement | Measure |
|---|---|---|
| QR-1 | <quality the user experiences> | <how it is checked> |

### Content requirements

<!-- Copy, images, legal text, translations: what is needed, who supplies it, and by when. Delete if not applicable. -->

| Content | Supplied by | Needed by |
|---|---|---|
| <item> | <who> | <date or sprint> |

## Scope by release

| Release | Included | Target date |
|---|---|---|
| First release | <requirement IDs> | <date> |
| Later | <requirement IDs> | <date or "not scheduled"> |

## Constraints

<!-- Time, budget, legal, privacy, confidentiality, brand, and anything that already exists and must be kept. -->

| Constraint | Detail | Source |
|---|---|---|
| Deadline | <date and what it is tied to> | <decision ID> |
| Budget | <limit> | <decision ID> |
| Legal and privacy | <rules that apply> | <decision ID or source> |

## Risks and open questions

| Risk or question | Impact | Likelihood | Mitigation or owner |
|---|---|---|---|
| <risk> | <high \| medium \| low> | <high \| medium \| low> | <action, or the open-decision ID> |

## Approval

| Item | Approved by | Date | Decision |
|---|---|---|---|
| Scope | <user> | <YYYY-MM-DD> | <D-n> |
| Non-goals | <user> | <YYYY-MM-DD> | <D-n> |
| Success measures | <user> | <YYYY-MM-DD> | <D-n> |
