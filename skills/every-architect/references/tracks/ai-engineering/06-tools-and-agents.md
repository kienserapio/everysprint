# Tools and agents

Design tools a model can use correctly, compose model calls with the simplest pattern that works, and put limits, approvals, and logs around every action.

## Purpose

A tool is a function the model may ask your code to run. An agent is a model calling tools in a loop until a task is done. Tools decide what the system can reach, so they are both the main source of capability and the main source of risk.

This file covers tool design, the standard workflow and agent patterns, orchestration, the Model Context Protocol, approvals, action logs, and loop limits. The result is section 5 of `docs/ai/ai-spec.md`.

## When it applies

| Stage | Use |
|---|---|
| [3 Architecture and Systems Engineering](../../stages/03-architecture-and-systems-engineering.md) | List tools, rate their risk, choose the pattern, and decide approvals. |
| [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Build tools, the loop, policy checks, and logging. |
| [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | Test tool selection, limits, approvals, and misuse cases. |

Read [01-framing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/01-framing.md) first. It decides whether an agent is warranted at all.

## Decisions to make

1. Which tools exist, and what may each one read or change?
2. What is each tool's risk rating?
3. Which pattern composes the calls?
4. Which actions need approval, and who approves?
5. What are the loop limits?
6. Are any tools provided through MCP servers, and are those servers trusted?
7. What is logged for each action?

## Tool design

Anthropic's guidance treats tool definitions as prompts in their own right and reports spending more effort on tools than on the main prompt when building a coding agent. Design tools for a model reader, not as a thin wrapper over an existing API.

### Keep tools narrow

- One tool does one job. A tool named `manage_orders` with a `mode` parameter is several tools hiding in one.
- Build tools around tasks, not endpoints. A `search_contacts` tool beats a `list_contacts` tool that returns everything for the model to sift.
- Combine steps that always occur together into one tool, so the model does not have to chain three calls correctly.
- Prefer specific tools over open-ended ones. OWASP advises against general tools such as shell execution or arbitrary URL fetching where a granular tool would do.
- Remove tools the call site does not need. OpenAI's guide notes that overlap and similarity cause more selection errors than the raw tool count.

### Name tools and parameters well

- Use verb-noun names that state the effect: `search_orders`, `create_refund_request`.
- Namespace related tools with a shared prefix when there are many: `billing_search_invoices`, `billing_get_invoice`.
- Use unambiguous parameter names: `user_id`, not `user`.
- Use enums for fixed choices and typed, validated inputs everywhere.

### Describe tools well

Write the description as you would brief a new team member. Include:

1. What the tool does and when to use it.
2. When not to use it, and which tool to use instead.
3. Each parameter, its format, and an example value.
4. What it returns.
5. Side effects and whether the action can be undone.
6. Limits, such as maximum results.

```json
{
  "name": "search_orders",
  "description": "Search the current customer's orders by status, date range, or text in the item name. Read-only. Use this before get_order when you do not have an order ID. Returns at most 20 orders, newest first, each with order_id, date, status, and total. To see line items, call get_order with the order_id.",
  "input_schema": {
    "type": "object",
    "properties": {
      "status": { "type": "string", "enum": ["open", "shipped", "delivered", "cancelled"] },
      "from_date": { "type": "string", "description": "ISO date, for example 2026-01-31" },
      "query": { "type": "string", "description": "Text to match in item names" }
    },
    "additionalProperties": false
  }
}
```

Note what the example leaves out: there is no `customer_id` parameter. The server takes identity from the session. The model never chooses whose data it reads.

### Return useful results

- Return fields the model can reason with: names, statuses, dates. Avoid dumps of internal identifiers and metadata.
- Include the identifiers needed for the next call.
- Keep results small. Paginate, filter, and truncate with a note. See [04-context-engineering.md](04-context-engineering.md).
- Use one consistent result shape across tools.

### Write clear errors

An error message is an instruction to the model about what to do next.

| Poor | Better |
|---|---|
| `Error 400` | `from_date must be an ISO date such as 2026-01-31. You sent "last week".` |
| A stack trace | `No order found with that ID. Use search_orders to find the right ID.` |
| `Forbidden` | `This action needs user approval. Ask the user to confirm, then call again.` |

Return errors to the model in compact form so it can recover. Do not include secrets or internal details.

### Evaluate tools

1. Write realistic tasks that need the tools, each with a checkable outcome.
2. Run them and read the transcripts.
3. Look for wrong tool choices, invalid parameters, redundant calls, and oversized results.
4. Fix the description or the tool, then rerun.
5. Keep a held-out set so improvements are not overfitted to the tasks you tuned on.

## Common patterns

Start from the "augmented model": one model with retrieval, tools, and memory as needed. Compose calls only when that is not enough.

| Pattern | How it works | Use when | Watch for |
|---|---|---|---|
| Prompt chaining | A fixed sequence of calls. Code checks the output between steps | The task splits into ordered steps | Added latency; errors carried forward without a check |
| Routing | Classify the input, then dispatch to a specialized prompt, tool set, or model | Inputs fall into distinct categories | Misroutes; evaluate the router |
| Parallelization: sectioning | Independent subtasks run at once, then code merges them | Subtasks do not depend on each other | Merge logic; rate limits |
| Parallelization: voting | The same task runs several times, and code aggregates | Higher confidence is worth the cost | Cost multiplies by the number of runs |
| Orchestrator-workers | One model plans subtasks at runtime and delegates to workers | Subtasks depend on the input and cannot be listed ahead | Thin briefs; token cost |
| Evaluator-optimizer | One call drafts, another critiques against criteria, repeat | Clear criteria, and revision measurably helps | Loops without a cap; evaluator and generator sharing blind spots |
| Autonomous agent | The model loops over tools using results as feedback until done | Steps cannot be predicted and outcomes can be verified | Cost, compounding errors, need for sandboxing and limits |

The first five are workflows: code owns the control flow. The last is an agent: the model does. Prefer workflows where the path is known.

## Orchestration

### The loop

Every agent is a loop with exit conditions:

1. Send context and tool definitions to the model.
2. If the model returns a final answer, validate it and stop.
3. If it requests tool calls, run each through the policy check.
4. Execute allowed calls, or pause for approval, and return results or errors to the model.
5. Check the limits. Stop and escalate if any is reached.
6. Repeat.

Keep the loop in your own code. It is where limits, approvals, and logging attach. The 12-factor agents project makes the same point: own the control flow, and treat a tool call as structured output that ordinary code decides how to act on.

### Single agent first

OpenAI's guide recommends getting the most from one agent before adding more. Split only when instructions have too many branches to follow, or when tools overlap enough that clearer descriptions do not fix selection.

### Multiple agents

| Shape | How it works | Fits |
|---|---|---|
| Manager | One agent calls specialist agents as tools and keeps control of the conversation | One point of contact with the user; results need synthesis |
| Handoff | Agents are peers. One transfers the whole conversation to another | Triage, where a specialist should take over fully |

Rules for either shape: each agent has a narrow job and its own small tool set, briefs are complete, and returns are size-capped.

### State

- Store run state outside the model: steps taken, pending approvals, results.
- Make a run pausable and resumable. Approvals may take hours.
- Make write tools idempotent, or pass an idempotency key, so a retry does not act twice.

### Frameworks

Frameworks speed up a first version but can hide the prompts and responses you need to debug. Anthropic suggests starting with direct API calls, and if a framework is used, understanding what it sends. Whatever the choice, the final prompt and raw response must be loggable.

## MCP as a connector standard

The Model Context Protocol (MCP) is an open standard for connecting AI applications to external systems such as data sources, tools, and workflows. A tool exposed by an MCP server can be used by any client that supports the protocol.

| Use MCP when | Use direct function tools when |
|---|---|
| A maintained server already exists for the system you need | The tool is specific to your product |
| The same tools must serve several clients or agents | Only your own backend calls it |
| Users bring their own connections | You need full control of auth, limits, and logging in one place |

Cautions:

- An MCP server is third-party code and third-party content. Its tool descriptions and results enter the model's context and can carry injected instructions. Review a server before connecting it.
- Enable only the tools needed. Every connected tool's definition consumes context.
- Apply the same risk ratings, approvals, and logs to MCP tools as to your own.
- Scope credentials per user and per server with least privilege.

## Approvals for actions that write, send, or spend

Rate every tool. OpenAI's guide suggests low, medium, and high ratings based on read versus write access, reversibility, required permissions, and financial impact.

| Rating | Examples | Control |
|---|---|---|
| Low | Read the user's own data, search public content | Run automatically, log |
| Medium | Create a draft, update a reversible record, add a note | Policy check in code, log, undo available |
| High | Send a message, spend money, delete, change permissions, act on another party | Policy check, then human approval, log |

Rules:

1. **Policy checks run in code, on the server, on every call.** Check identity, ownership, amount limits, and rate. The model's judgment is not an access control.
2. **Tools act as the user.** Use the signed-in user's permissions, not a shared service account with broad rights.
3. **Approval shows the real action.** Display the exact parameters that will run: recipient, amount, content, target. Execute exactly what was approved. If anything changes, ask again.
4. **Approvals expire** and are tied to one action.
5. **Enforce downstream too.** The system receiving the action should apply its own authorization. OWASP calls this complete mediation.
6. **Relax on evidence.** Move an action from approval to automatic only as [01-framing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/01-framing.md) describes.

## Action logs

Log every tool call, including blocked and failed ones.

| Field | Purpose |
|---|---|
| Run ID and step number | Reconstruct the sequence |
| User ID and session | Attribution |
| Tool name and validated parameters | What was attempted |
| Policy decision and rule | Why it was allowed, blocked, or sent for approval |
| Approver and time, if any | Accountability |
| Result status and a summary | What happened |
| Model and prompt version | Trace to the cause |
| Timestamp and duration | Performance and audit |

Keep the action log append-only and separate from debug logs. Redact secrets and unnecessary personal data. Give users a view of what was done on their behalf where the product allows it.

## Loop limits

Every run has hard ceilings enforced by the loop, not by the prompt.

| Limit | Guards against |
|---|---|
| Maximum steps or turns | Endless loops |
| Maximum tokens or cost per run | Runaway spend |
| Wall-clock timeout | Stuck runs |
| Maximum calls per tool | Hammering one system |
| Repeat detection | The same call with the same arguments again and again |
| Consecutive error limit | Retrying a failing call indefinitely |

When a limit is reached: stop, save the state, tell the user plainly what was and was not completed, and escalate if the spec says so. Never stop silently.

Set initial values from eval runs: look at the step and cost distribution of successful runs and set ceilings somewhat above the high end. Record them in the spec.

## Checklist

- [ ] Each tool does one job and has a verb-noun name.
- [ ] Each description states when to use it, when not to, parameters with examples, returns, and side effects.
- [ ] Inputs are validated against a schema. Identity comes from the session, not from the model.
- [ ] Results are small, readable, and carry the IDs needed next.
- [ ] Errors tell the model what to do next.
- [ ] The chosen pattern is the simplest that passes the evals.
- [ ] The loop is in project code, with state stored outside the model.
- [ ] Every tool has a risk rating in the spec.
- [ ] Write, send, and spend actions pass a server-side policy check, and high-risk ones need approval.
- [ ] Every action is logged with the fields above.
- [ ] Step, cost, time, and repeat limits are enforced in code.
- [ ] MCP servers were reviewed, and only needed tools are enabled.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Wrong tool chosen | Transcripts show the model picking a similar tool | Merge or rename overlapping tools; add "when not to use" |
| Invalid parameters | Tool error rate is high for one parameter | Add format and example to the description; use enums |
| API wrapped one-to-one | Many calls to do one user task | Build task-level tools |
| Model picks the user | A tool takes `user_id` from the model | Take identity from the session on the server |
| Approval shows a summary, runs something else | Approved text and executed parameters differ in logs | Execute the exact approved payload |
| Double execution | A retry repeats a send or charge | Idempotency keys |
| Endless loop | Runs hit provider limits or time out | Step, repeat, and cost limits in the loop |
| Agents pass thin briefs | Sub-agents redo work or miss the goal | Brief template with goal, known facts, and output format |
| Untrusted MCP server | Tool descriptions contain instructions to the model | Remove the server; review before connecting |
| No record of actions | A user disputes an action and nothing can be shown | Add the action log before launch |

## Sources

All checked 2026-12-03.

- Anthropic, "Building effective AI agents" (patterns, agent loop, frameworks, tool prompt engineering): <https://www.anthropic.com/engineering/building-effective-agents>
- Anthropic, "Writing effective tools for agents" (choosing tools, namespacing, results, errors, descriptions, evaluation): <https://www.anthropic.com/engineering/writing-tools-for-agents>
- OpenAI, "A practical guide to building agents" (tool types, single agent first, manager and handoff patterns, tool risk ratings, exit conditions): <https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf>
- HumanLayer, "12-factor agents" (own your control flow, tools as structured outputs, pause and resume, small focused agents): <https://github.com/humanlayer/12-factor-agents>
- Model Context Protocol, "What is the Model Context Protocol (MCP)?": <https://modelcontextprotocol.io/docs/getting-started/intro>
- OWASP, "LLM06:2025 Excessive Agency" (minimize functionality and permissions, user context, approval, complete mediation): <https://genai.owasp.org/llmrisk/llm062025-excessive-agency/>
