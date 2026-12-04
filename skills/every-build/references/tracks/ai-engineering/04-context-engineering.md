# Context engineering

Treat the model's context window as a limited budget, and decide deliberately what enters it, when, and what is removed.

## Purpose

Context is everything the model sees on a call: system prompt, tool definitions, examples, retrieved documents, tool results, and message history. Prompt engineering covers the instructions. Context engineering covers the whole set, and for agents it is repeated on every turn.

Anthropic describes the aim as finding the smallest set of high-signal tokens that makes the desired outcome most likely. This file gives a method for doing that. The result is section 4 of `docs/ai/ai-spec.md`.

## When it applies

| Stage | Use |
|---|---|
| [3 Architecture and Systems Engineering](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md) | Decide what each call site receives, where it comes from, and the size budget. |
| [6 Agentic Development](../../stages/06-agentic-development.md) | Build context assembly, trimming, compaction, and memory. |
| [8 Deployment Engineering and Operations](https://github.com/kienserapio/everysprint/blob/main/stages/08-deployment-engineering-and-operations.md) | Watch context size and its effect on cost and quality. |

Single-call features need only the budgeting and assembly parts. Multi-turn chat and agents need all of it.

## Decisions to make

1. What does each call site need to see, and what is left out?
2. Which context is loaded up front, and which is fetched on demand?
3. What is the token budget per call, split by part?
4. What happens when a conversation or run approaches the limit?
5. Does anything persist between sessions, and where is it stored?
6. Is any work isolated in a sub-agent?
7. How large may a tool result be?

## Why context is a budget

A larger context window is not a reason to fill it. Anthropic's guidance describes "context rot": as the token count grows, the model's ability to recall and use any one piece of information declines. The decline is gradual, not a cliff, and it affects long-range reasoning and retrieval precision first.

Three costs rise with every token added:

| Cost | Effect |
|---|---|
| Attention | Relevant facts compete with irrelevant ones |
| Money | Input tokens are billed on every call, and history is resent each turn |
| Time | Longer inputs take longer to process |

So every item in context needs a reason to be there.

## Step 1: Inventory and budget

For each call site, list what goes in and set a ceiling for each part.

| Part | Source | Stable or per request | Budget (tokens) |
|---|---|---|---|
| System prompt | Prompt file | Stable | |
| Tool definitions | Code | Stable | |
| Examples | Prompt file | Stable | |
| Reference material | Files or retrieval | Varies | |
| Conversation history | Session store | Grows | |
| Tool results | Tools | Per turn | |
| Current input | User | Per request | |
| Reserved for output | | | |

Rules:

1. Set the total well under the model's window. Leave room for the output and for reasoning tokens if enabled.
2. Measure with the provider's token counting method, not character counts.
3. Enforce each ceiling in code. Truncate or summarize before the call, not after an error.
4. Write the table into the spec's Context section.

## Step 2: Decide what goes in and what stays out

Put in:

- Instructions and constraints the task needs.
- The specific facts needed for this request.
- A few varied examples.
- Identifiers the model will need for follow-up tool calls.
- State that the model cannot infer, such as the current date or the user's plan.

Leave out:

- Whole documents when a section is enough.
- Raw records with fields the model does not use. Return names and summaries, not internal IDs and metadata dumps.
- Tool definitions the call site never needs. Overlapping tools make selection worse.
- Old tool results that have already been used.
- Duplicated content, such as the same document retrieved twice.
- Secrets, keys, and personal data the task does not require. See [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md).

A useful test from Anthropic's guidance on tools: if a human engineer could not say with confidence which tool applies in a given situation, the model will not do better. The same test applies to any ambiguous piece of context.

## Step 3: Choose preloading or just-in-time retrieval

| Approach | How it works | Strength | Weakness |
|---|---|---|---|
| Preload | Code gathers context before the call, often by search, and places it in the prompt | One call, fast, predictable | May include irrelevant material or miss what is needed |
| Just-in-time | The model holds lightweight references (paths, IDs, queries, links) and loads content through tools as needed | Loads only what proves relevant; scales to large sources | More turns, slower, depends on good tools |
| Hybrid | Preload a small, always-needed core. Fetch the rest on demand | Balance of speed and coverage | Two mechanisms to maintain |

Guidance for choosing:

1. For a single-call feature, preload. Use retrieval if the source is too large to include whole. See [05-retrieval.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/05-retrieval.md).
2. For an agent, start hybrid: a short standing brief up front, tools for everything else.
3. Give just-in-time tools good metadata. File names, folder structure, sizes, and dates help a model decide what to open without opening it.
4. Support progressive disclosure: list or search first, then read a specific item, then read a specific range.

Anthropic notes that runtime exploration is slower than preloaded retrieval and needs well-designed tools, or the agent spends its budget on dead ends.

## Step 4: Control tool result size

Tool results are the most common cause of context overflow in agents. Set limits at the tool, not in the prompt.

| Control | What it does |
|---|---|
| Pagination | Return one page with a cursor for the next |
| Filtering | Accept parameters that narrow the result before it is returned |
| Range selection | Return lines or records N to M of a large item |
| Truncation with guidance | Cut the result at a ceiling and say how to get the rest more precisely |
| Concise and detailed modes | A parameter that lets the caller choose a short or full response |
| Field selection | Return only fields the model can use |

Set a hard ceiling per tool result and enforce it in the tool wrapper. When truncating, tell the model that the result was cut and suggest a narrower query. A silent cut looks like complete data.

[06-tools-and-agents.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/06-tools-and-agents.md) covers the rest of tool design.

## Step 5: Manage long conversations and runs

When history approaches the budget, use these in order, lightest first.

### Clear old tool results

Once a tool result has been used, the raw output is rarely needed again. Replace old results with a short placeholder that names the tool and says the output was removed. This is the cheapest form of compaction and loses the least.

### Trim history

Keep the system prompt and the most recent turns. Drop or summarize the middle. A sliding window is simple, but it forgets early decisions, so pair it with notes or a summary.

### Compact

Summarize the conversation so far and start a fresh context with the summary.

1. Trigger compaction at a set fraction of the budget, not at the limit.
2. Use a dedicated compaction prompt stored with the other prompts.
3. Tell it what to preserve: goals, decisions and their reasons, open problems, constraints, and identifiers needed later.
4. Tell it what to drop: redundant tool output, superseded attempts, pleasantries.
5. After compaction, reload the few items that are in active use, such as the files being edited.
6. Tune it as Anthropic suggests: first make sure nothing important is lost on real long transcripts, then cut what is unnecessary.
7. Add compaction cases to the evals: after compaction, can the model still answer questions about earlier decisions?

Compaction changes the start of the context, so it resets the prompt cache for that conversation. That is an expected cost.

## Step 6: Add structured notes and memory

Notes let an agent keep state outside the context window and read it back when needed.

| Kind | Scope | Example | Stored in |
|---|---|---|---|
| Working notes | One task or run | A to-do list, decisions made, what was tried | A scratch file or a run record |
| Session memory | One conversation | Running summary, user's stated goal | Session store |
| Long-term memory | Across sessions | User preferences, project facts | Database, keyed by user |

Rules:

1. Give notes a fixed structure, such as goal, done, next, decisions, open questions. Free-form notes drift.
2. Have the agent update notes at milestones, not on every turn.
3. Read notes back at the start of a session and after each compaction.
4. Treat long-term memory as user data. Scope every read and write to the owning user, give the user a way to view and delete it, and list it in the spec's Privacy section.
5. Treat stored memory as untrusted when it was derived from third-party content. A poisoned note is a persistent injection. See [09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md).
6. Store facts and decisions, not instructions. A memory that says "always do X" should be traceable to something the user said.

## Step 7: Isolate work in sub-agents

A sub-agent runs a focused task in its own clean context and returns a short result. The lead agent sees only the result, not the exploration.

Use a sub-agent when:

- The subtask needs to read far more than the final answer contains, such as searching many files.
- Subtasks are independent and can run in parallel.
- The subtask needs a different tool set or model tier.

Do not use one when the subtask needs most of the lead's context, or when steps are tightly coupled. Passing everything across defeats the purpose.

Rules:

1. Brief the sub-agent completely. It knows only what the brief says: the goal, what is already known, what to return, and in what format.
2. Cap the size of what comes back. Anthropic describes sub-agents that explore with tens of thousands of tokens and return a condensed summary of roughly one to two thousand.
3. Ask for evidence with conclusions: sources, file paths, or quotes the lead can check.
4. Count the total tokens. Sub-agents reduce the lead's context but increase overall spend.

Which technique fits which problem:

| Situation | Technique |
|---|---|
| Long back-and-forth conversation | Compaction |
| Long task with clear milestones | Structured notes |
| Broad research or search with parallel parts | Sub-agents |

## Checklist

- [ ] Each call site has a context inventory and a token budget in the spec.
- [ ] Budgets are enforced in code before the call.
- [ ] Nothing is in context without a reason.
- [ ] The preload, just-in-time, or hybrid choice is recorded.
- [ ] Every tool has a result-size ceiling and says when it truncates.
- [ ] Old tool results are cleared or summarized.
- [ ] Compaction has its own prompt, a trigger threshold, and eval cases.
- [ ] Notes have a fixed structure and are reread after compaction.
- [ ] Long-term memory is scoped per user, deletable, and listed under Privacy.
- [ ] Sub-agent briefs are complete, and their returns are size-capped.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Context stuffing | Input tokens per call are high and flat regardless of the question | Retrieve or fetch on demand |
| Quality falls late in a session | Evals pass on short transcripts and fail on long ones | Add result clearing and compaction; test long transcripts |
| One tool result fills the window | A context-length error follows a tool call | Add pagination and a hard ceiling in the tool wrapper |
| Compaction loses a decision | The agent redoes or contradicts earlier work | Add the lost category to the compaction prompt and an eval case |
| Agent forgets after a reset | Work restarts from zero in a new session | Add structured notes, read at session start |
| Memory leaks between users | One user's facts appear for another | Key memory by user and enforce it in the query, not the prompt |
| Sub-agent returns everything | The lead's context grows as fast as before | Specify the return format and a size cap in the brief |
| Thin sub-agent brief | The sub-agent solves a different problem | Include goal, known facts, and expected output in the brief |

## Sources

All checked 2026-12-03.

- Anthropic, "Effective context engineering for AI agents" (context rot, smallest high-signal set, just-in-time retrieval, compaction, note-taking, sub-agents): <https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents>
- Anthropic, "Writing effective tools for agents" (pagination, truncation, concise and detailed responses, meaningful fields): <https://www.anthropic.com/engineering/writing-tools-for-agents>
- Anthropic, "Prompt caching" (prefix invalidation): <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
- HumanLayer, "12-factor agents" (own your context window, compact errors into context): <https://github.com/humanlayer/12-factor-agents>
