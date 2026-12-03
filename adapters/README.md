# Adapters

EverySprint is an open-source agent kit of skills, commands, and subagents that takes a project from idea to growth in nine gated stages.

The kit's logic lives in 15 portable Agent Skills under `skills/every-<command>/`. An adapter explains how one tool installs those skills, how you start a stage there, and what to do when the tool lacks a feature.

## Supported tools

| Tool | Install | How you run a stage | Tested |
|---|---|---|---|
| [Claude Code](claude-code/README.md) | `claude plugin marketplace add kienserapio/everysprint` then `claude plugin install every@everysprint` | Slash command: `/every:define` | Tested by the maintainers |
| [Codex CLI](codex/README.md) | `npx skills add kienserapio/everysprint -a codex` | Skill mention: `$every-define` | Written from the tool's documentation; not yet tested |
| [Gemini CLI](gemini-cli/README.md) | `gemini extensions install https://github.com/kienserapio/everysprint` | Extension slash command: `/every:define` (see the naming rule in the adapter) | Written from the tool's documentation; not yet tested |
| [OpenCode](opencode/README.md) | `npx skills add kienserapio/everysprint -a opencode` | Skill mention: `@every-define` | Written from the tool's documentation; not yet tested |
| [OpenBot and similar multi-agent teams](openbot/README.md) | Copy `WORKFLOW.md` into each agent workspace and run the build task | Send the stage to the role agent that owns it | Tool-neutral guide, not based on product documentation; not yet tested |
| [Generic `AGENTS.md` agents](generic/README.md) | `npx skills add kienserapio/everysprint -a <agent>` | Plain request: "Run the EverySprint define stage" | Written from the tool's documentation; not yet tested |

The OpenBot adapter is tool-neutral. No public OpenBot documentation was found on 2026-12-03, so it describes a general multi-agent team setup and makes no claims about that product.

## What is the same everywhere

- **State.** Progress is stored in your project at `.everysprint/state.json`.
- **Outputs.** Stage documents are written to `docs/`, one numbered folder per stage.
- **Gates.** A stage ends only when its gate passes. Stages 2, 3, and 5 also pause for an interview.
- **Independent verifier.** Stage 7 is reviewed by a separate agent with fresh context. It reports and never fixes.

## What differs by tool

| Concern | Where to look |
|---|---|
| Feature support and fallbacks | [Capabilities matrix](../guides/CAPABILITIES.md) |
| Model tier and reasoning effort per stage | [Model guidance](../guides/MODELS.md) |
| Always-on rules | [`WORKFLOW.md`](../WORKFLOW.md) and [`AGENTS.md`](../AGENTS.md) |

## The commands

Every adapter exposes the same 15 commands. Only the invocation form changes.

| Command | Skill | Purpose |
|---|---|---|
| `run` | `every-run` | All stages in order, pausing at interviews and gates |
| `setup` | `every-setup` | Prepare a project for the kit |
| `discover` | `every-discover` | Stage 1: Discovery |
| `define` | `every-define` | Stage 2: Requirements Definition |
| `architect` | `every-architect` | Stage 3: Architecture and Systems Engineering |
| `plan` | `every-plan` | Stage 4: Implementation Planning |
| `design` | `every-design` | Stage 5: Design Engineering |
| `build` | `every-build` | Stage 6: Agentic Development |
| `verify` | `every-verify` | Stage 7: Independent Verification and Validation |
| `ship` | `every-ship` | Stage 8: Deployment Engineering and Operations |
| `grow` | `every-grow` | Stage 9: Growth Engineering |
| `amend` | `every-amend` | Change an approved document |
| `sync` | `every-sync` | Bring documents back in line with what was built |
| `status` | `every-status` | Show the current stage and gate results |
| `next` | `every-next` | Move to the next stage |

## The fresh-session fallback for the verifier

Use this whenever a tool has no subagents, or when you want a reviewer from a different model family.

1. Finish the sprint and commit the work.
2. Save the diff to a file, for example with `git diff <base-branch>...HEAD > sprint.diff`.
3. Open a new session in the tool of your choice. Do not resume the build session.
4. Give it only two inputs: the sprint spec in `docs/04-planning/sprints/` and the diff.
5. Ask it to run the EverySprint verify stage, report findings by severity, and change nothing.
6. Save the report under `docs/07-verification/`.

## Adding an adapter

1. Create `adapters/<tool>/README.md` with the same sections as the existing adapters.
2. Verify every command, path, and flag against the tool's own documentation.
3. List the pages you used under "Sources" with the date you checked them.
4. Add a row to the table above and a column to the [capabilities matrix](../guides/CAPABILITIES.md).
5. Mark the adapter "not yet tested" until someone has run all nine stages with it.

## Sources

All checked 2026-12-03.

- Claude Code plugin install: <https://code.claude.com/docs/en/discover-plugins>
- Codex skills: <https://learn.chatgpt.com/docs/build-skills>
- Gemini CLI extensions: <https://geminicli.com/docs/extensions/reference/>
- OpenCode skills: <https://opencode.ai/docs/skills/>
- The `skills` CLI: <https://github.com/vercel-labs/skills>
