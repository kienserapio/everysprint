# Codex CLI adapter

Status: written from the tool's documentation; not yet tested.

In Codex CLI, EverySprint runs as Agent Skills. Codex reads skills from `.agents/skills/` and reads always-on rules from `AGENTS.md`.

## Requirements

- Codex CLI installed. Install commands from the Codex README:

  ```bash
  npm install -g @openai/codex
  ```

  ```bash
  brew install --cask codex
  ```

- Node.js 22.20 or later, which the `skills` CLI requires.
- Git, so Codex can find the project root and so stage 7 can read a diff.

## Install

1. Open a terminal in your project.
2. Install the skills for Codex.

   ```bash
   npx skills add kienserapio/everysprint -a codex
   ```

3. Restart Codex if a session is already open.

By default the skills are installed into the project at `.agents/skills/`. Add `-g` to install them for your user at `~/.agents/skills/`. Codex reads both locations.

To install without prompts, add `-y`. To list the skills in the repository without installing, add `--list`.

## Verify the install

1. Run `npx skills list -a codex` in your shell. All 15 `every-*` skills appear.
2. Start `codex` in the project.
3. Run `/skills`, or type `$`. The `every-*` skills appear in the list.

If a new skill does not appear, restart Codex.

## How to run a stage

Mention the skill with a `$` prefix.

```text
$every-setup
$every-discover
$every-define
$every-architect
$every-plan
$every-design
$every-build
$every-verify
$every-ship
$every-grow
```

Use `$every-run` to go through all stages in order. The other skills are `$every-amend`, `$every-sync`, `$every-status`, and `$every-next`.

You can also ask in plain words, for example "Run the EverySprint define stage". Codex can select a skill when the request matches its description.

EverySprint does not ship Codex slash commands. Codex custom prompts (`/prompts:<name>`) are deprecated in favor of skills, and they are read only from the local Codex home directory, so a repository cannot share them.

## How subagents and the independent verifier work

Codex supports subagents, and current releases enable them by default. A subagent is started when you ask for one, or when `AGENTS.md` or a skill asks for it. Use `/subagents` to inspect agent threads.

The kit's `agents/` files are not in Codex's format. Codex custom agents are TOML files, one per agent, in `.codex/agents/` (project) or `~/.codex/agents/` (personal).

You have two ways to run the independent verifier.

### Option A: a custom Codex agent

Create `.codex/agents/independent-verifier.toml` in your project.

```toml
name = "independent-verifier"
description = "Reviews a finished sprint against its spec and reports findings. Never edits files."
developer_instructions = """
You are an independent reviewer with no knowledge of how the work was built.
Read the sprint spec and the diff. Check every acceptance check in the spec.
Report findings by severity with file and line references.
Do not edit, fix, or commit anything.
"""
model_reasoning_effort = "high"
```

Then ask Codex to delegate: "Spawn the independent-verifier agent to review sprint 01."

The required fields are `name`, `description`, and `developer_instructions`. The optional `model` and `model_reasoning_effort` fields set the agent's model and effort. Subagents inherit the parent's sandbox and approval settings.

### Option B: a fresh session

Follow the [fresh-session fallback](../README.md#the-fresh-session-fallback-for-the-verifier). Start a new `codex` session, or use `codex exec` for a non-interactive run, and give it only the spec and the diff.

Option B is also the way to get a reviewer from a different model family: run the fresh session in a different tool.

## Where rules files go

Codex reads `AGENTS.md`. It does not read `CLAUDE.md` or `GEMINI.md` unless you add those names as fallbacks.

| Scope | File | Notes |
|---|---|---|
| Global | `~/.codex/AGENTS.md` | `AGENTS.override.md` is used instead when it exists. The folder follows `CODEX_HOME`. |
| Project | `AGENTS.md` in each directory from the project root down to the working directory | At most one file per directory; `AGENTS.override.md` wins over `AGENTS.md` |

Files are concatenated from the root downward, so files closer to the working directory appear later and take priority.

Codex stops adding files when the combined size reaches `project_doc_max_bytes`, which defaults to 32 KiB. Extra file names can be listed in `project_doc_fallback_filenames` in `~/.codex/config.toml`.

`npx skills add` installs skills only. The always-on rules live in the kit's `AGENTS.md`. Run `$every-setup` so your project gets its own `AGENTS.md`, or copy the kit's file into your project root.

## Model and effort selection

| What | How |
|---|---|
| Model and effort for the session | `/model` |
| Model at startup | `codex --model <model>` or `codex -m <model>` |
| Model default | `model = "<model>"` in `~/.codex/config.toml` |
| Effort default | `model_reasoning_effort = "<level>"` in `~/.codex/config.toml` |
| One-off override | `codex -c model_reasoning_effort="high"` |
| Named setups | `codex --profile <profile-name>` |
| Review model | `review_model` in `config.toml`, used by `/review` |
| Per custom agent | `model` and `model_reasoning_effort` in the agent's TOML file |

The config reference lists effort values such as `low`, `medium`, `high`, `xhigh`, `max`, and `ultra`. Which values work depends on the selected model.

Project overrides go in `.codex/config.toml`. Codex loads that file only when you trust the project.

See [model guidance](../../guides/MODELS.md) for which tier and effort to use at each stage.

## Update

```bash
npx skills update
```

Use `npx skills check` first to see whether updates exist. To update Codex itself, run `codex update` when your install supports self-update.

## Uninstall

```bash
npx skills remove every-run every-setup every-discover every-define every-architect every-plan every-design every-build every-verify every-ship every-grow every-amend every-sync every-status every-next -a codex
```

Add `-g` if you installed globally. Delete `.codex/agents/independent-verifier.toml` if you created it. Your project's `docs/` folder and `.everysprint/state.json` are not touched.

## Known limits

- No shared slash commands. Stages are started with `$every-<command>` or a plain request.
- The kit's subagent files are not loaded by Codex. Use Option A or Option B above.
- How plan mode is entered in the CLI: Not verified; see <https://learn.chatgpt.com/docs/codex/cli>. The config reference does list a `plan_mode_reasoning_effort` key.
- Managed git worktrees are documented for the desktop app. In the CLI, create worktrees yourself with `git worktree add`.
- The 32 KiB default limit on project instructions can cut off long rules files. Keep `AGENTS.md` short.

## Sources

All checked 2026-12-03. The `developers.openai.com/codex` pages redirect to the URLs below.

- Codex CLI overview: <https://learn.chatgpt.com/docs/codex/cli>
- Codex README (install commands): <https://github.com/openai/codex>
- `AGENTS.md` discovery: <https://learn.chatgpt.com/docs/agent-configuration/agents-md>
- Skills: <https://learn.chatgpt.com/docs/build-skills>
- Custom prompts (deprecated): <https://learn.chatgpt.com/docs/custom-prompts>
- Subagents: <https://learn.chatgpt.com/docs/agent-configuration/subagents>
- Config reference: <https://learn.chatgpt.com/docs/config-file/config-reference>
- CLI command reference: <https://learn.chatgpt.com/docs/developer-commands?surface=cli>
- Hooks: <https://learn.chatgpt.com/docs/hooks>
- MCP: <https://learn.chatgpt.com/docs/extend/mcp>
- Git worktrees: <https://learn.chatgpt.com/docs/environments/git-worktrees>
- `skills` CLI commands: <https://github.com/vercel-labs/skills/blob/main/docs/commands.md>
- `skills` CLI agent paths: <https://github.com/vercel-labs/skills/blob/main/docs/agents.md>
