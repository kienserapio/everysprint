# OpenCode adapter

Status: written from the tool's documentation; not yet tested.

In OpenCode, EverySprint runs as Agent Skills. OpenCode reads skills from `.agents/skills/` and reads always-on rules from `AGENTS.md`.

This adapter follows the current OpenCode documentation at `opencode.ai/docs`. Older major versions use a different config format and are not covered.

## Requirements

- OpenCode installed. One documented install command:

  ```bash
  curl -fsSL https://opencode.ai/v2/install | bash
  ```

- A connected model provider. Run `/connect` in OpenCode to add one.
- Node.js 22.20 or later, which the `skills` CLI requires.
- Git, so stage 7 can read a diff.

## Install

1. Open a terminal in your project.
2. Install the skills for OpenCode.

   ```bash
   npx skills add kienserapio/everysprint -a opencode
   ```

3. Start a new OpenCode session.

By default the skills are installed into the project at `.agents/skills/`. Add `-g` to install them for your user at `~/.config/opencode/skills/`. OpenCode reads both locations.

OpenCode also reads `.claude/skills/` and `~/.claude/skills/` for compatibility. If you already installed the skills there, OpenCode finds them without a second install.

## Verify the install

1. Run `npx skills list -a opencode` in your shell. All 15 `every-*` skills appear.
2. Start `opencode` in the project.
3. Ask "Which EverySprint skills can you load?" The agent lists the `every-*` skills by ID.

A skill's ID comes from its folder name, so `.agents/skills/every-define/SKILL.md` has the ID `every-define`.

## How to run a stage

Mention the skill ID with an `@` prefix in your prompt.

```text
@every-setup
@every-discover
@every-define
@every-architect
@every-plan
@every-design
@every-build
@every-verify
@every-ship
@every-grow
```

Use `@every-run` to go through all stages in order. The other skills are `@every-amend`, `@every-sync`, `@every-status`, and `@every-next`.

You can also ask in plain words, for example "Run the EverySprint define stage". The agent loads a skill when the request matches its description.

### Optional slash commands

EverySprint does not ship OpenCode command files. You can add your own. Create `.opencode/commands/every/define.md` in your project:

```markdown
---
description: Run the EverySprint define stage
---

Load the every-define skill and follow it. $ARGUMENTS
```

Nested folders become part of the name, so this file runs as `/every/define`. Repeat for the stages you use most.

## How subagents and the independent verifier work

OpenCode supports subagents. A subagent runs with fresh context in its own child session, and the parent receives a report when it finishes.

The built-in subagents are `general` and `explore`. The kit's `agents/` files are not installed by `npx skills add`, so define the verifier yourself.

### Option A: a custom OpenCode subagent

Create `.opencode/agents/independent-verifier.md` in your project.

```markdown
---
description: Reviews a finished sprint against its spec and reports findings. Never edits files.
mode: subagent
model: <provider>/<model>#<variant>
permissions:
  - action: edit
    resource: "*"
    effect: deny
---

You are an independent reviewer with no knowledge of how the work was built.
Read the sprint spec and the diff. Check every acceptance check in the spec.
Report findings by severity with file and line references.
Do not edit, fix, or commit anything.
```

Replace `<provider>/<model>#<variant>` with a model from a different family than the one that built the sprint. Remove the `model` line to use the session model.

Then ask the main agent to delegate: "Use the independent-verifier subagent to review sprint 01."

How to address a subagent directly with an `@` mention: Not verified; see <https://opencode.ai/docs/agents/>.

### Option B: a fresh session

Follow the [fresh-session fallback](../README.md#the-fresh-session-fallback-for-the-verifier). Start a new session with `/new`, or run `opencode run --model <provider>/<model> "<prompt>"`, and give it only the spec and the diff.

## Where rules files go

| Scope | File | Notes |
|---|---|---|
| Global | `~/.config/opencode/AGENTS.md` | Loaded for every session |
| Project | `AGENTS.md` in the workspace and its parent directories | Nested files load as the agent works in their area |
| Fallback | `CLAUDE.md` | Read in a directory that has no `AGENTS.md`; `AGENTS.md` always wins |
| Extra files | The `instructions` array in `opencode.json` | Paths, globs, or URLs; loaded after `AGENTS.md` files |

Files are combined, not overridden. OpenCode does not resolve conflicts between them.

`npx skills add` installs skills only. The always-on rules live in the kit's `AGENTS.md`. Run `@every-setup` so your project gets its own `AGENTS.md`, or copy the kit's file into your project root.

To load `WORKFLOW.md` as an extra rules file, add it to `opencode.json`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": ["WORKFLOW.md"]
}
```

## Model and effort selection

| What | How |
|---|---|
| Model for the session | `/models` |
| Model for one run | `opencode run --model <provider>/<model> "<prompt>"` |
| Model default | `"model": "<provider>/<model>"` in `opencode.json` |
| Reasoning effort | A model variant, written `<provider>/<model>#<variant>` |
| Per agent | The `model` field in the agent's frontmatter, with an optional `#variant` |
| Per command | The `model` field in the command's frontmatter |
| Planning without edits | Switch to the built-in `plan` agent with Shift+Tab or `/agents` |

Variant names such as `low`, `high`, and `max` come from each model's catalog entry. They are not available for every model, and an unknown variant causes an error.

The root `model` default does not keep a `#variant`. Set the variant on the agent, the command, or the session instead.

See [model guidance](../../guides/MODELS.md) for which tier and effort to use at each stage.

## Update

```bash
npx skills update
```

Use `npx skills check` first to see whether updates exist. To update OpenCode itself, run `opencode upgrade`.

## Uninstall

```bash
npx skills remove every-run every-setup every-discover every-define every-architect every-plan every-design every-build every-verify every-ship every-grow every-amend every-sync every-status every-next -a opencode
```

Add `-g` if you installed globally. Delete any files you created under `.opencode/commands/every/` and `.opencode/agents/`. Your project's `docs/` folder and `.everysprint/state.json` are not touched.

## Known limits

- No bundled slash commands. Stages are started with `@every-<command>`, a plain request, or command files you add.
- The kit's subagent files are not loaded by OpenCode. Use Option A or Option B above.
- The built-in `general` subagent cannot launch more subagents.
- Hooks exist only through plugins. Which events a plugin can handle: Not verified; see <https://opencode.ai/docs/plugins/>.
- Worktree support: a `worktree.directory` config key exists. How sessions use worktrees: Not verified; see <https://opencode.ai/docs/config/>.
- If you also keep a `CLAUDE.md`, OpenCode ignores it in any directory that has an `AGENTS.md`.

## Sources

All checked 2026-12-03.

- Introduction and install: <https://opencode.ai/docs/>
- Skills: <https://opencode.ai/docs/skills/>
- Rules: <https://opencode.ai/docs/rules/>
- Commands: <https://opencode.ai/docs/commands/>
- Agents: <https://opencode.ai/docs/agents/>
- Models and variants: <https://opencode.ai/docs/models/>
- Config: <https://opencode.ai/docs/config/>
- Terminal interface: <https://opencode.ai/docs/tui/>
- CLI commands: <https://opencode.ai/v2/docs/cli/commands/>
- MCP servers: <https://opencode.ai/docs/mcp-servers/>
- Plugins: <https://opencode.ai/docs/plugins/>
- `skills` CLI commands: <https://github.com/vercel-labs/skills/blob/main/docs/commands.md>
- `skills` CLI agent paths: <https://github.com/vercel-labs/skills/blob/main/docs/agents.md>
