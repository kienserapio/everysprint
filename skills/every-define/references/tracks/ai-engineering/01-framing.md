# Framing the model's job

Decide whether the product needs a model at all, and if it does, choose the least autonomous design that meets the requirement.

## Purpose

Most cost, latency, and reliability problems in model-backed products come from a design that is more autonomous than the task needs. This file gives a method for choosing the right level before any prompt is written.

The result is sections 1 and 2 of `docs/ai/ai-spec.md` and one architecture decision record that states the chosen level and why.

## When it applies

| Stage | Use |
|---|---|
| [2 Requirements Definition](../../stages/02-requirements-definition.md) | Decide whether a model is needed. Write purpose, behavior, and failure handling. |
| [3 Architecture and Systems Engineering](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md) | Choose the autonomy level and record it in an ADR. |
| Any later stage | Revisit when someone proposes adding autonomy. |

## Decisions to make

1. Does this feature need a model, or does ordinary code do it?
2. If a model, which level on the autonomy ladder below?
3. Where does a human review, approve, or take over?
4. What does the user see when the model fails or is unsure?

## Step 1: Decide whether a model is needed

A model earns its place when the input or the judgment is hard to express as rules. OpenAI's agent guide names three signs that a task resists conventional automation: it needs nuanced judgment with many exceptions, its rule set has grown too tangled to maintain, or it depends on unstructured input such as free text and documents.

Apply the test in order and stop at the first row that fits.

| If the task is | Use | Why |
|---|---|---|
| Lookup, arithmetic, sorting, filtering, or validation against known rules | Ordinary code | Exact, free, instant, testable |
| Matching text against a small fixed vocabulary | Keyword rules or a lookup table | Deterministic and easy to audit |
| Search over text where exact words matter | Full-text search | No model cost. See [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md) |
| Open text in, one of a few labels or fields out | One model call with a schema | Judgment is needed, autonomy is not |
| Open text in, open text out | One model call, possibly with retrieval | Generation is the model's strength |
| Several steps, known in advance | A workflow of model calls | Steps are fixed, so code controls the order |
| Steps that cannot be known in advance | An agent | Only now does the model choose its own path |

Write the reason in the spec's Purpose section. "Because users expect AI" is not a reason. Name the input that rules cannot handle.

## Step 2: Start with the simplest thing that works

Both Anthropic and OpenAI give the same advice: begin with the simplest design and add complexity only when a measured result demands it. Anthropic notes that for many applications a single well-built call with retrieval and examples is enough, and that agentic designs trade latency and cost for task performance.

In practice:

1. Build one call with a clear prompt and a handful of real inputs.
2. Write the first eval cases from the interview examples. See [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md).
3. Measure. Move up one level only if the evals fail for a reason the next level fixes.
4. Record each move up as an ADR with the eval numbers before and after.

## Step 3: Choose a level on the autonomy ladder

Anthropic separates two kinds of system. A **workflow** runs model calls along paths that code defines in advance. An **agent** lets the model direct its own steps and tool use. Workflows are predictable. Agents are flexible. Choose the lowest level that passes.

| Level | Design | Who controls the steps | Use when |
|---|---|---|---|
| 0 | No model | Code | Rules cover the task |
| 1 | Single call | Code | One judgment or one generation |
| 2 | Single call with retrieval or one tool | Code | The model needs facts it does not have |
| 3 | Workflow | Code | The task splits into fixed steps |
| 4 | Agent with read-only tools | Model | Steps cannot be predicted, but nothing is changed |
| 5 | Agent with write tools behind approval | Model, human approves | The agent proposes actions, a person confirms |
| 6 | Agent with autonomous write tools | Model | Actions are low-risk, reversible, and well-evaluated |

### Workflow patterns at level 3

These are the five workflow patterns Anthropic describes. [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) covers how to build each.

| Pattern | Shape | Fits |
|---|---|---|
| Prompt chaining | Fixed sequence, each call uses the previous output, with code checks between steps | Tasks that split cleanly into ordered subtasks |
| Routing | Classify the input, then send it to a specialized prompt or model | Distinct input categories that are handled differently |
| Parallelization | Independent subtasks at once, or the same task several times for a vote | Speed, or higher confidence from several attempts |
| Orchestrator-workers | One call plans subtasks at runtime and delegates them | Subtasks that depend on the input and cannot be listed in advance |
| Evaluator-optimizer | One call drafts, another critiques, in a loop | Clear quality criteria where revision measurably helps |

### When an agent is justified

All of these should be true before choosing level 4 or above:

