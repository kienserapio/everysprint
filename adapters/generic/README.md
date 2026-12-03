# Generic adapter for `AGENTS.md` agents

Status: written from the tool's documentation; not yet tested.

Use this adapter for any coding agent that is not covered by its own adapter. It works at three levels, depending on what your agent supports.

| Level | Your agent supports | How EverySprint runs |
|---|---|---|
| 1 | Agent Skills | The agent loads the `every-*` skills |
| 2 | `AGENTS.md` only | The agent follows the rules file and reads stage files on request |
| 3 | Neither | You paste `WORKFLOW.md` and the stage file into the session |

## Requirements

- A coding agent that can read and write files in your project.
- Node.js 22.20 or later if you install with the `skills` CLI.
- Git, so stage 7 can read a diff.

## Install

### Level 1: agents with Agent Skills

1. Open a terminal in your project.
2. Install the skills for your agent.

   ```bash
   npx skills add kienserapio/everysprint -a <agent>
   ```

3. Start a new session in your agent.

Replace `<agent>` with your agent's identifier. The supported identifiers and the folders they install to are listed in the `skills` CLI [agent table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).

If your agent is not in that table but reads `.agents/skills/`, use the `universal` identifier:

```bash
npx skills add kienserapio/everysprint -a universal
```

Add `-g` to install for your user instead of the project.

### Level 1 without the CLI

1. Clone the EverySprint repository.
2. Copy every folder under `skills/` into the folder your agent reads skills from.
3. Start a new session.

Each skill folder is self-contained. It carries the stage, track, and template files it needs in a `references/` subfolder.

### Level 2: agents that read `AGENTS.md` only

1. Clone the EverySprint repository next to your project, or add it as a subfolder.
2. Copy the kit's `AGENTS.md` into your project root. If your project already has one, append the kit's content.
3. Copy `WORKFLOW.md` into your project root.

### Level 3: agents with no rules file

1. Clone the EverySprint repository.
2. At the start of each session, give the agent `WORKFLOW.md` and the stage file for the current stage.

## Verify the install

- **Level 1.** Run `npx skills list -a <agent>`, then ask the agent "Which EverySprint skills can you load?"
- **Level 2.** Ask the agent "What are the nine EverySprint stages and their gates?" It should answer from `WORKFLOW.md` without searching the web.
- **Level 3.** Ask the same question after pasting `WORKFLOW.md`.

## How to run a stage

Say which stage to run in plain words.

```text
Run the EverySprint define stage.
```

| Stage | What to say |
|---|---|
| Setup | Run the EverySprint setup. |
| 1 | Run the EverySprint discover stage. |
| 2 | Run the EverySprint define stage. |
| 3 | Run the EverySprint architect stage. |
| 4 | Run the EverySprint plan stage. |
| 5 | Run the EverySprint design stage. |
| 6 | Run the EverySprint build stage. |
| 7 | Run the EverySprint verify stage. |
| 8 | Run the EverySprint ship stage. |
| 9 | Run the EverySprint grow stage. |

At level 1, the agent matches the request to the `every-<command>` skill. If your agent has an explicit way to start a skill, use that with the skill name.

At levels 2 and 3, name the stage file as well, so the agent runs in full mode:

```text
Run the EverySprint define stage. Follow WORKFLOW.md and stages/02-requirements-definition.md.
```

Stage files are in the kit's [`stages/`](../../stages/) folder. The agent loads `WORKFLOW.md` only in lite mode, and `WORKFLOW.md` plus the current stage file in full mode.

## How subagents and the independent verifier work

If your agent has subagents, ask it to run stage 7 in a subagent with a clean context. Check your agent's documentation for how subagents are defined and started.

If your agent has no subagents, use the [fresh-session fallback](../README.md#the-fresh-session-fallback-for-the-verifier):

1. Save the sprint diff to a file.
2. Open a new session. Do not continue the build session.
3. Give the new session only the sprint spec and the diff.
4. Ask for a findings report. Tell it to change nothing.
5. Save the report under `docs/07-verification/`.

For a stronger review, run the fresh session in a tool that uses a different model family than the one that built the sprint.

## Where rules files go

| File | Purpose | Where |
|---|---|---|
| `AGENTS.md` | Always-on rules for agents that follow the `AGENTS.md` convention | Project root |
| `WORKFLOW.md` | The nine stages, gates, and rules in one file | Project root, or pasted into the session |
| `CLAUDE.md`, `GEMINI.md` | Tool-specific rules files | Only if you also use those tools |

How your agent discovers rules files, and which file wins when several exist: Not verified; see your agent's documentation.

## Model and effort selection

How to set the model and reasoning effort depends on your agent: Not verified; see your agent's documentation.

The [model guidance](../../guides/MODELS.md) is provider-neutral. Apply it with whatever controls your agent offers.

## Update

- **Installed with the CLI.** Run `npx skills update`.
- **Copied by hand.** Pull the latest EverySprint repository and copy the `skills/` folders again.
- **Levels 2 and 3.** Pull the repository and replace your copies of `AGENTS.md` and `WORKFLOW.md`.

## Uninstall

- **Installed with the CLI.** Run `npx skills remove` and select the `every-*` skills.
- **Copied by hand.** Delete the `every-*` folders from your agent's skills folder.
- **Levels 2 and 3.** Remove the EverySprint content from `AGENTS.md` and delete `WORKFLOW.md`.

Your project's `docs/` folder and `.everysprint/state.json` are not touched.

## Known limits

- No slash commands. Every stage is started with a plain request.
- Without skills, the agent must be told which stage file to read.
- Without subagents, the verifier needs a manual fresh session.
- Hooks, plan mode, and worktrees depend on the agent. See the [capabilities matrix](../../guides/CAPABILITIES.md) for the fallbacks.

## Sources

All checked 2026-12-03.

- The `skills` CLI: <https://github.com/vercel-labs/skills>
- `skills` CLI commands: <https://github.com/vercel-labs/skills/blob/main/docs/commands.md>
- `skills` CLI agent identifiers and paths: <https://github.com/vercel-labs/skills/blob/main/docs/agents.md>
