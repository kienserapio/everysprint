---
title: Architecture design document
stage: 3
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Architecture design document

Purpose: the shape of the system, what each part is responsible for, and why it is built this way.

<!-- This document explains structure and reasons. File-level detail belongs in tdd.md. Each significant choice links to an ADR in adr/. -->

## Context and constraints

<!-- What the system must do (link the PRD), who uses it, expected load, and the constraints that shaped the design: deadline, budget, team skills, what already exists and must be kept. -->

| Constraint | Value | Source |
|---|---|---|
| Users at launch, and in six months | <numbers> | <decision ID> |
| Platforms | <web \| mobile \| both>; offline <needed \| not needed> | <decision ID> |
| Accounts and roles | <none \| single role \| roles \| multiple organizations> | <decision ID> |
| Existing systems to keep | <repository, database, hosting, or "none"> | <decision ID> |
| Maintainer after hand-off | <who, and how technical> | <decision ID> |

## System diagram

<!-- One diagram showing users, the system's components, external services, and the direction of data. Use a text diagram so it can be reviewed in a diff. -->

```mermaid
flowchart LR
  user[<User>] --> client[<Client>]
  client --> service[<Service>]
  service --> store[(<Data store>)]
  service --> external[<External service>]
```

## Components and responsibilities

<!-- One row per component. A responsibility is what the component owns, stated so that it is clear what it does not own. -->

| Component | Responsibility | Depends on | Owned data |
|---|---|---|---|
| <component> | <what it owns> | <components or services> | <data or "none"> |

## Data flow

<!-- Walk through the two or three most important flows step by step: what the user does, which component handles it, what is read or written, what comes back. -->

### <Flow name>

1. <step>
2. <step>
3. <step>

## Stack

<!-- One line of reasoning per choice, and a link to the ADR for each significant one. -->

| Layer | Choice | Reason | ADR |
|---|---|---|---|
| <language and runtime> | <choice> | <one line> | <adr/0001-...> |
| <framework> | <choice> | <one line> | <ADR> |
| <data store> | <choice> | <one line> | <ADR> |
| <hosting> | <choice> | <one line> | <ADR> |

## Security and access model

<!-- Who can do what, and how that is enforced. Cover authentication, authorization, data isolation, secrets, input validation, and personal data. -->

| Actor | Can read | Can write | Enforced by |
|---|---|---|---|
| <role> | <data> | <data> | <mechanism> |

### Sensitive data

| Data | Sensitivity | Where it is stored | Protection |
|---|---|---|---|
| <data> | <personal \| confidential \| public> | <location> | <encryption, access rule, retention> |

## Failure modes

<!-- What can fail, how the user experiences it, how it is detected, and what recovers it. -->

| Failure | User impact | Detection | Recovery |
|---|---|---|---|
| <dependency is down> | <what the user sees> | <alert or check> | <automatic retry, fallback, manual step> |

## What changes at ten times the load

<!-- The first thing that breaks, the sign that it is about to, and the planned response. Link infrastructure.md. -->

| Bottleneck | Early sign | Response |
|---|---|---|
| <component or limit> | <metric and threshold> | <change to make> |

## Alternatives considered

<!-- Whole-architecture alternatives that were rejected, in one line each. Single-choice alternatives belong in the ADRs. -->

| Alternative | Why rejected |
|---|---|
| <approach> | <reason> |
