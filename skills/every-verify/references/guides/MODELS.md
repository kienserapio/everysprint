# Model and effort guidance

This guide says which model tier and reasoning effort to use at each EverySprint stage. It is provider-neutral: it names tiers, not model versions, because versions date quickly.

## Terms

| Term | Meaning |
|---|---|
| Strongest reasoning model | The most capable model your provider offers for planning and analysis |
| Strong coding model | A capable model that is fast and affordable enough to run for a whole sprint |
| Small fast model | The cheapest tier, suited to mechanical work |
| Model family | Models from one provider that share training; two tiers from one provider are the same family |
| Reasoning effort | A setting that controls how much the model thinks before it answers |

## Recommendation per stage

| Stage | Model tier | Effort | Why |
|---|---|---|---|
| 1 Discovery | A model with web search | Medium | Claims need live sources |
| 2 Requirements Definition | Strongest reasoning model | High | Scope errors are the most expensive to fix later |
| 3 Architecture and Systems Engineering | Strongest reasoning model | High | Each choice constrains every later stage |
| 4 Implementation Planning | Strongest reasoning model | High | Task quality decides how well cheaper models can build |
| 5 Design Engineering | Strong model, with vision when references are images | Medium to high | The model must read screenshots and mockups |
| 6 Agentic Development | Strong coding model; small fast model for mechanical tasks | Medium to high | Most tokens are spent here |
| 7 Independent Verification and Validation | Strong model from a different family than the builder | High | A different family makes different mistakes |
| 8 Deployment Engineering and Operations | Strong coding model | Medium | Follows a written runbook; mistakes are visible quickly |
| 9 Growth Engineering | A model with web search | Medium | Audits and research need live data |

Mechanical tasks in stage 6 are renames, formatting, boilerplate, and other changes with one obvious correct result.

## The reasoning behind it

### Judgment compounds early

A wrong requirement becomes a wrong architecture, then a wrong plan, then wrong code. A mistake in stage 2 costs every later stage.

Stages 2 to 4 produce few tokens compared with stage 6. Using the strongest model at high effort there adds little cost and removes the most risk.

### Independence in review

A model that reviews its own work tends to accept its own assumptions. A reviewer from the same family shares many of the same blind spots.

Stage 7 therefore asks for three kinds of separation:

1. **Fresh context.** The verifier does not see the build session.
2. **Narrow input.** It reads only the spec and the diff.
3. **Different family.** It comes from another provider's models where possible.

If you have access to one family only, keep the first two. They matter most.

### Cost control

Stage 6 uses the most tokens. That is where a cheaper tier saves the most.

A cheaper model performs well when the task is small, has clear acceptance checks, and fits one agent. Stage 4 exists to produce tasks like that.

## Split work between a planner and executors

Use an expensive planner to decide, and cheaper executors to carry out.

1. **Plan with the strongest model.** It writes the sprint file with tasks, acceptance checks, and file boundaries.
2. **Size each task for one agent.** A task should need no decision that the plan has not already made.
3. **Hand tasks to executors.** Use the strong coding model for real logic and the small fast model for mechanical tasks.
4. **Send questions back up.** An executor that meets an unplanned decision stops and asks. It does not guess.
5. **Review at the planner tier.** The planner reads the sprint log and decides whether the sprint is ready for stage 7.

| Task | Tier |
|---|---|
| Choosing between two designs | Strongest reasoning model |
| Implementing a planned feature with tests | Strong coding model |
| Debugging a failure with an unknown cause | Strong coding model, high effort |
| Renaming a symbol across files | Small fast model |
| Applying a formatter or fixing lint | Small fast model |
| Generating boilerplate from a template | Small fast model |

## When to raise effort

Raise effort for one task, then return to the default. Raise it when:

- The same fix has failed twice.
- The bug has no obvious cause after reading the error.
- The change touches security, money, data migration, or concurrency.
- The task spans several modules with shared state.
- A gate has failed and the reason is unclear.

Lower effort when the task is mechanical. High effort on a rename wastes time and tokens.

If raising effort does not help, move up a model tier instead of raising effort again.

## Context-window hygiene

A full context window lowers answer quality and raises cost. Keep it small.

