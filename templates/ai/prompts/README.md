---
title: Prompt index
stage: ai-track
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Prompts

Purpose: index of every prompt the product uses, where it lives, and how it has changed.

<!-- Destination in a project: docs/ai/prompts/README.md. Each prompt is its own file in this folder so that changes show up in review. A prompt change is a code change: it is evaluated before it ships. -->

## Rules

1. One prompt per file. Name files by purpose, in lowercase with hyphens.
2. Application code loads prompts from files or from a single module. Prompts are not written inline where they are used.
3. Every change to a prompt gets a row in the change history and a run of its evaluation suite.
4. Prompts contain no secrets and no real personal data, including in examples.

## Prompt list

| Prompt | File | Role | Used by | Model | Version | Evaluation suite |
|---|---|---|---|---|---|---|
| <name> | `<file>` | <system \| user template \| tool description \| grader> | <feature ID> | <model> | <version> | `../evals/<suite>` |

## Prompt file format

Each prompt file starts with a short header, followed by the prompt text.

```markdown
---
name: <prompt name>
version: <n>
feature: <feature ID>
model: <model the prompt was tuned for>
variables: [<variable>, <variable>]
---

<prompt text, with variables marked consistently>
```

## Variables

| Prompt | Variable | Source | Trusted | Notes |
|---|---|---|---|---|
| <name> | `<variable>` | <user input \| database \| retrieval \| system> | <yes \| no> | <untrusted values are delimited and never treated as instructions> |

## Change history

| Date | Prompt | Version | Change | Reason | Evaluation result | Commit |
|---|---|---|---|---|---|---|
| <YYYY-MM-DD> | <name> | <n> | <what changed> | <failure it fixes> | <score before and after> | <commit> |
