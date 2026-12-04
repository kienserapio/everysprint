# Claude Code adapter

Status: tested by the maintainers.

In Claude Code, EverySprint is a plugin named `every`, published from its own marketplace named `everysprint`. The plugin carries the skills, the slash commands, and the subagents.

## Requirements

- Claude Code installed. Confirm with `claude --version`.
- A Claude Code account or API provider that Claude Code supports.
- Git, so the marketplace can be cloned and so stage 7 can read a diff.
- Claude Code v2.1.277 or later if you want `AGENTS.md` to be read without a `CLAUDE.md` import.

## Install

1. Add the marketplace from your shell.

   ```bash
   claude plugin marketplace add kienserapio/everysprint
   ```

2. Install the plugin.

   ```bash
   claude plugin install every@everysprint
   ```

3. Start Claude Code in your project, or run `/reload-plugins` in a session that is already open.

The shell install uses user scope by default. Pass `--scope project` to enable it for everyone who works in the repository, or `--scope local` for yourself in this repository only.

You can do the same inside a session with `/plugin marketplace add kienserapio/everysprint` and `/plugin install every@everysprint`. The in-session form opens the plugin panel so you can review the plugin and choose a scope.

## Verify the install

1. Run `claude plugin list` in your shell. The plugin appears with its version, scope, and status.
2. In a session, type `/` and look for commands that start with `/every:`.
3. Run `/every:status` to confirm that the command loads.

## How to run a stage

Type the command for the stage.

```text
/every:setup
/every:discover
/every:define
/every:architect
/every:plan
/every:design
/every:build
/every:verify
/every:ship
/every:grow
```

Use `/every:run` to go through all stages in order. It pauses at each interview and each gate.

The other commands are `/every:amend`, `/every:sync`, `/every:status`, and `/every:next`.

Plugin skills are also listed under the plugin name, in the form `/every:every-define`. The short command and the skill do the same work.

## How subagents and the independent verifier work

The plugin's `agents/` folder provides the kit subagents. Claude Code lists plugin subagents under a scoped name, `every:<agent-name>`.

Each subagent runs in its own context window. It does not see your conversation history, and it returns only a summary. This is what gives the independent verifier its fresh context.

The stage skills delegate to the right subagent for you. To call one yourself, use either form:

```text
Use the every:independent-verifier subagent to review sprint 01.
```

```text
@agent-every:independent-verifier review sprint 01
```

Two limits apply to plugin subagents. Claude Code ignores their `hooks`, `mcpServers`, and `permissionMode` fields, and a subagent's `model` field accepts Claude models only.

If you want the verifier to come from a different model family, run stage 7 in another tool with the [fresh-session fallback](../README.md#the-fresh-session-fallback-for-the-verifier).

## Where rules files go

| File | Location | How Claude Code finds it |
|---|---|---|
| `CLAUDE.md` | Project root or `.claude/CLAUDE.md` | Loaded at session start from the working directory and every directory above it |
| `CLAUDE.local.md` | Project root | Loaded after `CLAUDE.md`; keep it out of version control |
| `AGENTS.md` | Project root | Read only when no `CLAUDE.md` or `CLAUDE.local.md` exists in the working directory or above it |
| `~/.claude/CLAUDE.md` | Home directory | Loaded for every project |

All discovered files are concatenated. Files closer to the working directory are read last.

An EverySprint project has both `AGENTS.md` and `CLAUDE.md`. Because a `CLAUDE.md` is present, Claude Code will not read `AGENTS.md` on its own. Make sure `CLAUDE.md` imports it:

```markdown
@AGENTS.md
```

A `CLAUDE.md` placed at the root of a plugin is not loaded as context. The kit's always-on rules therefore reach the session through your project files and through the skills.

## Model and effort selection

| What | How |
|---|---|
| Model for the session | `/model`, or `claude --model <alias-or-name>` at startup |
| Model default | The `model` key in a settings file, or the `ANTHROPIC_MODEL` environment variable |
| Planner and executor split | The `opusplan` alias uses the stronger model in plan mode and a faster one for execution |
| Reasoning effort for the session | `/effort`, or `claude --effort <level>` at startup |
| Effort default | The `effortLevel` settings key, or the `CLAUDE_CODE_EFFORT_LEVEL` environment variable |
| One deeper turn | Put the word `ultrathink` in the prompt |
| Per subagent | The `model` and `effort` fields in the subagent's frontmatter |
| Per skill | The `model` and `effort` fields in the skill's frontmatter |

Effort levels are `low`, `medium`, `high`, `xhigh`, and `max`. Which levels are available depends on the model.

See [model guidance](../../guides/MODELS.md) for which tier and effort to use at each stage.

## Update

1. Refresh the marketplace listing.

   ```bash
   claude plugin marketplace update everysprint
   ```

2. Update the plugin.

   ```bash
   claude plugin update every@everysprint
   ```

3. Run `/reload-plugins` in open sessions, or restart Claude Code.

Third-party marketplaces do not auto-update by default. You can turn auto-update on for the marketplace from the **Marketplaces** tab of `/plugin`.

## Uninstall

```bash
claude plugin uninstall every@everysprint
claude plugin marketplace remove everysprint
```

Removing the marketplace also uninstalls every plugin installed from it. Your project's `docs/` folder and `.everysprint/state.json` are not touched.

## Known limits

- Plugin commands are always namespaced. There is no `/define` without the `every:` prefix.
- `/plugin` does not run in non-interactive mode (`claude -p`). Install from the shell instead.
- Plugin subagents cannot set their own hooks, MCP servers, or permission mode.
- All subagents use Claude models, so cross-family review needs a second tool.
- Project-scope installs record the plugin in `.claude/settings.json`, but each collaborator still runs the install command once per clone.
- Skills read their bundled `references/` files from the plugin's folder, which is outside your project. The first time, Claude Code asks permission to read it; allow it. In non-interactive runs (`claude -p`), add `--add-dir` with the plugin folder or the skill falls back to its own summary. Tested 2026-12-04.

## Sources

All checked 2026-12-03.

- Install and manage plugins: <https://code.claude.com/docs/en/discover-plugins>
- Plugin commands reference: <https://code.claude.com/docs/en/plugins/cli-reference>
- Plugin manifest reference: <https://code.claude.com/docs/en/plugins-reference>
- Skills: <https://code.claude.com/docs/en/skills>
- Subagents: <https://code.claude.com/docs/en/sub-agents>
- Memory, `CLAUDE.md`, and `AGENTS.md`: <https://code.claude.com/docs/en/memory>
- Model configuration: <https://code.claude.com/docs/en/model-config>
- Permission modes and plan mode: <https://code.claude.com/docs/en/permission-modes>
- Worktrees: <https://code.claude.com/docs/en/worktrees>
- Setup: <https://code.claude.com/docs/en/setup>
