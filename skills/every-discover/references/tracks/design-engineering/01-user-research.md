# Step 1: User research

Find out who uses the product, in what situation, and what they come to do. Everything later in the track is judged against these answers.

## Purpose

A screen cannot be judged as good or bad until someone has said who it is for and what that person is trying to finish.

This step produces a small set of personas, one primary task per persona, and a teardown of comparable products. It produces no visuals.

## Runs in

[Stage 1: Discovery](../../stages/01-discovery.md), alongside the general research for that stage.

The persona file is written into the stage 2 folder because stage 2 owns and approves it. Step 1 drafts it; the user confirms it during the stage 2 interview.

## Inputs

- The project idea, in the user's own words.
- Anything the user already knows about their users: interviews, support messages, analytics, reviews.
- `docs/01-discovery/research-brief.md`, if stage 1 research has started.
- Names of comparable products, if the user has any in mind.

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| research | [mattpocock/skills](https://github.com/mattpocock/skills) | A structured way to gather and cite sources |
| grilling | [mattpocock/skills](https://github.com/mattpocock/skills) | Pressure-tests assumptions about who the user is |

## Procedure

1. **Collect what is known.** Read every input. List each statement about users and mark it as evidence (it has a source) or assumption (it does not).

2. **Describe the context of use.** For each kind of user, answer these in one line each:
   - Who are they, and what is their role?
   - Where are they when they use the product (desk, on the move, on site, at home)?
   - On what device and screen size?
   - How technical are they?
   - How often do they use it: many times a day, daily, weekly, rarely?
   - What limits apply: slow network, one hand, glare, assistive technology, a second language?

3. **Write the tasks.** List what each kind of user comes to do. Phrase each as a job: "When (situation), I want to (action), so that (outcome)."

4. **Pick one primary task per persona.** The primary task is the one the product fails without. Other tasks are listed as secondary.

5. **Limit the set.** Keep two to four personas. Merge personas that share a primary task and a context. A persona that nobody can describe in evidence is removed or marked as an assumption.

6. **Tear down three to five comparable products.** For each one record:
   - What the primary task looks like there, step by step.
   - How many steps it takes to finish.
   - What works well, with a screenshot or link.
   - What gets in the way.
   - What the project should take from it, and what it should avoid.

7. **Note frequency of use.** Record how often each task is performed. Step 8 uses this to decide what may animate; see [motion.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/motion.md).

8. **List unknowns.** Write down every question the research could not answer. Unknowns are carried into the stage 2 interview.

9. **Write the files.** Use the structure under Outputs. Every claim carries a source or the word "assumption".

## Persona format

Keep each persona short. A persona is a working tool, not a character sketch.

```markdown
## Persona: <role name>

- **Context:** <where, device, frequency>
- **Technical level:** <low | medium | high>
- **Primary task:** When <situation>, I want to <action>, so that <outcome>.
- **Secondary tasks:** <list>
- **Constraints:** <network, accessibility, language, time pressure>
- **Evidence:** <source links, or "assumption">
```

Do not add invented names, ages, photos, or hobbies. They add no information and suggest evidence that does not exist.

## Outputs

| File path in project | Contents |
|---|---|
| `docs/02-requirements/personas.md` | Two to four personas, each with context, one primary task, secondary tasks, constraints, and evidence |
| `docs/01-discovery/competitors.md` | A product teardown section: three to five comparable products, the task flow in each, what to take, what to avoid |
| `docs/01-discovery/sources.md` | Every source used in the personas and the teardown |
| `docs/01-discovery/research-brief.md` | An "Unknowns about users" list |

## Gate checklist

- [ ] There are two to four personas, and none duplicates another.
- [ ] Every persona has exactly one primary task.
- [ ] Every persona states device, context, and frequency of use.
- [ ] Every claim has a source or is marked as an assumption.
- [ ] Three to five comparable products are torn down, each with something to take and something to avoid.
- [ ] Unknowns are listed.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Personas invented from nothing | No evidence line, or every line reads "assumption" | Mark them as assumptions openly and add the questions to the stage 2 interview |
| A persona with several primary tasks | The word "and" in the primary task | Split the persona, or demote all but one task to secondary |
| The teardown lists features, not flows | No step count per task | Walk the primary task in each product and count the steps |
| Too many personas | More than four, or two that share a task and context | Merge until each persona changes a design decision |
| Device and context missing | Step 3 cannot say which width to design first | Return to procedure step 2 and answer every line |
| Research describes the buyer, not the user | The persona never touches the interface | Add the person who actually operates the product |
