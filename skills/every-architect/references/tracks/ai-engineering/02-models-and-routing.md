# Models and routing

Choose a model for each call site by the task it performs, route cheap work to cheap models, and keep the choice easy to change.

## Purpose

Model names, prices, and limits change every few months. A project that hard-codes one model into its logic has to be rewritten each time. This file teaches a method that survives those changes: describe each call by task and tier, select the model by evaluation, and hide the provider behind one interface.

The result is section 3 of `docs/ai/ai-spec.md` and an ADR for the model and provider choice.

This file covers models used by the shipped product. Models used by the coding agent that builds the product are covered in [guides/MODELS.md](https://github.com/kienserapio/everysprint/blob/main/guides/MODELS.md).

## When it applies

| Stage | Use |
|---|---|
| [3 Architecture and Systems Engineering](../../stages/03-architecture-and-systems-engineering.md) | Choose tiers, providers, routing, and fallback. Write the ADR. |
| [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Build the provider interface, routing, retries, and fallback. |
| [8 Deployment Engineering and Operations](https://github.com/kienserapio/everysprint/blob/main/stages/08-deployment-engineering-and-operations.md) | Re-evaluate when a model is released, repriced, or retired. |

## Decisions to make

1. Which call sites exist, and what task does each perform?
2. Which tier does each call site need?
3. Which provider or providers, and is any data barred from leaving the app?
4. What is the fallback for each call site?
5. Is anything run locally?
6. Who re-evaluates, and on what trigger?

## Step 1: List call sites by task

A call site is one place in the product that calls a model for one purpose. List them before choosing anything.

| Task type | What matters most | Typical tier |
|---|---|---|
| Reasoning and planning | Multi-step correctness, following long instructions | Strong |
| Coding | Correctness against tests, tool use, long context | Strong |
| Open-ended writing | Tone, coherence, instruction following | Mid to strong |
| Extraction | Schema adherence, faithfulness to the source | Small to mid |
| Classification and routing | Speed, consistency, low cost | Small |
| Summarization | Faithfulness, length control | Small to mid |
| Embedding | Retrieval recall on your data, vector size, price per token | Embedding model |
| Reranking | Ordering quality on your data, latency | Reranking model |
| Vision | Reading images, charts, and scanned documents | Multimodal, mid to strong |
| Speech to text | Word accuracy on your accents and audio quality, latency | Transcription model |
| Text to speech | Naturalness, latency to first audio | Speech model |

Embedding, reranking, and speech models are separate model families with separate pricing. They are chosen by the same method but are not interchangeable with chat models.

## Step 2: Pick a tier by evaluation

Use three tiers and assign by evidence. The names below are roles. Map them to actual model identifiers in one configuration file.

| Tier | Role | Typical call sites |
|---|---|---|
| Small | Fast and cheap | Classification, routing, extraction, input screening, short summaries |
| Mid | Balanced | Most user-facing generation, tool use with a few tools |
| Strong | Most capable, slowest, most expensive | Planning, hard reasoning, long agent runs, grading |

OpenAI's agent guide describes the selection method this track follows:

1. Build the eval set first. See [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md).
2. Run every call site on the strongest available model to set a quality baseline.
3. Swap in smaller models one call site at a time.
4. Keep the smallest model that still meets the pass bar.

This avoids two opposite mistakes: capping quality early with a model that is too small, and paying for a strong model on a task a small one passes.

Record the result per call site: tier, model identifier, eval score, median latency, and cost per call, with the date.

## Step 3: Route between tiers

Routing sends each request to the cheapest model that can handle it. Anthropic lists this as a standard workflow pattern, with easy questions going to smaller models and hard ones to more capable models.

| Method | How it works | Use when |
|---|---|---|
| Static by call site | Each call site has a fixed tier | Default. Start here |
| Rule-based | Code picks a tier from input length, user plan, or request type | The signal is visible without a model |
| Classifier | A small model labels difficulty or category, then code routes | Categories are distinct and a small model labels them reliably |
| Escalation on failure | Try the small model, validate, retry on a stronger one if validation fails | A cheap, reliable check exists, such as a schema or a test |

Rules for routing:

- Evaluate the router itself. A misroute is a quality bug.
- Count the router's cost and latency. A classifier call that saves little is not worth it.
- Log the tier chosen for every request. See [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md).

## Step 4: Design fallback

The app must never hang or crash on a model error. Decide the behavior for each failure.

| Failure | First response | If that fails |
|---|---|---|
| Rate limited (HTTP 429) | Wait as the provider's retry header states, then retry | Fall back to a second model or provider |
| Timeout or server error | Retry once with backoff | Fall back, then show the plain failure message |
| Output invalid or truncated | Retry with the error included. See [07-structured-outputs.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/07-structured-outputs.md) | Escalate one tier, then fail |
| Refusal | Do not retry blindly | Show the designed refusal message. See [09-guardrails.md](09-guardrails.md) |
| Context too long | Trim or compact. See [04-context-engineering.md](04-context-engineering.md) | Fail with a clear message |
| Budget cap reached | Do not call | Show the cap message |

Fallback rules:

- Bound every retry loop. Two or three attempts, then stop.
- Run the eval set against the fallback model too. An untested fallback is a second product with no quality bar.
- A fallback to a different provider sends user data to that provider. It must be listed in the spec's Privacy section.
- If a gateway handles fallback for you, check which model served each response and what it billed. A free model that falls back to a paid one is billed at the paid rate (OpenRouter documents this; checked 2026-12-03).

## Step 5: Build a provider-agnostic interface

Put one module between the product and every model provider. Product code calls the module by call-site name and never imports a provider SDK directly.

```ts
// Shape only. Adapt names and types to the project.
type CallSite = "classify_ticket" | "draft_reply" | "summarize_thread";

interface ModelRequest {
  site: CallSite;            // selects prompt, tier, schema, limits
  input: Record<string, unknown>;
  userId: string;            // for caps and logging
  stream?: boolean;
}

interface ModelResult<T> {
  ok: boolean;
  output?: T;                // validated against the site's schema
  failure?: "refused" | "invalid" | "timeout" | "rate_limited" | "capped";
  model: string;             // the model that actually answered
  usage: { inputTokens: number; outputTokens: number; cachedTokens: number };
  latencyMs: number;
}
```

A configuration table maps each call site to a tier, and each tier to a provider and model identifier. Changing a model is then a configuration change followed by an eval run.

What the interface owns: prompt loading, model selection, retries, fallback, schema validation, cap checks, and logging. What it must not hide: the prompt text and the raw response, which stay inspectable for debugging.

Several providers and local runtimes expose an OpenAI-compatible HTTP API, which makes a thin interface practical. Compatibility is partial. Check each provider's compatibility page for unsupported parameters before relying on one.

## Free and low-cost options

These suit prototypes, evals, and low-traffic products. Free tiers change often. The table states only what each provider's own page said on the check date and links to the page that holds current limits. Read that page before depending on any number.

| Option | What the provider's page says | Where limits are documented |
|---|---|---|
| Groq | A free plan and a paid Developer plan exist. Limits are counted per organization in requests and tokens per minute and per day. Exceeding one returns HTTP 429 with a `retry-after` header. An OpenAI-compatible endpoint is offered. | <https://console.groq.com/docs/rate-limits> |
| OpenRouter | Models with an ID ending in `:free` are free variants. Their request limits depend on whether the account has bought credits. Limits can be read from the key endpoint of the API. | <https://openrouter.ai/docs/api/reference/limits> |
| Google Gemini API | A free usage tier exists alongside paid tiers. Limits are applied per project, not per key, and current values are shown in Google AI Studio. | <https://aistudio.google.com/docs/rate-limits> |
| Ollama | Runs open models on your own machine and exposes a local API, including an OpenAI-compatible subset. No per-token charge for local use. | <https://docs.ollama.com/api/openai-compatibility> |

All rows checked 2026-12-03.

Cautions that apply to free tiers:

- **Data use.** Free tiers may use submitted content to improve the provider's products. Google's pricing page states this for its free tier and states the opposite for its paid tier (checked 2026-12-03). Do not send real user data through a tier with that term unless the spec's Privacy section and the consent notice say so.
- **No availability promise.** Free limits are low and can change without notice. Do not make a free tier the only path for production traffic.
- **Evaluate separately.** A free model variant is a different model from the one you may ship on. Rerun the evals when you switch.

## Local models

Running a model on your own hardware keeps data inside your boundary and removes per-token cost. It adds hardware cost, operations work, and usually lower quality than the strongest hosted models.

| Choose local when | Choose hosted when |
|---|---|
| Data may not leave the device or network | The task needs the strongest available model |
| The task is narrow and a small model passes the evals | Traffic is spiky or unpredictable |
| Offline use is required | No one on the team will operate model servers |
| Development and CI need a free, private model | Latency on available hardware is too high |

A common split is a local model for development, tests, and private preprocessing, and a hosted model for the user-facing calls that need more capability.

## Step 6: Re-evaluate when models change

Triggers: a new model release, a price change, a deprecation notice, a quality drop in monitoring, or a fixed calendar interval.

1. Pin exact model identifiers or dated snapshots in configuration. Avoid floating aliases in production, since behavior can shift without a change on your side.
2. When a trigger fires, add the candidate model to configuration for a test environment only.
3. Run the full eval set against the candidate and the current model.
4. Compare quality, cost per call, and latency. Read a sample of transcripts, not only scores.
5. Adjust prompts if needed. Prompts tuned for one model are not always best for another.
6. If the candidate wins, ship it behind a flag to a small share of traffic, watch the monitors, then roll out.
7. Record the change, the scores, and the date in the ADR and in section 3 of the spec.

Subscribe to each provider's deprecation notices. A retired model with no tested replacement is an outage with a known date.

## Checklist

- [ ] Every call site is listed with its task type.
- [ ] Each call site's tier was chosen by an eval run, starting from the strongest model.
- [ ] Model identifiers live in one configuration file and are pinned.
- [ ] Product code calls one interface and imports no provider SDK directly.
- [ ] Every failure type has a bounded retry and a fallback.
- [ ] The fallback model has been run through the evals.
- [ ] Every provider that can receive user data is listed in the Privacy section.
- [ ] Any free-tier use has had its data-use terms read and recorded.
- [ ] A re-evaluation trigger and owner are written down.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Strongest model used everywhere | One model identifier across all call sites, high cost per user | Run the swap-down method per call site |
| Model chosen from a public leaderboard | No eval results in the ADR | Evaluate on your own cases before deciding |
| Model identifiers scattered in code | Search finds identifiers outside configuration | Move them behind the interface |
| Unbounded retries | Cost spikes during a provider incident | Cap attempts and add backoff |
| Fallback never exercised | No test forces the primary to fail | Add a test that injects each failure type |
| Silent paid fallback from a free model | Billing shows charges for a model you did not select | List only free variants in the fallback chain, or accept and budget the cost |
| Floating alias changes behavior | Eval scores move with no code change | Pin a dated identifier |
| Free tier used for real user data | Privacy section does not name the provider's data terms | Move to a paid tier or a local model, or update consent |

## Sources

All checked 2026-12-03.

- OpenAI, "A practical guide to building agents" (baseline with the most capable model, then swap smaller): <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
- Anthropic, "Building effective AI agents" (routing pattern): <https://www.anthropic.com/engineering/building-effective-agents>
- OpenAI, "Prompt engineering" (pin model snapshots, build evals): <https://developers.openai.com/api/docs/guides/prompt-engineering>
- Groq, "Rate limits": <https://console.groq.com/docs/rate-limits>
- Groq, "OpenAI compatibility": <https://console.groq.com/docs/openai>
- OpenRouter, "Limits": <https://openrouter.ai/docs/api/reference/limits>
- OpenRouter, "Free variant": <https://openrouter.ai/docs/guides/routing/model-variants/free>
- OpenRouter, "Model fallbacks": <https://openrouter.ai/docs/guides/routing/model-fallbacks>
- Google, "Rate limits" (Gemini API): <https://aistudio.google.com/docs/rate-limits>
- Google, "Gemini Developer API pricing" (free and paid tier data use): <https://aistudio.google.com/docs/pricing>
- Ollama, documentation home: <https://docs.ollama.com/>
- Ollama, "OpenAI compatibility": <https://docs.ollama.com/api/openai-compatibility>
