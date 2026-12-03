# <Project name>

<One sentence: what this project is and who it is for.>

This file holds the rules every coding agent follows in this repository. Keep it short. Detail belongs in `docs/`.

## Project state

| Field | Value |
|---|---|
| Current stage | <1-9> (<stage name>) |
| Mode | <lite \| full> |
| Project type | <marketing site \| web app \| mobile app \| API or service \| AI product> |
| Design Engineering track | <on \| off> |
| AI Engineering track | <on \| off> |
| Design system source | <`docs/05-design/design-system.md` \| link to an external design file \| none> |

The machine-readable copy of this state is `.everysprint/state.json`. If the two disagree, `state.json` wins and this table is corrected.

## Commands

```bash
<command to run the app locally>
<command to typecheck>
<command to lint>
<command to run tests>
<command to build>
```

## Documents

| Need | Read |
|---|---|
| Index of every document and its status | `docs/README.md` |
| What has been decided, and what is still open | `docs/DECISIONS.md` |
| What changed in the documents, and why | `docs/CHANGELOG.md` |
| Current sprint plan | `docs/04-planning/sprints/sprint-<NN>.md` |
| Progress and evidence per task | `progress.md` |

## Rules

1. Read `docs/DECISIONS.md` before asking the user anything. Do not ask a question it already answers.
2. A sprint closes only after an independent verifier, with fresh context, passes it. The agent that built the work does not verify it.
3. Secrets live only in `.env` locally and in the host's environment settings. Never write a secret into chat, a document, or a commit.
4. Work on one task at a time and stay inside its scope. Record anything out of scope as a note, not a change.
5. Technical documents follow the code and are updated when it changes. Product documents and the design system change only with the user's approval.
6. `docs/DECISIONS.md` is append-only. Supersede a decision with a new row; do not edit the old one.
7. Update `progress.md` when a task changes status, with evidence that can be checked.

## Project-specific constraints

<!-- Privacy, legal, licensing, or client constraints that every agent must respect. Write "None" if there are none. -->

- <constraint>
