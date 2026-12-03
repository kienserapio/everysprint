# Gemini CLI adapter

Status: written from the tool's documentation; not yet tested.

In Gemini CLI, EverySprint is an extension. The extension bundles the skills, the slash commands, and a `GEMINI.md` context file with the always-on rules.

## Requirements

- Gemini CLI installed. It needs Node.js 20 or later.

  ```bash
  npm install -g @google/gemini-cli
  ```

- Git, which Gemini CLI needs to install an extension from GitHub.
- An account tier that still has Gemini CLI access. See [Known limits](#known-limits).

## Install

1. Install the extension from your shell.

   ```bash
   gemini extensions install https://github.com/kienserapio/everysprint
   ```

2. Confirm the prompt that describes what the extension adds.
3. Restart Gemini CLI. Extension changes take effect only after a restart.

The install makes a copy under `~/.gemini/extensions`. Add `--auto-update` to keep it current, or `--ref <branch-tag-or-commit>` to pin a version.

## Verify the install

1. Run `gemini extensions list` in your shell, or `/extensions list` in a session. EverySprint appears in the list.
2. Run `/skills list`. The `every-*` skills appear.
3. Type `/` and look for the EverySprint commands.
4. Run `/memory show`. The kit's `GEMINI.md` content is part of the loaded context.

## How to run a stage

Run the extension's slash command for the stage.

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

Use `/every:run` to go through all stages in order. The other commands are `/every:amend`, `/every:sync`, `/every:status`, and `/every:next`.

### Command naming rule

Gemini CLI derives a command name from the file's path inside the extension's `commands/` folder.

| File in the extension | Command |
|---|---|
| `commands/every/define.toml` | `/every:define` |
| `commands/define.toml` | `/define` |

If your installed version shows the short form, use `/define` instead of `/every:define`. If a short name collides with one of your own commands, Gemini CLI prefixes the extension command with the extension name and a dot.

### Without slash commands

You can also ask in plain words, for example "Run the EverySprint define stage". Gemini CLI activates a skill when the request matches its description, and asks for your consent before it loads the skill.

Whether a skill can be started directly by a slash command of its own: Not verified; see <https://geminicli.com/docs/cli/skills/>.

## How subagents and the independent verifier work

Gemini CLI supports subagents and enables them by default. Each subagent runs in its own isolated context loop, and a subagent cannot call another subagent.

Extensions can bundle subagents in an `agents/` folder. The extension reference labels extension subagents a preview feature. The kit's agent files are written for more than one tool, so whether they load as Gemini subagents is not verified.

1. Run `/agents` and check whether `independent-verifier` is listed.
2. If it is listed, start your prompt with `@independent-verifier` followed by the sprint to review.
3. If it is not listed, use one of the two options below.

### Option A: a project subagent

Create `.gemini/agents/independent-verifier.md` in your project.

```markdown
---
name: independent-verifier
description: Reviews a finished sprint against its spec and reports findings. Never edits files.
---

You are an independent reviewer with no knowledge of how the work was built.
Read the sprint spec and the diff. Check every acceptance check in the spec.
Report findings by severity with file and line references.
Do not edit, fix, or commit anything.
```

Optional frontmatter fields include `tools`, `model`, `temperature`, `max_turns`, and `timeout_mins`.

### Option B: a fresh session

Follow the [fresh-session fallback](../README.md#the-fresh-session-fallback-for-the-verifier). Start a new `gemini` session and give it only the spec and the diff.

Option B is also the way to get a reviewer from a different model family: run the fresh session in a different tool.

## Where rules files go

Gemini CLI reads `GEMINI.md` by default. It does not read `AGENTS.md` unless you add that name in settings.

| Scope | File | Notes |
|---|---|---|
| Extension | The file named by `contextFileName` in `gemini-extension.json` | EverySprint sets this to `GEMINI.md` |
| Global | `~/.gemini/GEMINI.md` | Applies to all projects |
| Project | `GEMINI.md` in the workspace directories and their parents | Loaded at start |
| Just in time | `GEMINI.md` next to files a tool touches | Loaded when a tool accesses that directory |

All files are concatenated and sent with every prompt. Use `/memory show` to see the result and `/memory reload` to re-scan.

An EverySprint project keeps its rules in `AGENTS.md`. To have Gemini CLI read it, add this to `.gemini/settings.json` in the project or to `~/.gemini/settings.json`:

```json
{
  "context": {
    "fileName": ["AGENTS.md", "GEMINI.md"]
  }
}
```

## Model and effort selection

| What | How |
|---|---|
| Model for the session | `/model` (Auto or Manual) |
| Model at startup | `gemini --model <model>` |
| Model per subagent | The `model` field in the subagent's frontmatter |
| Planning versus building | With an Auto model, plan mode uses a Pro model and switches to a Flash model after the plan is approved |
| Thinking budget | `thinkingConfig.thinkingBudget` under `modelConfigs` in settings; documented as a power-user feature |

`/model` and `--model` do not change the model used by subagents.

Gemini CLI has no single reasoning-effort switch like the other tools. The thinking budget is the closest control. Apply the [model guidance](../../guides/MODELS.md) by choosing a Pro model for stages 2 to 4 and 7.

Enter plan mode with `/plan`, with Shift+Tab, or with `gemini --approval-mode=plan`.

## Update

1. Find the extension name with `gemini extensions list`.
2. Update it.

   ```bash
   gemini extensions update <extension-name>
   ```

3. Restart Gemini CLI.

Use `gemini extensions update --all` to update every extension.

## Uninstall

```bash
gemini extensions uninstall <extension-name>
```

Delete `.gemini/agents/independent-verifier.md` if you created it. Your project's `docs/` folder and `.everysprint/state.json` are not touched.

## Known limits

- The Gemini CLI documentation states that Gemini CLI was replaced by Antigravity CLI on June 18, 2026 for unpaid tier and Google One users. Whether this extension works in Antigravity CLI is not verified.
- Skills load only after the model decides to activate them and you consent. The slash commands are the reliable way to start a stage.
- Subagents cannot call other subagents, so a stage cannot fan out more than one level.
- Git worktree support is experimental and must be enabled with `"experimental": { "worktrees": true }` in settings.
- No named reasoning-effort levels. Only a numeric thinking budget is documented.

## Sources

All checked 2026-12-03.

- Installation: <https://geminicli.com/docs/get-started/installation/>
- Extensions overview: <https://geminicli.com/docs/extensions/>
- Extension reference: <https://geminicli.com/docs/extensions/reference/>
- Custom commands: <https://geminicli.com/docs/cli/custom-commands/>
- Agent Skills: <https://geminicli.com/docs/cli/skills/>
- Subagents: <https://geminicli.com/docs/core/subagents/>
- `GEMINI.md` context files: <https://geminicli.com/docs/cli/gemini-md/>
- Model selection: <https://geminicli.com/docs/cli/model/>
- Advanced model configuration: <https://geminicli.com/docs/cli/generation-settings/>
- Plan mode: <https://geminicli.com/docs/cli/plan-mode/>
- Hooks: <https://geminicli.com/docs/hooks/>
- Git worktrees: <https://geminicli.com/docs/cli/git-worktrees/>
- Uninstall: <https://geminicli.com/docs/resources/uninstall/>
