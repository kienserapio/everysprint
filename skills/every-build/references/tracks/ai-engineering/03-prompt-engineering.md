# Prompt engineering

Write prompts that a capable newcomer could follow, keep them in versioned files, review them like code, and lay them out so the stable part can be cached.

## Purpose

A prompt is the specification the model actually executes. Vague prompts produce inconsistent output, and prompts buried in application code cannot be reviewed, tested, or rolled back.

This file gives a structure for prompts, the techniques that reliably improve them, and the file and review conventions that make them maintainable. The result is the contents of `docs/ai/prompts/`.

## When it applies

| Stage | Use |
|---|---|
| [6 Agentic Development](../../stages/06-agentic-development.md) | Write, version, and review every prompt. |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Confirm each prompt change was run against the evals. |

Before writing a prompt, three things must exist: success criteria, a way to test against them, and a first draft. Anthropic's prompt engineering overview lists the same three prerequisites. If the first two are missing, go to [08-evals.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/08-evals.md) first.

Not every failing eval is a prompt problem. Cost and latency are often fixed faster by changing the model. Missing facts are fixed by context or retrieval.

## Decisions to make

1. Where do prompt files live, and how does code load them?
2. What template syntax marks variables?
3. Who reviews prompt changes?
4. Which parts of each prompt are stable, and which change per request?
5. Does this call site let the model reason before answering?

## Prompt structure

Use these six parts. Not every prompt needs all six, but the order is deliberate.

| Part | Contents | Notes |
|---|---|---|
| Role | Who the model is acting as, in one or two sentences | Sets tone and domain focus |
| Context | Background the model needs: product, audience, why the task matters | Explain reasons, not only rules |
| Task | What to do, as steps if order matters | One job per prompt |
| Constraints | Limits, must-nevers, what to do when unsure | State the positive behavior as well as the prohibition |
| Output format | Exact shape of the answer | For machine-read output, use a schema. See [07-structured-outputs.md](07-structured-outputs.md) |
| Examples | A few input and output pairs | The strongest steer for format and tone |

Separate the parts with clear delimiters. Markdown headings or XML-style tags both work. Both Anthropic and OpenAI recommend delimiters so the model can tell instructions from data.

A skeleton:

```text
You are <role> for <product>.

<context>
<who the users are, what they are trying to do, why this output matters>
</context>

<instructions>
1. <step>
2. <step>
If <condition>, <what to do instead>.
If you do not have enough information, say so and ask for <what>.
</instructions>

<constraints>
- <limit, with the reason>
</constraints>

<output_format>
<exact shape, or a pointer to the schema>
</output_format>

<examples>
<example>
<input>...</input>
<output>...</output>
</example>
</examples>

<input>
{{user_input}}
</input>
```

### Where each part goes

| Location | Put here |
|---|---|
| System or developer message | Role, standing context, instructions, constraints, format, examples |
| User message | The request and per-request data |
| Tool results | Third-party or retrieved content. See [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md) |

For long inputs, Anthropic's guidance is to place large documents near the top and the question at the end, and to ask the model to pull out relevant quotes before answering.

## Guidance

### Be clear and direct

Anthropic's test is to imagine handing the prompt to a capable colleague who knows nothing about the project. If that person would need to ask questions, the prompt is underspecified.

- Say what you want, not only what to avoid.
- Give the reason behind a rule. A model that knows the output will be read aloud can work out many formatting rules on its own.
- Use numbered steps when order or completeness matters.
- Name the audience and the purpose of the output.
- Ask explicitly for anything beyond the minimum. Do not rely on the model to infer ambition.

| Weak | Stronger |
|---|---|
| "Summarize this." | "Summarize this support thread in three bullets for an engineer who has not read it. Lead with the unresolved problem." |
| "Be concise." | "Answer in at most 80 words. The reply appears in a narrow sidebar." |
| "Don't make things up." | "Use only the documents provided. If they do not contain the answer, reply 'Not found in the provided documents.'" |

### Find the right altitude

Anthropic's context engineering guidance describes two failure modes. One is brittle, hard-coded logic that tries to list every case. The other is vague guidance that assumes shared context. Aim between them: specific enough to steer, general enough that the model can handle cases you did not list.

When the list of special cases keeps growing, replace the list with a few well-chosen examples.

### Use few-shot examples

Examples are the most reliable way to fix format, tone, and edge-case handling.

1. Take examples from real inputs, starting with the interview answers.
2. Use a small number. Anthropic suggests three to five.
3. Make them differ from each other. Similar examples teach the model to copy surface details.
4. Include at least one hard case and one "cannot answer" case.
5. Wrap them in tags so they are not read as instructions.
6. Keep them out of the eval set. An example that is also a test case inflates the score.

### Let the model reason

For multi-step or judgment-heavy tasks, quality improves when the model works through the problem before committing to an answer.

| Option | How | Use when |
|---|---|---|
| Native reasoning | Turn on the provider's thinking or reasoning feature | The model supports it. Prefer this |
| Prompted reasoning | Ask for analysis in one tagged section and the answer in another | No native feature is available |
| Chaining | Split into separate calls: analyze, then answer | Each step needs its own check |

Rules:

- Keep reasoning separate from the answer so code can show or parse only the answer.
- Do not add a "reasoning" field to a strict schema as a workaround. Anthropic's structured outputs documentation notes that a property asking for step-by-step reasoning can trigger a refusal, and recommends a short explanation instead (checked 2026-12-03).
- Reasoning costs output tokens and time. Leave it off for simple classification and extraction unless the evals show a gain.

### Write for the model in use

