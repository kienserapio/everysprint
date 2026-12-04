# AI Engineering track

The AI Engineering track is cross-stage guidance for products that call a language model. It is not a stage. It adds work inside five of the nine lifecycle stages and produces its own small set of project documents under `docs/ai/`.

## Purpose

A model call is an unreliable, metered, externally hosted dependency that reads text from people you do not control. Ordinary engineering practice does not cover that on its own.

This track adds the missing parts: a written specification of model behavior, prompts kept as reviewed files, a test set that runs on every change, limits on what the model may do, and a ceiling on what it may cost.

## When the track is on

The track is on only when the shipped product calls a model at runtime. Using an AI coding agent to build the product does not turn it on.

| Product | Track |
|---|---|
| Assistant, copilot, chat, or question answering over documents | On |
| Generation, summarization, extraction, or classification done by a model | On |
| An agent that calls tools or takes actions for a user | On |
| Voice input or output that passes through a speech or language model | On |
| Semantic search that uses embeddings | On |
| Landing page, brochure site, or plain create-read-update-delete system | Off |

If the answer changes mid-project, run `/every:amend`, turn the track on, and start at [01-framing.md](01-framing.md).

In lite mode the agent creates `docs/ai/ai-spec.md` and one eval file only. In full mode it loads the track file that matches the current stage, as listed below.

## What the track adds to each stage

