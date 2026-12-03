# Capabilities by tool

This matrix shows which agent features each supported tool has, and what EverySprint does when a feature is missing.

A cell says "yes" only when the feature was confirmed in the tool's own documentation on 2026-12-03. Only Claude Code has been tested by the maintainers. The other columns are written from documentation and are not yet tested.

## How to read the matrix

| Value | Meaning |
|---|---|
| yes | Documented and usable as described |
| partial | Documented with a limit that affects EverySprint; see the notes |
| no | Documented as absent |
| not verified | Not found in the documentation that was checked |

## Matrix

| Capability | Claude Code | Codex CLI | Gemini CLI | OpenCode | Generic `AGENTS.md` agent |
|---|---|---|---|---|---|
| Agent Skills | yes | yes | yes | yes | not verified |
| Custom slash commands | yes | partial | yes | yes | not verified |
| Subagents | yes | yes | yes | yes | not verified |
| Hooks | yes | yes | yes | partial | not verified |
| Plan mode | yes | not verified | yes | yes | not verified |
| Worktrees or parallel sessions | yes | partial | partial | not verified | not verified |
| MCP connectors | yes | yes | yes | yes | not verified |
| Rules file | yes | yes | yes | yes | yes |
| Reasoning-effort control | yes | yes | partial | yes | not verified |

Multi-agent desktop apps such as OpenBot are not in the matrix. No public documentation was found, so every cell would read "not verified". See the [multi-agent teams adapter](../adapters/openbot/README.md).

## Notes per capability

### Agent Skills

| Tool | Where skills are read from | How a skill is started |
|---|---|---|
| Claude Code | Plugin `skills/`, `.claude/skills/`, `~/.claude/skills/` | `/every:<skill>` for plugin skills, or automatically by description |
| Codex CLI | `.agents/skills/` from the working directory up to the repository root, `~/.agents/skills/`, `/etc/codex/skills` | `$<skill>`, `/skills`, or automatically by description |
| Gemini CLI | Extension `skills/`, `.gemini/skills/` or `.agents/skills/`, `~/.gemini/skills/` or `~/.agents/skills/` | Automatically by description, after you consent |
| OpenCode | `.opencode/skills/`, `.claude/skills/`, `.agents/skills/`, and the matching folders under the home directory | `@<skill-id>`, or automatically by description |

### Custom slash commands

- **Claude Code.** Plugin commands run as `/every:<command>`.
- **Codex CLI.** Partial. Custom prompts (`/prompts:<name>`) are deprecated and are read only from the local Codex home folder, so a repository cannot share them. Use `$every-<command>`.
- **Gemini CLI.** TOML command files. The name follows the file path, so `commands/every/define.toml` runs as `/every:define`.
- **OpenCode.** Markdown command files in `.opencode/commands/`. EverySprint does not ship these; the adapter shows how to add your own.

### Subagents

- **Claude Code.** Each subagent has its own context window. Plugin subagents are named `every:<agent>`.
- **Codex CLI.** Enabled by default. Custom agents are TOML files in `.codex/agents/`.
- **Gemini CLI.** Enabled by default with isolated context. Subagents cannot call other subagents. Subagents bundled in an extension are labeled a preview feature.
- **OpenCode.** Subagents run in child sessions with fresh context. Custom agents are Markdown files in `.opencode/agents/`.

### Hooks

- **Claude Code.** Plugins can ship `hooks/hooks.json`; settings files accept the same format.
- **Codex CLI.** Enabled by default. Configured in `hooks.json` or under `[hooks]` in `config.toml`.
- **Gemini CLI.** Configured in `settings.json`. Extensions can ship `hooks/hooks.json`.
- **OpenCode.** Partial. Hooks are provided through plugins. The list of events was not verified.

### Plan mode

- **Claude Code.** Shift+Tab, a `/plan` prefix, or `claude --permission-mode plan`.
- **Codex CLI.** Not verified for the CLI. `/plan` is documented for the desktop app, and the config reference has a `plan_mode_reasoning_effort` key.
- **Gemini CLI.** `/plan`, Shift+Tab, or `gemini --approval-mode=plan`. Read-only except for plan files.
- **OpenCode.** A built-in `plan` agent that explores without editing project files. Switch agents with Shift+Tab or `/agents`.

### Worktrees or parallel sessions

- **Claude Code.** `claude --worktree <name>` creates an isolated worktree. Subagents can set `isolation: worktree`.
- **Codex CLI.** Partial. Managed worktrees are documented for the desktop app. In the CLI, create worktrees with `git worktree add`.
- **Gemini CLI.** Partial. `gemini --worktree <name>` is experimental and must be enabled in settings.
- **OpenCode.** Not verified. A `worktree.directory` config key exists.

### MCP connectors

- **Claude Code.** Plugins can ship `.mcp.json`.
- **Codex CLI.** `codex mcp add`, or `[mcp_servers.<name>]` in `config.toml`.
- **Gemini CLI.** `mcpServers` in the extension manifest.
- **OpenCode.** `mcp.servers` in `opencode.json`, or `opencode mcp add`.

