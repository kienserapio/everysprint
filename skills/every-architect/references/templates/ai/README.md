---
title: AI Engineering index
stage: ai-track
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# AI Engineering track

Purpose: index of the AI documents, their status, and the checks the track adds to the stage gates.

<!-- Destination in a project: docs/ai/README.md. Create this folder only when the product calls a model. -->

## Files

| File | Contents | Status |
|---|---|---|
| [ai-spec.md](ai-spec.md) | What the model does, with what context, and how quality, safety, and cost are controlled | <draft \| in-review \| approved> |
| [prompts/](prompts/README.md) | Versioned prompts and their change history | <count> prompts |
| [evals/](evals/README.md) | Evaluation sets, graders, and results | <count> suites |

## Track checks by stage

The AI track adds checks to the gates of the stages below. It has no gate of its own.

| Stage | Added check | Result | Evidence |
|---|---|---|---|
| 2 Requirements Definition | The AI task, its users, and unacceptable outputs are defined | <pass \| fail> | <ai-spec.md section> |
| 3 Architecture and Systems Engineering | Model choice, context sources, and fallbacks are decided, each with an ADR where significant | <pass \| fail> | <ADR numbers> |
| 4 Implementation Planning | An evaluation set exists before the feature is built | <pass \| fail> | <evals/> |
| 6 Agentic Development | Prompts are versioned files, not strings scattered in code | <pass \| fail> | <prompts/> |
| 7 Independent Verification and Validation | Evaluation thresholds are met; guardrails are tested | <pass \| fail> | <eval run> |
| 8 Deployment Engineering and Operations | Cost, latency, and error monitoring are live for model calls | <pass \| fail> | <dashboard> |