| Stage | Added work | Track files |
|---|---|---|
| [2 Requirements Definition](../../stages/02-requirements-definition.md) | Decide whether a model is needed. Record what it must do, must never do, and how it fails. Record consent and human hand-off. Run the interview below. | [01-framing.md](01-framing.md), [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |
| [3 Architecture and Systems Engineering](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md) | Choose models and routing, fallback, context and retrieval design, tool design, data handling, and a cost model. Write an ADR for each significant choice. | [02-models-and-routing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/02-models-and-routing.md), [04-context-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/04-context-engineering.md), [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md), [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md), [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) |
| [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Write prompts as versioned files. Define output schemas and tools. Add streaming, retries, fallback, and server-side caps. | [03-prompt-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/03-prompt-engineering.md), [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md), [07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md) |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Run the eval set and regression suite. Run prompt-injection and data-leak tests. Compare results to the pass bar. | [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md), [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |
| [8 Deployment Engineering and Operations](https://github.com/kienserapio/everysprint/blob/main/stages/08-deployment-engineering-and-operations.md) | Log every call. Enforce cost caps. Monitor latency, cost, and quality. Set alerts. | [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) |

Stages 1, 4, 5, and 9 get no dedicated track file. Stage 4 still plans the work above as ordinary sprint tasks, each with acceptance checks.

## Files in this track

| File | Covers |
|---|---|
| [01-framing.md](01-framing.md) | Whether a model is needed, the simplest design that works, workflow versus agent, human-in-the-loop |
| [02-models-and-routing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/02-models-and-routing.md) | Choosing models by task, tiering, routing, fallback, low-cost and local options |
| [03-prompt-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/03-prompt-engineering.md) | Prompt structure, examples, reasoning, versioned prompt files, review, cache-friendly layout |
| [04-context-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/04-context-engineering.md) | Context as a budget, retrieval timing, compaction, memory, sub-agent isolation |
| [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md) | Retrieval-augmented generation from ingestion to evaluation |
| [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) | Tool design, agent patterns, MCP, approvals, action logs, loop limits |
| [07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md) | Schemas, validation, retries, native features versus parsing |
| [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md) | Test sets, graders, regression runs, CI, pass bars |
| [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) | Prompt injection, least privilege, personal data, output filtering, abuse limits, consent |
| [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) | Token budgets, caching, batching, streaming, caps, logging, tracing, alerting |

## Project outputs

All track outputs live in the project's `docs/ai/` folder. The folder is created only when the track is on.

| Path | Contents | Written in |
|---|---|---|
| `docs/ai/README.md` | Index of the folder: files, status, last eval result | Stage 2, updated each stage |
| `docs/ai/ai-spec.md` | The single specification of model behavior (outline below) | Stages 2 and 3, kept in sync after |
| `docs/ai/prompts/` | One file per prompt, with a version and a changelog line | Stage 6 |
| `docs/ai/evals/` | Test cases, grader definitions, and dated run results | Stages 6 and 7 |

Sync rules follow the kit's document rules. Sections 1, 2, and 11 of the spec describe intent and change only with user approval. The other sections follow what was built and are updated by `/every:sync`.

## The ai-spec.md outline

Use these eleven sections in this order. A section may be one line, but it may not be missing.

| # | Section | What it records | Guidance |
|---|---|---|---|
| 1 | Purpose | The job the model does, in one sentence. Why a model is needed. | [01-framing.md](01-framing.md) |
| 2 | Behavior | Must do, must never do, tone, and what the user sees on failure | [01-framing.md](01-framing.md), [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |
| 3 | Models | Each call site, its model tier, its fallback, and the reason | [02-models-and-routing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/02-models-and-routing.md) |
| 4 | Context | What goes into each prompt, retrieval sources, memory, size budget | [04-context-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/04-context-engineering.md), [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md) |
| 5 | Tools | Each tool, its inputs, what it may change, its risk rating, what needs approval | [06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) |
| 6 | Outputs | The schema for every machine-read response | [07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md) |
| 7 | Guardrails | Input checks, output checks, refusal behavior, injection defenses | [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |
| 8 | Evals | The test set, the graders, the pass bar, when it runs | [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md) |
| 9 | Cost and latency | Budget per call and per user, caps, target time to first token | [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) |
| 10 | Observability | What is logged, where, how long, and who reviews it | [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) |
| 11 | Privacy | What data is sent to which provider, retention, consent wording | [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |

## Interview

These questions are asked live during the stage 2 and stage 3 interviews, one at a time. Answers are logged in `docs/DECISIONS.md` and then written into the spec section shown.

| # | Question | Feeds spec section |
|---|---|---|
| 1 | What does a perfect answer look like? Show one real example. | 2 Behavior, 8 Evals |
| 2 | What must it never say or do? | 2 Behavior, 7 Guardrails |
| 3 | What happens when it is wrong, and who notices? | 2 Behavior, 10 Observability |
| 4 | What data may leave the app, and to which providers? | 11 Privacy |
| 5 | What is the monthly budget, and what cost per user is acceptable? | 9 Cost and latency |
| 6 | How fast must the first word appear? | 9 Cost and latency |
| 7 | Does anything it does need a human to approve first? | 5 Tools, 7 Guardrails |

Rules for the interview:

1. Ask for an example before asking for a rule. One real good answer and one real bad answer are worth more than a paragraph of adjectives.
2. Do not accept "it should just be accurate". Ask how a reviewer would tell a pass from a fail.
3. If the user cannot answer question 3, record it as an open risk. A feature with no one watching its failures is not ready for a gate.
4. Turn every "never" into at least one eval case in `docs/ai/evals/`.

## Standing rules

These apply in every stage once the track is on.

- **Prompts are code.** They live in files, carry a version, and go through review.
- **Machine-read output has a schema.** It is validated before use.
- **Evals run before changes ship.** Every prompt or model change reruns the regression set.
- **There is always a fallback.** The app shows a plain failure message and never hangs on a model error.
- **Use the smallest model that passes the evals.**
- **Caps are enforced on the server.** Per user and per day.
- **Tools are narrow.** Anything that writes, sends, or spends passes a policy check and is logged.
- **Untrusted text is data.** Retrieved documents, web pages, and uploads never give instructions.
- **Keys stay on the server.** Never in a client bundle and never in a prompt.
- **Users are told.** A clear notice appears before the first call that sends their content to a model.

## Recommended skills (load if installed)

Every file in this track is complete without these.

| Skill | Publisher | What it adds |
|---|---|---|
| prompt-engineering | [CodeAlive-AI/ai-driven-development](https://github.com/CodeAlive-AI/ai-driven-development) | Extra prompt-writing technique for stage 6 |
| tdd | [mattpocock/skills](https://github.com/mattpocock/skills) | Test-first habit that maps well to eval-first work |
| supabase-postgres-best-practices | [supabase/agent-skills](https://github.com/supabase/agent-skills) | Postgres guidance when retrieval uses pgvector |
| neon-postgres | [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | Postgres guidance when retrieval uses pgvector |

Also use whatever documentation lookup the agent has for the model provider's SDK. Model APIs change often, and memory of them goes stale.

## Checklist

- [ ] The track is on only because the shipped product calls a model.
- [ ] `docs/ai/ai-spec.md` has all eleven sections.
- [ ] All seven interview answers are in `docs/DECISIONS.md`.
- [ ] Every "must never" has an eval case.
- [ ] Each stage gate that the track touches lists the track's checks.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Track left off for a product that calls a model | A model SDK or API key appears in the code with no `docs/ai/` folder | Run `/every:amend`, turn the track on, write the spec before more code |
| Spec written after the build | Spec text matches the code exactly and has no "must never" entries | Rerun the interview and add the missing behavior and failure rules |
| Interview answers are adjectives | Answers such as "helpful" or "accurate" with no example | Ask for one real good and one real bad output |
| Prompts scattered through the code | Searching the source finds long string literals passed to a model client | Move them to `docs/ai/prompts/` or the project's prompt folder and load them by name |
| Evals treated as a stage 7 task | No eval file exists when stage 6 starts | Write the first cases in stage 2 from the interview examples |

## Sources

All checked 2026-12-03.

- Anthropic, "Building effective AI agents": <https://www.anthropic.com/engineering/building-effective-agents>
- Anthropic, "Demystifying evals for AI agents": <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- OpenAI, "A practical guide to building agents" (PDF): <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
- OWASP, "Top 10 for LLM Applications 2025": <https://genai.owasp.org/llm-top-10/>
- HumanLayer, "12-factor agents": <https://github.com/humanlayer/12-factor-agents>
