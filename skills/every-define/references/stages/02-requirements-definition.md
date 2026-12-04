# Stage 2: Requirements Definition

Requirements Definition turns the idea into agreed scope. The agent proposes two or three directions, the user chooses one, a live interview settles the product decisions one at a time, and only then is the Product Requirements Document (PRD) written. The stage ends when the user approves scope, non-goals, and success measures.

## Purpose

- Agree what the first version does, who it is for, and what it leaves out.
- Record every product decision once, in `docs/DECISIONS.md`, so no later stage asks again.
- Give stages 3 to 7 a statement of intent they can be checked against.

This stage decides what and why. It does not decide how: no endpoints, tables, or library names.

## When to run

Run this stage when:

- Stage 1 has passed its gate, or the user has waived it.
- An existing project adds a feature large enough to need its own scope.

Entry conditions:

- `docs/01-discovery/research-brief.md` exists, or the waiver is recorded.
- The user is available to answer questions live.

Lite mode keeps the interview and shortens the writing:

- The interview covers the core questions only (marked in the Interview section).
- The PRD is one page. User stories live inside it, so `user-stories.md` and `personas.md` are not created.
- `docs/DECISIONS.md` is still written. It is never skipped.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| Research brief, unknowns, interview questions | `docs/01-discovery/` | Yes, unless waived |
| Competitor profiles | `docs/01-discovery/competitors.md` | If present |
| Existing repository and docs | The project | If present |
| Earlier decisions | `docs/DECISIONS.md` | If present |
| The user's answers | Live, in chat | Yes |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `prd-writer` | Runs ideation and the interview, logs decisions, writes the PRD |
| Support | `researcher` | Answers factual questions that come up during the interview |
| Approver | The user | Chooses the direction, answers the interview, approves the PRD |

