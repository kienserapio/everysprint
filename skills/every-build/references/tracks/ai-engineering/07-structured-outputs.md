# Structured outputs

Every model response that code will read has a schema, is validated before use, and has a defined path when validation fails.

## Purpose

Model output is text. Code needs typed data. The gap between the two is where a large share of production failures occur: a missing field, a number returned as a string, an extra sentence before the JSON.

This file covers schema design, validation, retry behavior, and the choice between a provider's native structured output feature and parsing free text. The result is section 6 of `docs/ai/ai-spec.md` and the schema definitions in the codebase.

## When it applies

| Stage | Use |
|---|---|
| [3 Architecture and Systems Engineering](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md) | List which call sites return machine-read output, and sketch each schema. |
| [6 Agentic Development](../../stages/06-agentic-development.md) | Define schemas, validation, and retries. |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Test invalid, truncated, and refused responses. |

It applies to any response that is parsed, stored, routed on, or used as a tool input. Prose shown directly to a person does not need a schema.

## Decisions to make

1. Which call sites return structured data?
2. What is the schema for each, and where is it defined?
3. Native structured output, tool-call arguments, or parsing?
4. How many retries on invalid output, and what happens after?
5. Which rules cannot be expressed in the schema and need code checks?

## Three layers of correctness

Keep these apart. Each needs its own check.

| Layer | Question | Enforced by |
|---|---|---|
| Syntax | Is it parseable? | Native structured output, or a parser |
| Shape | Are the fields, types, and enums right? | Native structured output, or a schema validator |
| Meaning | Are the values true and allowed? | Code checks, business rules, and evals |

Native features can guarantee the first two in most cases. Nothing guarantees the third. A response can match the schema perfectly and still contain a date that does not exist or a total that does not add up.

## Step 1: Design the schema

1. **Define it once, in code.** Use the project's schema library, and derive both the type and the JSON Schema from the same definition. Do not hand-maintain two copies.
2. **Keep it flat and small.** Deep nesting and many optional fields reduce reliability and can exceed provider complexity limits.
3. **Name fields plainly.** `invoice_total`, not `val2`. The model reads the names.
4. **Describe each field.** Say what belongs there, the unit, and the format, with an example.
5. **Use enums for closed sets.** Compare enum values case-insensitively, and avoid values that differ only by case.
6. **Make absence explicit.** Prefer a required field that may be `null` over an optional field, so "not found" is a deliberate value.
7. **Give the model a way out.** Include a status such as `ok`, `not_found`, or `cannot_determine`. Without one, the model fills required fields with guesses.
8. **Disallow extra properties.**
9. **Use arrays of key and value pairs for open-ended maps.** Strict modes generally need every object key listed.
10. **Order fields deliberately.** Fields are generated in order. Put evidence before conclusions, so a verdict is produced after the fields that support it. Some providers emit required fields before optional ones regardless of schema order, so make order-sensitive fields required.
11. **Version the schema.** Store the version with any persisted output.

```ts
// Illustrative. Use the project's own schema library and naming.
const TicketTriage = object({
  status: enumOf(["ok", "cannot_determine"]),
  category: nullable(enumOf(["billing", "bug", "how_to", "account"])),
  urgency: nullable(enumOf(["low", "normal", "high"])),
  summary: string().describe("One sentence, at most 25 words, in the customer's language"),
  order_ids: array(string()).describe("Order IDs quoted in the ticket. Empty array if none."),
});
```

### Constraints the schema cannot hold

Native structured output features support only a subset of JSON Schema. Constraints such as numeric ranges, string lengths, and array size limits are often unsupported. Check the provider's list.

Put unsupported constraints in two places: in the field description, so the model aims for them, and in code validation, so they are enforced.

## Step 2: Choose native features or parsing

| Mechanism | What it gives | Use when |
|---|---|---|
| Native structured output with a JSON Schema | The response is constrained to the schema during generation | The provider and model support it, and the schema fits its limits. Default choice |
| Strict tool use | Tool-call arguments are constrained to the tool's input schema | The model is calling a function, and the arguments must be valid |
| JSON mode without a schema | Valid JSON, but no guarantee of shape | The provider has no schema-constrained mode. Validate fully |
| Prompt and parse | Nothing is guaranteed | The model or runtime has no structured feature, or the output mixes prose and data |

Guidance:

- **Prefer native structured output when available.** Anthropic and OpenAI both document schema-constrained modes, and OpenAI's guide recommends its schema-constrained mode over plain JSON mode wherever it is supported.
- **Use response format for answers and tools for actions.** A schema-constrained response controls what the model says. Strict tool use controls how it calls your functions. OpenAI draws the same line between the two.
- **Do not fake structured output with a tool** when a native response format exists.
- **Check feature conflicts.** Constrained output can be incompatible with other features. Anthropic documents that its JSON output mode cannot be combined with citations or with prefilled responses (checked 2026-12-03).
- **Expect a first-call delay.** A new schema may be compiled on first use, which adds latency once. Changing the schema can also invalidate the prompt cache.
- **Keep the fallback path honest.** If a fallback model lacks native support, that path uses parse and validate. Test it.

### When parsing is the only option

1. State the format exactly in the prompt and give one complete example.
2. Ask for the data inside a clear delimiter, and nothing outside it.
3. Extract the delimited block, parse it, then validate against the schema.
4. Do not repair silently with string hacks. If it does not parse, treat it as invalid and retry.

## Step 3: Validate every response

Validate even when the provider guarantees the schema. Guarantees have documented exceptions, and they cover shape only.

Order of checks:

