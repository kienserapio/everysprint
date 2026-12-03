---
title: Test plan
stage: 4
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Test plan

Purpose: what will be tested, how, and when, so that "it works" has the same meaning for the builder and the verifier.

<!-- Size this to the project. A small static site may need only the "Checks every sprint" and "Manual checks" sections. -->

## Scope

| In scope | Out of scope | Reason |
|---|---|---|
| <feature or module> | <what is not tested> | <third-party code, prototype, deferred> |

## Test levels

| Level | Covers | Tool | Written by | Runs |
|---|---|---|---|---|
| Unit | <pure logic> | <tool> | Sprint executor | <every commit> |
| Integration | <modules with real dependencies> | <tool> | Sprint executor | <every pull request> |
| End to end | <critical user flows> | <tool> | <who> | <before each sprint closes> |
| Accessibility | <pages and components> | <tool and manual checks> | Independent verifier | <each sprint> |
| Performance | <pages or endpoints> | <tool> | Independent verifier | <before release> |
| Security | <access rules, inputs, secrets> | <review and tools> | Independent verifier | <each sprint> |

## Critical flows

<!-- The flows that must never break. Each needs an end-to-end check, automated or manual. -->

| Flow | Steps | Expected result | Automated |
|---|---|---|---|
| <flow> | <short step list> | <result> | <yes \| no> |

## Checks every sprint

<!-- The commands the builder runs before reporting and the verifier runs again. -->

```bash
<typecheck command>
<lint command>
<test command>
<build command>
```

## Manual checks

| Check | How | Pass condition |
|---|---|---|
| Layout at 360, 768, and 1280 pixels wide | Screenshot each page | No overflow, no overlap, nothing cut off |
| Keyboard access | Tab through every page | Every control is reachable and shows focus |
| Component states | Trigger each state | Default, hover, focus, active, disabled, loading, empty, and error all render |
| Reduced motion | Enable the system setting | Non-essential motion stops |

## Test data

<!-- Where test data comes from and how it is reset. No real personal data. -->

## Environments

| Environment | Used for | Data |
|---|---|---|
| <local \| preview \| staging> | <which tests> | <seed data> |

## Entry and exit conditions

| Condition | Definition |
|---|---|
| A task is ready to verify | Its acceptance checks pass for the builder; typecheck, lint, and tests pass |
| A sprint passes | Every acceptance check passes for the verifier; zero open blockers; documents in sync |
| A finding is a blocker | <definition: an acceptance check fails, data loss, security flaw, accessibility failure at level A or AA> |

## Coverage targets

<!-- State a target only if it will be enforced. Say what is deliberately not covered. -->

| Area | Target | Enforced by |
|---|---|---|
| <module> | <target> | <CI rule or review> |