Prompt habits do not transfer perfectly between models or model generations. Forceful wording that an older model needed can cause a newer one to over-apply a rule. When changing models, reread the provider's current prompting guide and rerun the evals.

## Prompts as versioned files

Rules:

1. One file per prompt, named for its call site: `classify-ticket.md`, `draft-reply.md`.
2. No prompt text in components, route handlers, or database rows. Code loads a prompt by name.
3. Variables use one template syntax across the project, for example `{{name}}`.
4. Each file carries metadata: version, call site, owner, and the eval suite that covers it.
5. Each change adds a changelog line stating what changed and the eval result.
6. The version is logged with every call, so a production output can be traced to the exact prompt.

A prompt file:

```markdown
---
id: classify-ticket
version: 4
call_site: classify_ticket
owner: support-team
evals: docs/ai/evals/classify-ticket.jsonl
last_synced: <commit>
---

# classify-ticket

## Variables
- `ticket_text` (string, untrusted user input)

## System
<the prompt text>

## Changelog
- v4: added "billing-dispute" label; eval 96% -> 97% on 60 cases.
- v3: moved examples above the input for caching.
```

Where the files live is a project decision. This kit's default is `docs/ai/prompts/`, loaded at build time. A project may instead keep them in a source folder and index them from `docs/ai/README.md`. Pick one and record it.

OpenAI's prompt guide gives the same advice in other words: keep production prompts in application code with typed inputs, review, and tests, and release changes through the normal deployment process.

## Prompt review

Treat a prompt change as a code change. The reviewer checks:

1. **Intent.** Does the change match the spec's Behavior section?
2. **Clarity.** Would a newcomer follow it without asking questions?
3. **Conflicts.** Does any instruction contradict another?
4. **Untrusted input.** Is every variable that carries user or third-party text placed in a delimited data section, never inside the instructions?
5. **Secrets.** No keys, internal URLs, or private data in the prompt. Assume the system prompt can be extracted.
6. **Evals.** Is there a before and after score on the regression set?
7. **Cache layout.** Did the change move per-request content ahead of stable content?
8. **Size.** Did the prompt grow, and is the growth justified by an eval gain?

A change with no eval result is not ready to merge.

## Prompt caching layout

Provider prompt caches work on prefixes. A request reuses cached work only for the leading portion that is identical to an earlier request. One changed token early in the prompt invalidates everything after it.

Order content from most stable to least stable:

| Order | Content | Changes |
|---|---|---|
| 1 | Tool definitions | On deploy |
| 2 | System instructions, role, constraints, format | On deploy |
| 3 | Examples | On deploy |
| 4 | Large reference documents shared by many requests | Rarely |
| 5 | Conversation history | Each turn, by appending |
| 6 | Current request, timestamps, user-specific values | Every request |

Rules:

- Never put a timestamp, request ID, or user name in the system prompt. Put it in the final message.
- Append to history. Do not rewrite earlier turns.
- Keep tool definitions and their order identical across requests.
- Confirm hits by reading the cached-token fields in the response usage. A cache that is never hit is a layout bug.

Caching behavior differs by provider. Some apply it automatically, and some need explicit markers. Minimum lengths, lifetimes, and prices vary by model. Read the provider's page. [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md) covers the cost side.

## Checklist

- [ ] Success criteria and eval cases existed before the prompt was tuned.
- [ ] Each prompt has role, context, task, constraints, and output format, with delimiters.
- [ ] Rules carry their reasons.
- [ ] Examples are real, varied, few, and not in the eval set.
- [ ] The model has a stated way to decline or say it lacks information.
- [ ] Reasoning is on only where the evals show a gain.
- [ ] Every prompt is a file with a version, owner, and changelog.
- [ ] No prompt text lives in application code.
- [ ] Untrusted variables sit in delimited data sections.
- [ ] Stable content comes first, and cache hits are confirmed in usage data.
- [ ] Each change was reviewed and has a before and after eval score.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Prompt tuned by feel | No eval score in the changelog | Write cases first, then tune |
| Rule list keeps growing | Dozens of "if X then Y" lines, behavior still inconsistent | Replace with a general principle and three to five examples |
| Conflicting instructions | Output flips between two styles | Read the prompt top to bottom for contradictions. Remove one |
| Examples copied literally | Outputs reuse phrases from the examples | Diversify the examples |
| Shouted instructions over-applied | The model refuses or over-restricts in normal cases | Use plain wording and give the reason |
| User text inside instructions | A variable appears mid-sentence in the system prompt | Move it to a tagged data block at the end |
| Cache never hits | Cached-token count is zero in usage logs | Find the changing token in the prefix and move it to the end |
| Prompt and code drift | Logged prompt version does not match the deployed file | Load prompts by name at build time and log the version |

## Sources

All checked 2026-12-03.

- Anthropic, "Prompt engineering overview" (prerequisites, when to prompt engineer): <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview>
- Anthropic, "Prompting best practices" (clarity, context, examples, XML tags, roles, long context): <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- Anthropic, "Effective context engineering for AI agents" (right altitude, minimal prompts, examples): <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- Anthropic, "Prompt caching" (prefix matching, order, verifying hits): <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
- Anthropic, "Structured outputs" (reasoning fields and refusals): <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>
- OpenAI, "Prompt engineering" (message roles, structure, versioned prompts, cache-friendly order): <https://developers.openai.com/api/docs/guides/prompt-engineering>
- OpenAI, "Prompt caching" (automatic prefix caching, static content first): <https://developers.openai.com/api/docs/guides/prompt-caching>
- HumanLayer, "12-factor agents" (own your prompts): <https://github.com/humanlayer/12-factor-agents>
