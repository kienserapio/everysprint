---
title: AI specification
stage: ai-track
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# AI specification

Purpose: what the model is asked to do, what it is given, how its output is checked, and what happens when it is wrong, slow, or unavailable.

<!-- Write this only when the product calls a model. Model names, prices, limits, and parameters change: every such claim carries a link to the provider's documentation and the date it was checked. -->

## Framing

| Question | Answer |
|---|---|
| What task does the model perform | <one sentence> |
| Who sees or relies on the output | <persona> |
| Why a model, and not rules or search | <reason> |
| What a good output looks like | <description, with an example> |
| What an unacceptable output looks like | <description, with an example> |
| What happens when the output is wrong | <who notices, what it costs, how it is corrected> |
| Human review | <none \| before the user sees it \| on request \| sampled> |

## AI features

| ID | Feature | Input | Output | Requirement | Risk if wrong |
|---|---|---|---|---|---|
| AI-1 | <feature> | <what goes in> | <what comes out> | <FR-n> | <low \| medium \| high: why> |

## Models and routing

| Feature | Model | Why this model | Fallback | Source (date checked) |
|---|---|---|---|---|
| <AI-1> | <provider and model identifier> | <quality, speed, cost, context size> | <second model, cached answer, or a non-AI path> | <link> (<YYYY-MM-DD>) |

<!-- Routing rules: when a cheaper or faster model is used, and when the request is escalated. -->

## Prompts

<!-- Prompts live as files in prompts/. Summarize here. -->

| Prompt | File | Used by | Version |
|---|---|---|---|
| <name> | `prompts/<file>` | <AI-1> | <version> |

## Context

<!-- Everything placed in front of the model, where it comes from, and how much of the budget it may use. -->

| Source | Contents | Selected how | Budget | Freshness |
|---|---|---|---|---|
| <system instructions \| user input \| retrieved documents \| conversation history \| tool results> | <contents> | <fixed \| retrieved \| summarized> | <share of the context window> | <how current it must be> |

## Retrieval

<!-- Delete if the product does not retrieve documents. -->

| Topic | Decision |
|---|---|
| Sources indexed | <what, and who can see each> |
| Chunking | <method and size> |
| Search method | <keyword \| vector \| hybrid>, with reranking: <yes \| no> |
| Access control | <how a user is prevented from retrieving what they may not see> |
| Citations | <how the answer points at its sources> |
| Update schedule | <when the index is refreshed> |

## Tools and agents

<!-- Delete if the model calls no tools. -->

| Tool | What it does | Side effects | Needs confirmation | Limits |
|---|---|---|---|---|
| <tool> | <action> | <reads only \| writes: what> | <yes \| no> | <rate, scope, budget> |

Agent loop limits: <maximum steps, maximum cost per task, stop conditions>.

## Structured outputs

| Output | Schema | Validated by | On invalid output |
|---|---|---|---|
| <output> | <schema location> | <validator> | <retry \| repair \| fall back> |

## Evaluation

<!-- Evaluation sets and results live in evals/. State the thresholds here. An evaluation set exists before the feature is built. -->

| Suite | Measures | Cases | Grader | Threshold | Runs |
|---|---|---|---|---|---|
| <suite> | <accuracy, groundedness, format, tone, safety> | <n> | <exact match \| rubric \| model-graded \| human> | <minimum score> | <every prompt change \| every release> |

## Guardrails

| Risk | Control | Tested by |
|---|---|---|
| Prompt injection through user input or retrieved content | <control> | <eval suite or test> |
| Leaking personal or confidential data | <control> | <test> |
| Harmful or off-topic output | <control> | <test> |
| Actions taken without consent | <control> | <test> |
| Unbounded cost or loops | <control> | <test> |

### Data handling

| Question | Answer |
|---|---|
| What user data is sent to the provider | <data> |
| Is it retained or used for training by the provider | <answer, with a link to the provider's terms and the date checked> |
| What is logged, and for how long | <answer> |
| How a user's data is deleted | <process> |

## Cost, latency, and observability

| Feature | Expected calls per day | Cost per call | Monthly cost | Latency target | Streaming |
|---|---|---|---|---|---|
| <AI-1> | <number> | <amount, with pricing source and date> | <amount> | <time to first output, total time> | <yes \| no> |

| Control | Setting |
|---|---|
| Budget alert | <threshold and who is told> |
| Per-user limit | <limit> |
| Caching | <what is cached and for how long> |
| Timeouts and retries | <values> |
| Tracing | <what is recorded for each call: prompt version, model, tokens, latency, outcome> |

## Failure behavior

| Failure | User sees | System does |
|---|---|---|
| Provider is unavailable | <message or fallback> | <retry, switch model, queue> |
| Response is too slow | <state> | <timeout and fallback> |
| Output fails validation | <state> | <retry or fall back> |
| Guardrail blocks the output | <message> | <log and count> |

## Open questions

| Question | Owner | Decision |
|---|---|---|
| <question> | <who> | <O-n> |
