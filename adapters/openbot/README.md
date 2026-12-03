# Multi-agent teams (OpenBot and similar)

Status: tool-neutral guide, not based on product documentation; not yet tested.

This adapter is for desktop or hosted apps that run a team of agents, where each agent has its own workspace folder, its own rules files, and its own provider and model.

No public OpenBot documentation was found on 2026-12-03. This guide therefore describes the setup in general terms. Check your app's own settings for the exact names of its features.

## What the app needs to provide

| Need | Why |
|---|---|
| One workspace folder per agent | Each agent loads its own rules files |
| A rules file per agent (`AGENTS.md`, `CLAUDE.md`, or both) | Carries the always-on rules |
| A provider and model setting per agent | Lets the verifier use a different model family |
| A way to pass a task from one agent to another | Moves work from stage to stage |
| A way for a human to approve or reject a step | Turns gates into approvals |
| Shared access to the project folder | All agents read and write the same `docs/` |

## Map the nine stages to role agents

| Role agent | Stages | Model tier | Notes |
|---|---|---|---|
| Researcher | 1 Discovery | A model with web search | Every claim needs a source |
| Planner and architect | 2 Requirements, 3 Architecture, 4 Planning | Strongest reasoning model, high effort | Runs the interviews for stages 2 and 3 |
| Designer | 5 Design Engineering | Strong model with vision | Runs the stage 5 interview; only when the project has an interface |
| Developer, one per project | 6 Agentic Development | Strong coding model, medium to high effort | One developer owns one project's code |
| Verifier | 7 Independent Verification and Validation | Strong model from a different family than the developers, high effort | Separate agent; reports and never fixes |
| Release | 8 Deployment Engineering and Operations | Strong coding model | Owns deploy, monitoring, and rollback |
| Growth | 9 Growth Engineering | A model with web search | Records baseline metrics before any change |

See [model guidance](../../guides/MODELS.md) for the reasoning behind each tier.

### Rules for the team

- **Keep the verifier separate.** It must not share a session, a memory, or a model family with any developer.
- **One developer per project.** Two developers in one codebase need separate branches or worktrees.
- **One owner per stage.** The agent that owns a stage is the only one that writes that stage's documents.
- **The planner does not build.** It hands tasks to developers and reviews their sprint logs.

## Share `WORKFLOW.md` as the always-on rules

1. Copy [`WORKFLOW.md`](../../WORKFLOW.md) into every agent's workspace folder.
2. In each workspace's `AGENTS.md`, add a line that tells the agent to follow `WORKFLOW.md`.
3. If the workspace also has a `CLAUDE.md`, add the same line there.
4. Below that line, add the agent's role, the stages it owns, and what it must never do.
5. When the kit updates, replace every copy of `WORKFLOW.md` at the same time.

A role block for the verifier looks like this:

```markdown
# Role: independent verifier

Follow WORKFLOW.md in this folder.

- You own stage 7 only.
- You read the sprint spec and the diff. You do not read the developer's session.
- You report findings by severity. You never edit code or documents outside docs/07-verification/.
```

If the app can load Agent Skills, also install the `every-*` skills in each workspace. See the [generic adapter](../generic/README.md) for the install steps. If it cannot, each agent reads `WORKFLOW.md` and the stage file for the stage it owns.

## Turn gates into approval steps

| Gate | Who checks | Who approves | What happens on a fail |
|---|---|---|---|
| Stage 1: every claim sourced; unknowns listed | Researcher | Planner | Back to the researcher |
| Stage 2: scope, non-goals, success measures | Planner | The user | Planner revises the documents |
| Stage 3: architecture; one ADR per significant choice | Planner | The user | Planner revises the documents |
| Stage 4: every task has acceptance checks and fits one agent | Planner | Planner, then the user if scope changed | Planner splits or rewrites tasks |
| Stage 5: design system and key screens; contrast passes | Designer | The user | Designer revises |
| Stage 6: typecheck, lint, and tests pass; app runs | Developer | Automatic, from command output | Developer fixes |
| Stage 7: zero open blockers; documents in sync | Verifier | The user | Back to the developer with the report |
| Stage 8: monitoring live; rollback tried once | Release | The user | Release fixes |
| Stage 9: baseline metrics recorded before changes | Growth | Planner | Growth records the baseline first |

Rules for approvals:

1. An agent never approves its own gate, except the automated checks in stage 6.
2. The user approves stages 2, 3, 5, 7, and 8. No agent may answer for the user.
3. Each approval is logged in `docs/DECISIONS.md` with the date and the approver.
4. The current stage and gate results are stored in `.everysprint/state.json`.

## How to run a stage

Send the stage to the agent that owns it. Use the same plain request in every app:

```text
Run the EverySprint define stage.
```

If the app routes tasks automatically, add a routing rule per stage that follows the role table above.

## Build task for the setup agent

Copy this prompt into the agent that configures your team. Replace the values in angle brackets.

```text
Set up this team to run EverySprint.

Inputs
- EverySprint kit folder: <path to the cloned kit>
- Project folder: <path to the project>
- Projects that need a developer: <list>

Do the following, in order. Stop and ask me if a step is not possible in this app.

1. Create or reuse these role agents: researcher, planner-architect, designer,
   one developer per project, verifier, release, growth.

2. Set models.
   - planner-architect: the strongest reasoning model available, high effort.
   - designer: a strong model that accepts images.
   - developers: a strong coding model, medium to high effort.
   - verifier: a strong model from a different model family than the developers,
     high effort. If only one family is available, tell me and stop.
   - researcher and growth: a model with web search.

3. In every agent's workspace folder:
   - Copy WORKFLOW.md from the kit folder.
   - Add to AGENTS.md (and to CLAUDE.md if it exists): "Follow WORKFLOW.md in
     this folder."
   - Add a role block: the role name, the stages it owns, and what it must
     never do.

4. Verifier workspace only: add "You report and never fix. You read only the
   sprint spec and the diff."

5. Give every agent access to the project folder. Outputs go in docs/.
   State goes in .everysprint/state.json.

6. Create approval steps.
   - The user approves the gates for stages 2, 3, 5, 7, and 8.
   - The planner approves the gates for stages 1 and 9.
   - No agent approves its own gate.

7. Create routing: stage 1 to researcher; stages 2, 3, 4 to planner-architect;
   stage 5 to designer; stage 6 to the developer for that project; stage 7 to
   verifier; stage 8 to release; stage 9 to growth.

8. Report back: the agents created, the model each one uses, any step you
   could not do, and any setting you were unsure about. Do not start stage 1.
```

## Verify the setup

1. Ask each agent "Which EverySprint stages do you own, and what must you never do?"
2. Confirm the verifier's model family differs from every developer's.
3. Send a small test task through stage 6 and stage 7. Confirm the verifier's report lands in `docs/07-verification/` and that it changed no code.
4. Confirm a gate approval request reaches you before the next stage starts.

## Update

Replace `WORKFLOW.md` in every workspace with the new version. Update the skills in each workspace if you installed them.

## Uninstall

Remove `WORKFLOW.md` and the role block from every workspace. Remove the routing rules and approval steps. Your project's `docs/` folder is not touched.

## Known limits

- This guide is not based on any product's documentation. Feature names in your app will differ.
- Model family separation depends on which providers your app can connect to.
- Agents in separate workspaces do not share memory. Hand-offs must go through files in `docs/`.
- If the app cannot pause for human approval, run each stage by hand and approve in chat.