1. **Completion status.** Did the response finish normally? A response that stopped at the token limit may be cut mid-object. A refusal may not match the schema at all.
2. **Parse.**
3. **Schema.** Types, required fields, enums, no extras.
4. **Code constraints.** Ranges, lengths, formats, cross-field rules.
5. **Reference checks.** Every ID, citation, or name the output refers to must exist in what was supplied.
6. **Safety.** Treat the validated values as untrusted input to the next system. Encode before rendering, and use parameterized queries. See [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md).

Cases that providers document as possible even with schema-constrained output (checked 2026-12-03):

| Case | Signal | Handling |
|---|---|---|
| Refusal | A refusal stop reason or refusal field | Do not parse. Show the designed refusal message |
| Truncation | The stop reason is the token limit, or status is incomplete | Raise the limit and retry once, or shorten the task |
| Enum casing drift | A value differs from the enum only in capitalization | Compare case-insensitively |
| Unsupported schema | The request is rejected | Simplify the schema |

## Step 4: Retry on invalid output

```text
attempt = 1
loop:
  response = call(model, prompt, schema)
  if refused: return failure("refused")           # do not retry
  if truncated: raise limit or shrink task; retry once
  result = validate(response)
  if result.ok: return result.value
  if attempt >= MAX_ATTEMPTS: break
  prompt = prompt + previous output + exact validation errors
  attempt += 1
escalate to stronger model once, else return failure("invalid")
```

Rules:

1. **Cap attempts.** Two or three in total.
2. **Feed back the exact error.** Include the field path and the rule that failed. "Try again" teaches nothing.
3. **Do not retry refusals** with the same input.
4. **Escalate once** to a stronger tier if the smaller model keeps failing, then stop.
5. **Fail visibly.** After the last attempt, return a typed failure the interface can show. Never pass unvalidated output downstream.
6. **Log every invalid response** with the model, prompt version, and schema version. A rising invalid rate is a signal to fix the prompt or schema.
7. **Count retries in the cost budget.** See [10-cost-latency-observability.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/10-cost-latency-observability.md).

If one field fails often, fix the cause: clarify its description, add an example, simplify the type, or split the task into two calls.

## Step 5: Stream with care

Structured responses can be streamed, but a partial object is not valid until it completes.

- Do not act on partial data. Run validation on the complete object.
- If the interface shows progress, show it from fields that are safe to display incomplete, such as a summary string.
- For chat with a structured side effect, consider two calls: one streams prose to the user, and one returns data.

## Step 6: Evolve schemas safely

1. Add fields as nullable first. Make them required after the prompt and evals are updated.
2. Never change the meaning of an existing field. Add a new one.
3. Bump the schema version, and record it with stored outputs.
4. Rerun the evals. A schema change is a prompt change.
5. Migrate or version stored data if old outputs are read by new code.

## What to record in the spec

```markdown
## 6. Outputs
| Call site | Schema (code path) | Version | Mechanism | Max attempts | On failure |
|---|---|---|---|---|---|
| classify_ticket | src/ai/schemas/ticket-triage.ts | 3 | native | 2 | route to manual queue |
```

## Checklist

- [ ] Every machine-read response has a schema defined once in code.
- [ ] Types and JSON Schema derive from the same definition.
- [ ] Each field has a description. Closed sets are enums.
- [ ] The schema includes a way to say "not found" or "cannot determine".
- [ ] Native structured output is used where supported, with limits checked.
- [ ] Completion status is checked before parsing.
- [ ] Every response is validated for shape and for code-level constraints.
- [ ] References in the output are checked against what was supplied.
- [ ] Retries are capped, include the exact error, and end in a typed failure.
- [ ] Refusal and truncation have their own handling and tests.
- [ ] Invalid responses are logged with model, prompt, and schema versions.
- [ ] The fallback model's output path is tested.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Output parsed without validation | A type cast directly follows JSON parsing | Add schema validation at the boundary |
| Guessed values in required fields | Plausible but wrong values when the source lacks the fact | Add a status field and nullable values |
| Truncated JSON | Parse errors cluster on long inputs | Check the stop reason; raise the limit or split the task |
| Refusal parsed as data | Validation errors with refusal text in logs | Check the refusal signal first |
| Infinite repair loop | Many calls for one request | Cap attempts and fail visibly |
| Schema and type drift | Runtime errors after a schema edit | Single source of truth for both |
| Schema too complex | The provider rejects the schema, or compilation is slow | Flatten, reduce optional fields, or split into two calls |
| Constraint silently ignored | Values exceed a range the schema states | Enforce the constraint in code |
| Valid shape, false content | Evals fail on correctness while validation passes | Add reference checks and correctness evals |
| Output used unsafely | Model text reaches HTML or SQL unescaped | Encode by context; parameterize queries |

## Sources

All checked 2026-12-03.

- Anthropic, "Structured outputs" (JSON outputs and strict tool use, schema limitations, invalid outputs, complexity limits, feature compatibility): <https://platform.claude.com/docs/en/build-with-claude/structured-outputs>
- OpenAI, "Structured model outputs" (structured outputs versus JSON mode, function calling versus response format, refusals, incomplete responses): <https://developers.openai.com/api/docs/guides/structured-outputs>
- Ollama, "OpenAI compatibility" (JSON mode and response format support on a local runtime): <https://docs.ollama.com/api/openai-compatibility>
- HumanLayer, "12-factor agents" (tools are structured outputs): <https://github.com/humanlayer/12-factor-agents>
- OWASP, "LLM05:2025 Improper Output Handling": <https://genai.owasp.org/llmrisk/llm052025-improper-output-handling/>
