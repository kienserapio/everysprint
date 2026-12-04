# Cost, latency, and observability

Know what every model call costs and how long it takes, cap spending on the server, and keep watching quality after launch.

## Purpose

A model-backed feature has a variable cost per use, a response time users feel, and quality that can drift with no code change. None of these is visible unless it is measured.

This file covers token budgets, caching, batching, streaming, server-side caps, per-call logging, tracing, production quality monitoring, and alerting. The result is sections 9 and 10 of `docs/ai/ai-spec.md` and the AI part of `docs/08-operations/operations.md`.

## When it applies

| Stage | Use |
|---|---|
| [2 Requirements Definition](https://github.com/kienserapio/everysprint/blob/main/stages/02-requirements-definition.md) | Record the monthly budget, acceptable cost per user, and required speed. |
| [3 Architecture and Systems Engineering](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md) | Build the cost model. Set per-call budgets and targets. |
| [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Build logging, caps, streaming, and caching from the first call. |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Verify caps hold and targets are met. |
| [8 Deployment Engineering and Operations](../../stages/08-deployment-engineering-and-operations.md) | Dashboards, alerts, and review routine. Part of the stage gate. |

## Decisions to make

1. What is the monthly budget and the acceptable cost per active user?
2. What is the token budget per call site?
3. What are the latency targets, and which calls stream?
4. What are the per-user, per-day, and global caps, and what does the user see at the cap?
5. What is logged per call, where, for how long, and who can read it?
6. How is quality sampled in production, and who reviews it?
7. Which alerts exist, and who receives them?

## Step 1: Build a cost model

Do this in stage 3, before the build.

For each call site:

```text
cost per call = (uncached input tokens x input price)
              + (cached input tokens   x cached input price)
              + (output tokens         x output price)
              + (reasoning tokens      x their price, if billed)

cost per user per month = sum over call sites of
                          (cost per call x calls per user per month x (1 + retry rate))
```

1. Take current prices from the provider's pricing page. Record the link and the date.
2. Estimate tokens from real sample inputs, using the provider's token counter.
3. For agents, multiply by the expected number of steps, and remember that history is resent on each step.
4. Add embedding, reranking, grader, and guardrail classifier calls. They are easy to forget.
5. Compare the total with the answer to the interview's budget question.
6. If it does not fit, change the design now: smaller tier, less context, fewer steps, caching, or a usage limit.

| Call site | Tier | Input tokens | Output tokens | Calls per user per month | Cost per user per month |
|---|---|---|---|---|---|
| | | | | | |

Replace estimates with measured values once logging exists.

## Step 2: Set token budgets

Output tokens usually cost more than input tokens and take longer to generate, so output length is the strongest single lever on both cost and latency.

| Lever | Action |
|---|---|
| Output cap | Set a maximum output token value on every call, sized to the task |
| Output shape | Ask for the length you need. Use enums and short fields in schemas |
| Input ceiling | Enforce the per-part budgets from [04-context-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/04-context-engineering.md) |
| History | Clear old tool results; compact long sessions |
| Retrieval | Pass the number of chunks the evals justify, not more |
| Tools | Send only the tool definitions the call site needs |
| Reasoning | Enable only where evals show a gain; set its effort or budget |
| Tier | Smallest model that passes. See [02-models-and-routing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/02-models-and-routing.md) |
| Retries | Cap them. Track the retry rate as a cost multiplier |

Check the response's stop reason. An output cut off at the cap is a failure to handle, not a saving.

## Step 3: Cache

### Prompt caching

Provider prompt caches reuse the processing of an identical prompt prefix, which lowers both input cost and time to first token for repeated content.

1. Order the prompt from stable to variable: tools, system instructions, examples, shared documents, history, then the current request. See [03-prompt-engineering.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/03-prompt-engineering.md).
2. Find out whether the provider caches automatically or needs explicit markers.
3. Keep per-request values such as timestamps out of the prefix.
4. Check the provider's minimum cacheable length. Short prompts may not be cached at all.
5. Know the cache lifetime. Traffic sparser than the lifetime gets few hits.
6. Read the cached-token fields in the usage data on every response, and track the hit rate.

What the providers document (checked 2026-12-03; confirm on the linked pages before relying on any detail):

| Provider | Behavior |
|---|---|
| Anthropic | Prefix caching in the order tools, system, messages. Automatic or explicit breakpoints. Cache reads are billed at a fraction of the base input price, and cache writes at a premium. A short default lifetime with a longer option |
| OpenAI | Automatic prefix caching on supported models, with explicit breakpoints on newer ones. Cached token counts are reported in usage |

A cache write costs more than a normal input token on some providers. Caching pays off only when the prefix is reused within the lifetime.

### Response caching

For identical requests with deterministic handling, store the validated result yourself.

- Key on call site, model, prompt version, schema version, and the normalized input.
- Suitable for classification, extraction, and embeddings of unchanged text.
- Scope the key to the user or tenant whenever the input or output contains their data.
- Set an expiry, and invalidate on prompt or model change.
- Not suitable for conversational or personalized generation.

### Embedding caching

Store embeddings by content hash. Re-embed only changed chunks. See [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md).

## Step 4: Batch

Work that does not need an immediate answer can go through a provider's batch interface, which processes requests asynchronously at a lower price.

Good candidates: ingestion enrichment, bulk classification or extraction, backfills, nightly summaries, and large eval runs.

- Anthropic documents a 50 percent discount for batch requests, with most batches finishing within an hour and a 24-hour limit (checked 2026-12-03). Other providers offer similar interfaces. Check current terms.
- Batch and prompt caching can be combined on some providers.
- Design for partial failure: each request in a batch succeeds or fails on its own.
- Check the provider's data retention terms for batch jobs. They can differ from the synchronous API.

Not a candidate: anything a user is waiting for.

## Step 5: Stream for perceived speed

Total generation time is fixed by output length and model speed. Streaming does not shorten it, but it puts the first words in front of the user quickly, which is what they perceive.

Targets to record:

| Measure | Meaning |
|---|---|
| Time to first token | From request to the first visible output. Set from the interview answer |
| Total time | From request to completion |
| Tokens per second | Generation speed while streaming |

Guidance:

1. Stream any user-facing text longer than a sentence or two.
2. Show an immediate acknowledgment in the interface while waiting for the first token.
3. For agents, stream status: which step is running, in plain words.
4. Handle mid-stream failure: keep what arrived, mark it incomplete, and offer retry.
5. Let the user cancel, and cancel the upstream request so tokens stop being billed.
6. Validate structured output only when complete. See [07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md).
7. Decide how output checks work with streaming. See [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md).

Other latency levers, in rough order of effect: shorter output, smaller model, prompt caching, fewer sequential calls, parallel calls for independent steps, and less input.

## Step 6: Enforce caps on the server

Caps protect the budget from heavy use, bugs, and abuse. They are checked on the server before each call.

| Cap | Scope | At the limit |
|---|---|---|
| Per-user rate | Requests per minute | Reject with a retry time |
| Per-user daily | Tokens or cost per day | Block until reset; show the reset time |
| Per-user monthly | Tied to plan | Block or offer upgrade |
| Per-run | Tokens, cost, and steps for one agent run | Stop the run and report |
| Global daily | Whole product | Degrade or pause the feature; page the owner |
| Per-key, at the provider | Spending limit in the provider console | Hard backstop |

Procedure for each request:

1. Authenticate.
2. Read the user's usage counters.
3. Estimate the cost of this call from its input size and output cap.
4. If the estimate would exceed a cap, do not call. Return the cap response.
5. Call the model.
6. Record actual usage from the response and update the counters atomically.

Rules:

- Counters live in a shared store, so limits hold across servers.
- The client is never trusted to report usage.
- Set the global cap below the provider-side spending limit, so your own handling triggers first.
- Development, CI, and production use separate keys with separate limits.
- Test the caps: a test that exceeds each one must see the designed response.

## Step 7: Log every call

One record per model call, written by the provider interface.

| Field | Notes |
|---|---|
| Timestamp, request ID, trace ID | Join with application logs |
| User or tenant ID | Pseudonymous where possible |
| Call site | Which feature |
| Provider and model | The model that actually answered, including fallbacks |
| Prompt version and schema version | Trace output to its cause |
| Input, output, cached, and reasoning tokens | From the response usage |
| Cost | Computed from tokens and a price table with an effective date |
| Latency | Time to first token and total |
| Outcome | `ok`, `invalid`, `refused`, `truncated`, `timeout`, `rate_limited`, `capped`, `error` |
| Stop reason | As returned |
| Attempt number and fallback flag | Retry and fallback rates |
| Tool calls | Names, counts, and status |
| Guardrail results | Which checks ran and what they found |
| User feedback | Thumbs, edits, or regeneration, linked later |

Prompt and response content:

- Content is needed for debugging and quality review, and it is also the most sensitive thing you store.
- Decide in the spec whether full content is stored, sampled, or redacted.
- Apply redaction at write time, restrict access, and set a retention period.
- Honor deletion requests in logs and traces too.
- Never log secrets.

## Step 8: Trace multi-step work

A trace groups every step of one user request: model calls, retrieval, tool calls, guardrail checks, and retries, each as a span with timing.

- Give every request a trace ID, and pass it through all steps and sub-agents.
- Record, per span: type, inputs and outputs or references to them, duration, tokens, and status.
- Use the tracing system the project already has where possible. OpenTelemetry maintains semantic conventions for generative AI spans, metrics, and events in a dedicated repository. They are still evolving, so pin the version you adopt.
- Make a trace reachable from a user report: store the trace ID with the message, and show it in support tooling.

Traces answer the questions logs cannot: where the time went, which step failed, and what the model saw at that point.

## Step 9: Monitor quality in production

Evals cover what you thought to test. Production shows what users actually do.

| Signal | How to collect | What it shows |
|---|---|---|
| Explicit feedback | Thumbs, ratings, reports | Sparse and skewed to bad experiences, but concrete |
| Implicit feedback | Regenerations, edits to drafts, copy events, abandonment, escalation to a person | Broad, needs interpretation |
| Outcome rates | Invalid, refused, truncated, fallback, cap-hit | Health of the pipeline |
| Online grading | Run model graders on a sample of live outputs | Quality trend without waiting for complaints |
| Human review | A fixed sample read on a schedule | Calibrates everything else |
| Safety signals | Guardrail detections, injection attempts | Attack and misuse trends |
| Input drift | Topic, length, or language mix shifting from the eval set | When the eval set needs new cases |

Routine:

1. Name the reviewer. The interview question "who notices when it is wrong" is answered here.
2. Review a sample of traces weekly, including some flagged and some random.
3. Turn each real failure into an eval case. See [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md).
4. Compare production metrics before and after each prompt or model change.
5. Roll out changes to a share of traffic first, and compare.

## Step 10: Alert

| Alert | Example condition | First response |
|---|---|---|
| Spend rate | Daily cost above a set share of the daily budget by midday | Check for abuse or a loop; tighten caps |
| Global cap near | Above 80 percent of the daily ceiling | Degrade to a smaller tier; notify the owner |
| Single-user spike | One user far above the normal range | Inspect; throttle |
| Error rate | Provider errors or timeouts above threshold | Confirm fallback is working; check provider status |
| Latency | 95th-percentile time to first token above target | Check provider, cache hit rate, and input size |
| Invalid output rate | Above baseline after a deploy | Roll back the prompt or schema |
| Refusal rate | Sharp change | Review recent prompt or model changes |
| Cache hit rate | Sharp drop | A changing value has entered the prompt prefix |
| Quality score | Online grader pass rate below the bar | Review samples; roll back if tied to a change |
| Guardrail detections | Spike | Review for an attack; block offenders |
| Ingestion stalled | Index age above limit | Restart ingestion; check the source |

Each alert needs an owner, a threshold based on measured baselines, and a written first response in `docs/08-operations/operations.md`. An alert no one owns is noise.

Set thresholds from the first weeks of real data, then adjust. Start with spend, error rate, and latency. Add the rest as baselines appear.

## What to record in the spec

```markdown
## 9. Cost and latency
Monthly budget: <amount>. Target cost per active user: <amount>.
Per-call budgets: see table (input ceiling, output cap, tier).
Caps: per-user <rate>, <daily>, <monthly>; per-run <steps, cost>; global daily <amount>.
Latency targets: first token <ms> p95; total <s> p95.
Prices from: <provider pricing link>, checked <date>.

## 10. Observability
Logged per call: <fields>. Content: <full | sampled | redacted>. Retention: <days>.
Tracing: <system>. Dashboards: <link>.
Quality review: <who>, <how often>, <sample size>.
Alerts: <list with owners>.
```

## Checklist

- [ ] A cost model per call site exists, with a price source and date.
- [ ] Cost per user fits the budget from the interview.
- [ ] Every call sets a maximum output token value.
- [ ] Prompt caching is laid out stable-first, and the hit rate is tracked.
- [ ] Offline work uses batch processing where available.
- [ ] User-facing text streams, and time to first token meets the target.
- [ ] Per-user, per-run, and global caps are enforced on the server before the call.
- [ ] A provider-side spending limit is set as a backstop.
- [ ] Every call is logged with model, tokens, latency, cost, and outcome.
- [ ] Content logging has redaction, access control, and retention.
- [ ] Multi-step requests have a trace.
- [ ] A named person reviews production samples on a schedule.
- [ ] Alerts for spend, errors, and latency exist with owners and first responses.
- [ ] Cap behavior and alerts were tested before launch.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| No cost model | No one can state cost per user | Build the table from logged usage |
| Cost found on the invoice | The first signal is the bill | Add per-call cost logging and a spend alert |
| Caps in the client only | Direct API requests bypass the limit | Enforce on the server |
| Cap checked after the call | Usage overshoots the cap | Estimate and check before calling |
| Runaway agent | One run consumes a large share of the daily budget | Per-run step and cost limits |
| Cache never hits | Cached-token count is near zero | Move variable content out of the prefix |
| Output cap too low | Truncated outcomes rise | Size the cap to the task; handle the stop reason |
| No streaming | Users wait on a blank screen | Stream, and show an immediate acknowledgment |
| Logs lack prompt version | An output cannot be tied to a prompt | Log the version on every call |
| Sensitive data in traces | Trace viewer shows full personal records | Redact at write time; restrict access |
| Quality unmonitored | Complaints are the only signal | Add sampling review and online grading |
| Alert fatigue | Alerts are ignored | Fewer alerts, baseline-based thresholds, named owners |
| Stale price table | Computed cost differs from the invoice | Date the price table; recheck on a schedule |

## Sources

All checked 2026-12-03.

- Anthropic, "Prompt caching" (prefix order, breakpoints, pricing relative to base input, lifetime, usage fields): <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
- OpenAI, "Prompt caching" (automatic prefix caching, structure, cached token reporting): <https://developers.openai.com/api/docs/guides/prompt-caching>
- Anthropic, "Batch processing" (asynchronous processing, discount, completion window, use with caching): <https://platform.claude.com/docs/en/build-with-claude/batch-processing>
- Anthropic, "Demystifying evals for AI agents" (evals alongside production monitoring, user feedback, and human review): <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>
- OWASP, "LLM10:2025 Unbounded Consumption" (rate limits, quotas, timeouts, monitoring, graceful degradation): <https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/>
- OpenTelemetry, GenAI semantic conventions repository: <https://github.com/open-telemetry/semantic-conventions-genai>
- Groq, "Rate limits" (example of rate-limit headers and HTTP 429 behavior): <https://console.groq.com/docs/rate-limits>

No provider streaming reference was read for this file. The streaming guidance is general practice.