The interview runs in the main conversation, not in a background subagent, because the user must be able to answer.

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `brainstorming` | [obra/superpowers](https://github.com/obra/superpowers) | A routine for exploring directions before committing to one |
| `grilling` | [mattpocock/skills](https://github.com/mattpocock/skills) | Persistent questioning that stress-tests a plan |
| `prototype` | [mattpocock/skills](https://github.com/mattpocock/skills) | A throwaway demo when showing settles a question faster than talking |
| `to-spec` | [mattpocock/skills](https://github.com/mattpocock/skills) | Help turning a conversation into a written specification |

## Procedure

### Step 1: Read first

1. Read `WORKFLOW.md`, this file, and everything in `docs/01-discovery/`.
2. Read `docs/DECISIONS.md` if it exists, and the repository README and manifest.
3. List what is already decided. These points are not asked again.
4. List what is still open: the unknowns owned by the user and the questions the brief passed on.

### Step 2: Ideation

1. Write two or three directions. Each direction is a different answer to "what is the product", not a different feature list for the same product.
2. Describe each direction in the same form:

   ```markdown
   ### Direction A: <name>
   - For: <who>
   - Core promise: <one sentence>
   - First version does: <three bullets at most>
   - Leaves out: <two bullets>
   - Main risk: <one line>
   - Evidence from discovery: <source IDs>
   ```

3. Recommend one direction and give the reason in one or two lines.
4. Ask the user to choose. A mix is allowed; restate the mixed direction in the same form and confirm it.
5. If a question is easier to settle by showing, build a throwaway prototype. Keep it outside the main source tree, and delete it or mark it as discardable.
6. Log the chosen direction and the rejected ones, with reasons, in `docs/DECISIONS.md`.

### Step 3: Open the interview

Follow this protocol exactly.

| Rule | Meaning |
|---|---|
| Live, in chat | Ask in the conversation. Use the agent's question tool if it has one. Never write questions into a file for the user to fill in. |
| Read the repo first | Anything the repository, the research, or `DECISIONS.md` already answers is not asked. |
| One decision per question | A question settles exactly one thing. Split compound questions. |
| Options with a recommendation | Offer two to four options. Put the recommended one first and give the reason in one line. Always allow a free answer. |
| Small batches | Ask at most four questions at a time, and only when they do not depend on each other. |
| Logged at once | Write each answer to `docs/DECISIONS.md` as it is given, with the date. |
| Unknowns allowed | "Not decided" is a valid answer. Record it as an open decision with an owner. |
| Closed before writing | No document is written until the interview is closed. |

Question format:

```text
Decision 4 of 11: Who can create an account?

1. Anyone with an email address (recommended: lowest friction, matches the goal of 500 sign-ups)
2. Invitation only
3. No accounts in the first version

Or answer in your own words.
```

### Step 4: Run the interview

1. Order the questions so that earlier answers remove later questions.
2. Ask the questions from the Interview section that are still open after step 1.
3. After each answer, restate it in one line and append it to `docs/DECISIONS.md`.
4. If an answer contradicts an earlier decision or the research, say so and ask which stands.
5. If a question needs a fact, pause it, have the `researcher` find the fact, then ask again with the fact stated.
6. Push for numbers on success measures. "More users" is not a measure; "200 weekly active users by week 8" is.
7. Ask for non-goals directly. A scope without non-goals is not finished.

### Step 5: Log decisions

`docs/DECISIONS.md` is append-only. Open decisions sit at the top with an owner; decided entries follow in date order.

```markdown
## Open decisions

| ID | Question | Owner | Needed by |
|---|---|---|---|
| D-012 | Is there a paid tier in the first version? | User | Stage 3 |

## Decided

### D-004: Who can create an account
- Date: 2026-12-03
- Answer: Anyone with an email address
- Decided by: User
- Affects: PRD scope; auth in stage 3
```

To change a decision, add a new entry that names the entry it replaces. Never edit or delete an earlier entry.

### Step 6: Close the interview

1. Summarize the decisions in a short list: direction, users, must-do, non-goals, success measures, constraints, open decisions.
2. Ask: "Is this complete and correct? I will write the PRD from it."
3. On yes, append an "Interview closed" entry with the date to `docs/DECISIONS.md`.
4. On no, return to step 4 for the points raised.

### Step 7: Write the PRD

Write `docs/02-requirements/prd.md` with these sections, in order. A starting point is in [../templates/02-requirements/](../templates/02-requirements/).

| # | Section | Contents |
|---|---|---|
| 1 | Summary | What the product is, for whom, and why now, in five lines |
| 2 | Problem and users | The problem, the evidence (link the research brief), the primary and secondary users |
| 3 | Goals and success measures | Each goal with a number, a date, and how it is measured |
| 4 | Non-goals | What the first version will not do, stated plainly |
| 5 | User stories with acceptance criteria | Link `user-stories.md`, or list them here in lite mode |
| 6 | Scope by release | First version, next, later |
| 7 | Constraints | Time, budget, legal, confidentiality, platform |
| 8 | Risks and open questions | Each with an owner; link the open decisions |

Rules for the PRD:

- Product decisions only. No endpoints, tables, schemas, file names, or library names. Those belong to stage 3.
- Every statement traces to a decision ID or a research source.
- Nothing appears in the PRD that the user did not decide. If something is missing, reopen the interview; do not invent.

### Step 8: Write stories and personas

1. `user-stories.md`: one story per user-visible capability, in the form "As a `<user>`, I want `<action>`, so that `<outcome>`".
2. Give each story an ID (`US-01`), a priority (must, should, could), and acceptance criteria written as observable behavior:

   ```markdown
   ### US-03: Reset a forgotten password
   Priority: must
   - Given a registered email, when the user requests a reset, then a reset message arrives within one minute.
   - Given an unknown email, the screen shows the same confirmation and sends nothing.
   - Given a reset link older than one hour, the user is told it has expired and can request another.
   ```

3. `personas.md`: one short profile per user type, built from research and interview answers only. Mark anything assumed as an assumption.

### Step 9: Self-check and gate

1. Search the PRD for technical terms: framework names, database names, URL paths, table names. Remove them or move them to a note for stage 3.
2. Check that each goal has a number and each story has at least one acceptance criterion.
3. Check that every non-goal named in the interview appears in section 4.
4. Add `last_synced: <commit>` front matter to each document.
5. Write `docs/02-requirements/README.md` with the index, status, and gate result.
6. Present scope, non-goals, and success measures to the user and ask for approval. Record the approval in `docs/DECISIONS.md` and update `.everysprint/state.json`.

## Interview

Ask only what is still open. Questions marked (core) are asked in lite mode too.

1. Who is it for, and what are they doing right before they open it? (core)
2. What problem does it remove, and what do they use today? (core)
3. What is the one thing it must do well on day one? (core)
4. What is explicitly not in the first version? (core)
5. How will we know it worked? Give a number and a date. (core)
6. Who else touches it (administrators, staff, customers of the customer)?
7. What is the deadline, and what is it tied to?
8. What data does it hold, and is any of it sensitive or confidential?
9. Does it make money? How?
10. Does it call an AI model? (core; a yes turns on the AI Engineering track)
11. Does it have an interface people use directly? (core; a yes turns on the Design Engineering track)
12. Which platforms must it run on (web, mobile, both)?

When the AI Engineering track is on, also ask the framing questions in [../tracks/ai-engineering/01-framing.md](../tracks/ai-engineering/01-framing.md).

## Outputs

| File path in project | Contents |
|---|---|
| `docs/DECISIONS.md` | Append-only decision log; open decisions at the top |
| `docs/02-requirements/README.md` | Index of files, status, gate result |
| `docs/02-requirements/prd.md` | The eight PRD sections; product decisions only |
| `docs/02-requirements/user-stories.md` | Stories with IDs, priorities, acceptance criteria |
| `docs/02-requirements/personas.md` | User profiles grounded in evidence |

## Gate

- [ ] The interview is closed, and the closing entry is in `docs/DECISIONS.md`.
- [ ] One direction is chosen; the rejected directions and reasons are logged.
- [ ] Every success measure has a number, a date, and a measurement method.
- [ ] Non-goals are listed.
- [ ] Every user story has acceptance criteria.
- [ ] The PRD contains no endpoints, tables, or library names.
- [ ] Open decisions each have an owner and a "needed by" stage.
- [ ] The user has approved scope, non-goals, and success measures.

## Design Engineering in this stage

On when the project has an interface. The track adds concept ideation: each direction in step 2 is described as an experience as well as a feature set, and the main user journey is sketched in words before any visual work.

Follow [../tracks/design-engineering/02-concept-ideation.md](../tracks/design-engineering/02-concept-ideation.md). No visual style is chosen here. Look and feel are decided in stage 5.

## AI Engineering in this stage

On when the answer to interview question 10 is yes. The track adds the framing decisions: the task the model performs, what a good and a bad output look like, what happens when the model is wrong, and whether a person reviews the output.

Follow [../tracks/ai-engineering/01-framing.md](../tracks/ai-engineering/01-framing.md). Record the answers in `docs/DECISIONS.md`. The PRD states the behavior the user sees, not the model or the prompt.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Document written before the interview closes | No "Interview closed" entry precedes the PRD | Stop, finish the interview, rewrite from the log |
| Questions handed over as a file or a long list | More than four questions in one message, or a questionnaire file | Ask live, in batches of four at most |
| Compound questions | One question contains "and" joining two decisions | Split into two questions |
| Asking what the repository already answers | The answer exists in a manifest, a README, or the research | Read first; state the finding and ask only for confirmation if unsure |
| Technical detail in the PRD | Search finds framework, table, or path names | Move to notes for stage 3 |
| Success measures without numbers | Goals use "better", "more", "fast" | Reopen the question and ask for a number |
| Missing non-goals | Section 4 is empty or vague | Ask what is explicitly out, and list at least three items |
| Invented requirements | A PRD statement has no decision ID or source | Remove it, or ask the user |

## Hand-off

Stage 3 (Architecture and Systems Engineering) needs:

- The approved `prd.md` and `user-stories.md`.
- `docs/DECISIONS.md`, including open decisions marked as needed by stage 3.
- Which tracks are on.
- Any technical notes set aside during the interview.

Continue with [03-architecture-and-systems-engineering.md](https://github.com/kienserapio/everysprint/blob/main/stages/03-architecture-and-systems-engineering.md).