### Rules file

| Tool | Default file | Reads `AGENTS.md` |
|---|---|---|
| Claude Code | `CLAUDE.md` | Only when no `CLAUDE.md` exists in the working directory or above it, or through an `@AGENTS.md` import |
| Codex CLI | `AGENTS.md` | Yes |
| Gemini CLI | `GEMINI.md` | Only when `AGENTS.md` is added to `context.fileName` in settings |
| OpenCode | `AGENTS.md` | Yes; `CLAUDE.md` is a fallback in directories with no `AGENTS.md` |

### Reasoning-effort control

- **Claude Code.** `/effort`, `--effort`, the `effortLevel` setting, and an `effort` field on skills and subagents.
- **Codex CLI.** `/model`, and `model_reasoning_effort` in `config.toml` or a custom agent file.
- **Gemini CLI.** Partial. No named effort levels. A numeric `thinkingBudget` can be set under `modelConfigs` in settings.
- **OpenCode.** Model variants, written `<provider>/<model>#<variant>`. Available variants depend on the model.

## EverySprint fallbacks

Use the fallback whenever a cell is "no", "partial", or "not verified" for your tool.

| Missing capability | Fallback |
|---|---|
| Agent Skills | The agent reads `WORKFLOW.md` and the current stage file directly. Tell it which stage file to open. |
| Custom slash commands | Say the stage in plain words: "Run the EverySprint define stage". |
| Subagents | Run the verifier in a fresh session with only the sprint spec and the diff. See the [fresh-session fallback](../adapters/README.md#the-fresh-session-fallback-for-the-verifier). |
| Hooks | Run the gate checks by hand at the end of the stage: typecheck, lint, tests, and the document sync check. |
| Plan mode | Ask the agent to write the plan to a file and wait for approval before it edits anything. Stage 4 already works this way. |
| Worktrees or parallel sessions | Run one sprint task at a time on one branch, or create worktrees yourself with `git worktree add`. |
| MCP connectors | Paste the needed data into the session, or use the tool's built-in web and shell tools. |
| Rules file | Paste `WORKFLOW.md` at the start of each session. |
| Reasoning-effort control | Choose a stronger model for stages 2 to 4 and 7 instead of raising effort. See [model guidance](MODELS.md). |

## Sources

All checked 2026-12-03.

### Claude Code

- Skills: <https://code.claude.com/docs/en/skills>
- Subagents: <https://code.claude.com/docs/en/sub-agents>
- Plugin manifest reference (commands, hooks, MCP servers): <https://code.claude.com/docs/en/plugins-reference>
- Permission modes and plan mode: <https://code.claude.com/docs/en/permission-modes>
- Worktrees: <https://code.claude.com/docs/en/worktrees>
- Memory and rules files: <https://code.claude.com/docs/en/memory>
- Model configuration: <https://code.claude.com/docs/en/model-config>

### Codex CLI

- Skills: <https://learn.chatgpt.com/docs/build-skills>
- Custom prompts: <https://learn.chatgpt.com/docs/custom-prompts>
- Subagents: <https://learn.chatgpt.com/docs/agent-configuration/subagents>
- Hooks: <https://learn.chatgpt.com/docs/hooks>
- Slash commands: <https://learn.chatgpt.com/docs/reference/slash-commands>
- Git worktrees: <https://learn.chatgpt.com/docs/environments/git-worktrees>
- MCP: <https://learn.chatgpt.com/docs/extend/mcp>
- `AGENTS.md`: <https://learn.chatgpt.com/docs/agent-configuration/agents-md>
- Config reference: <https://learn.chatgpt.com/docs/config-file/config-reference>

### Gemini CLI

- Skills: <https://geminicli.com/docs/cli/skills/>
- Custom commands: <https://geminicli.com/docs/cli/custom-commands/>
- Extension reference: <https://geminicli.com/docs/extensions/reference/>
- Subagents: <https://geminicli.com/docs/core/subagents/>
- Hooks: <https://geminicli.com/docs/hooks/>
- Plan mode: <https://geminicli.com/docs/cli/plan-mode/>
- Git worktrees: <https://geminicli.com/docs/cli/git-worktrees/>
- `GEMINI.md`: <https://geminicli.com/docs/cli/gemini-md/>
- Advanced model configuration: <https://geminicli.com/docs/cli/generation-settings/>

### OpenCode

- Skills: <https://opencode.ai/docs/skills/>
- Commands: <https://opencode.ai/docs/commands/>
- Agents: <https://opencode.ai/docs/agents/>
- Plugins: <https://opencode.ai/docs/plugins/>
- Config: <https://opencode.ai/docs/config/>
- MCP servers: <https://opencode.ai/docs/mcp-servers/>
- Rules: <https://opencode.ai/docs/rules/>
- Models: <https://opencode.ai/docs/models/>
- Terminal interface: <https://opencode.ai/docs/tui/>