- **Start a fresh session for each stage.** State is in `.everysprint/state.json` and the documents in `docs/`, so nothing is lost.
- **Load only the current stage file.** Full mode is `WORKFLOW.md` plus one stage file, plus track files when a track is on.
- **Use lite mode for small work.** Lite mode loads `WORKFLOW.md` only.
- **Hand off through files.** Write decisions to `docs/DECISIONS.md` instead of relying on chat history.
- **Start a fresh session for each sprint task** when tasks are independent.
- **Send noisy work to a subagent.** Searches and log reading stay out of the main context; only the summary returns.
- **Never reuse the build session for verification.**

## How to apply it in each tool

Only settings confirmed in each tool's documentation on 2026-12-03 are listed.

### Claude Code

| Goal | Setting |
|---|---|
| Change model | `/model`, or `claude --model <alias-or-name>` |
| Change effort | `/effort`, or `claude --effort <level>` |
| Stronger planning, faster execution | The `opusplan` model alias |
| One deeper turn | Put `ultrathink` in the prompt |
| Pin a subagent's tier | `model` and `effort` in the subagent's frontmatter |
| Pin a skill's tier | `model` and `effort` in the skill's frontmatter |

Effort levels are `low`, `medium`, `high`, `xhigh`, and `max`, depending on the model. Subagents accept Claude models only, so a different-family verifier needs a second tool.

Source: <https://code.claude.com/docs/en/model-config> and <https://code.claude.com/docs/en/sub-agents>.

### Codex CLI

| Goal | Setting |
|---|---|
| Change model and effort | `/model` |
| Model at startup | `codex --model <model>` |
| Defaults | `model` and `model_reasoning_effort` in `~/.codex/config.toml` |
| Named setups per stage | A profile file selected with `codex --profile <profile-name>` |
| Pin a custom agent's tier | `model` and `model_reasoning_effort` in the agent's TOML file |
| Web search for stages 1 and 9 | `codex --search` |

Source: <https://learn.chatgpt.com/docs/config-file/config-reference> and <https://learn.chatgpt.com/docs/developer-commands?surface=cli>.

### Gemini CLI

| Goal | Setting |
|---|---|
| Change model | `/model`, or `gemini --model <model>` |
| Stronger planning, faster execution | Plan mode with an Auto model: a Pro model plans, a Flash model implements |
| Pin a subagent's model | `model` in the subagent's frontmatter |
| Thinking budget | `thinkingConfig.thinkingBudget` under `modelConfigs` in settings |

`/model` does not change the model used by subagents. Gemini CLI documents no named effort levels.

Source: <https://geminicli.com/docs/cli/model/>, <https://geminicli.com/docs/cli/plan-mode/>, and <https://geminicli.com/docs/cli/generation-settings/>.

### OpenCode

| Goal | Setting |
|---|---|
| Change model | `/models` |
| Model for one run | `opencode run --model <provider>/<model> "<prompt>"` |
| Default model | `model` in `opencode.json` |
| Change effort | A model variant: `<provider>/<model>#<variant>` |
| Pin an agent's tier | `model` in the agent's frontmatter, with an optional `#variant` |
| Plan without editing | The built-in `plan` agent |

OpenCode can connect to more than one provider, so the verifier agent can be given a model from a different family in the same tool.

Source: <https://opencode.ai/docs/models/> and <https://opencode.ai/docs/agents/>.

### Multi-agent teams

Set the provider and model on each role agent. Put the verifier on a different family than the developers. See the [multi-agent teams adapter](https://github.com/kienserapio/everysprint/blob/main/adapters/openbot/README.md).

### Other agents

Not verified; see your agent's documentation. The stage table above still applies.

## Tier examples

Examples as of 2026-12-03. These are illustrations of how each tool names its tiers, not recommendations. Check the linked page for current names.

| Tool | Strongest reasoning | Everyday coding | Small and fast | Source |
|---|---|---|---|---|
| Claude Code | `opus` alias | `sonnet` alias | `haiku` alias | <https://code.claude.com/docs/en/model-config> |
| Gemini CLI | Pro models | Auto | Flash and Flash-Lite models | <https://geminicli.com/docs/cli/model/> |
| Codex CLI | See the model selection page | See the model selection page | See the model selection page | <https://learn.chatgpt.com/docs/model-selection> |

## Related

- [Capabilities by tool](https://github.com/kienserapio/everysprint/blob/main/guides/CAPABILITIES.md)
- [Adapters](https://github.com/kienserapio/everysprint/blob/main/adapters/README.md)
- [Workflow](../WORKFLOW.md)