- The number and order of steps cannot be known in advance.
- A fixed workflow was tried, or can be shown on paper to fail.
- The outcome can be checked, by a test, a grader, or a person.
- The cost and time of a multi-step loop are acceptable for the use case.
- There is a stop condition, such as a step limit, and a human hand-off.

## Step 4: Add autonomy only on evidence

Autonomy is added one rung at a time, and each rung has an entry condition.

| Move | Entry condition |
|---|---|
| Single call to workflow | Evals show one prompt is doing two jobs badly |
| Workflow to read-only agent | Evals show the fixed path misses cases that need a different order of steps |
| Read-only to write behind approval | The read-only agent's proposed actions are correct at the pass bar over real traffic |
| Approval to autonomous write | Approval logs show humans accept nearly all proposals for that action type, the action is reversible, and its limits are enforced in code |

OpenAI's guide makes a related point about multiple agents: get the most out of one agent first, and split only when instructions become too branched to follow or tools overlap enough to confuse selection.

Going down the ladder is always allowed and needs no evidence beyond a simpler design passing the same evals.

## Step 5: Design the human-in-the-loop points

Decide these in stage 2, not after an incident.

| Point | What happens | When to use |
|---|---|---|
| Review before use | A person reads the output before it has any effect | Drafts, content that will be published, anything with legal or medical weight |
| Approval before action | The system shows the proposed action and waits | Anything that writes, sends, spends, or deletes |
| Escalation | The system stops and hands the case to a person | The model is unsure, has retried too often, or the user asks for a person |
| Sampling after the fact | A person reviews a sample of completed outputs | Low-risk, high-volume output |
| Override | The user can edit, undo, or reject | Always, where the interface allows it |

OpenAI's guide names two triggers for human intervention: exceeding a failure threshold such as repeated retries, and high-risk actions that are sensitive, irreversible, or costly. Use both.

An approval screen must show what will happen, to what, and whether it can be undone. "Allow?" on its own is not an approval.

## Step 6: Write the failure behavior

The interview question "what happens when it is wrong, and who notices" must have a written answer.

1. List the ways the output can be wrong: false, incomplete, off-topic, unsafe, malformed, slow, or absent.
2. For each, write what the user sees and what the system does.
3. Name who reviews failures and how often. See [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md).
4. Give the model a permitted way to say it does not know.

## What to record

```markdown
## 1. Purpose
Job: <one sentence>
Why a model: <the input or judgment that rules cannot handle>
Autonomy level: <0-6>, see ADR-<n>

## 2. Behavior
Must do: <list>
Must never do: <list, each linked to an eval case>
Tone: <one line>
When unsure: <what it says or does>
On failure: <what the user sees>
Human points: <review, approval, escalation, sampling>
```

## Checklist

- [ ] The spec names the specific input or judgment that needs a model.
- [ ] Features that rules can handle are built with code.
- [ ] The autonomy level is stated, with an ADR.
- [ ] A lower level was tried or reasoned through and found insufficient.
- [ ] Every action that writes, sends, spends, or deletes has an approval or a documented reason for none.
- [ ] There is an escalation path to a person.
- [ ] Failure behavior is written for each failure type.
- [ ] The model has a permitted "I do not know" path.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| A model does what a query could do | The prompt asks for a count, a sort, or a lookup | Replace with code. Keep the model for the open-text part only |
| Agent chosen first | No ADR compares it with a workflow | Build the workflow version, run the evals, compare |
| Several agents where one would do | Agents pass messages but never disagree or work in parallel | Merge into one agent with clearer tools |
| No stop condition | Runs vary wildly in step count and cost | Add a step limit and escalation. See [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) |
| Approval fatigue | Users approve in under a second, every time | Approve fewer, higher-risk actions, and show a clearer summary |
| Silent wrong answers | No one can say how often the output is wrong | Add sampling review and a quality metric |
| Forced answers | The model invents content when it lacks facts | Allow and test an explicit "not enough information" reply |

## Sources

All checked 2026-12-03.

- Anthropic, "Building effective AI agents" (workflows versus agents, the five workflow patterns, start simple): <https://www.anthropic.com/engineering/building-effective-agents>
- OpenAI, "A practical guide to building agents" (when to build an agent, single agent first, human intervention triggers): <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
- HumanLayer, "12-factor agents" (own your control flow, contact humans with tool calls, small focused agents): <https://github.com/humanlayer/12-factor-agents>
- OWASP, "LLM06:2025 Excessive Agency": <https://genai.owasp.org/llmrisk/llm062025-excessive-agency/>
