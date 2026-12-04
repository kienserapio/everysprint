# Step 2: Concept ideation

Agree on the direction of the product experience before any structure or visuals exist. The user chooses; the agent proposes.

## Purpose

A direction is a short statement of how the product should behave and feel for its users. It is the reference point for every later choice about structure, tone, density, and motion.

This step produces two or three distinct directions, one chosen direction, and a record of why the others were rejected. It does not pick colors or typefaces.

## Runs in

[Stage 2: Requirements Definition](../../stages/02-requirements-definition.md), during or directly after the stage 2 interview.

## Inputs

- `docs/02-requirements/personas.md` from [step 1](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/01-user-research.md).
- `docs/01-discovery/competitors.md`, including the product teardown.
- The draft scope from the stage 2 interview.
- Any existing brand material the user supplies.

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| brainstorming | [obra/superpowers](https://github.com/obra/superpowers) | A structured way to widen options before narrowing |
| grilling | [mattpocock/skills](https://github.com/mattpocock/skills) | Pressure-tests the chosen direction |

## Procedure

1. **Check for an existing direction.** If the project has a brand, a design system, or a supplied design file, the direction largely exists. Summarize it, confirm it with the user, and go to step 6 of this procedure.

2. **Run the interview.** Ask the questions below, one at a time, in chat. Log each answer in `docs/DECISIONS.md` as it is given.

3. **Write two or three directions.** Each direction must differ from the others in a way that changes the product, not only its surface. Use the format under "Direction format".

4. **Test each direction against the personas.** For every persona, state in one line whether the direction helps or hinders the primary task. A direction that hinders a primary task is revised or dropped.

5. **Present the directions.** Show them side by side in a table: principle, tone, density, and trade-off. Recommend one and say why in a sentence.

6. **Let the user choose.** The user picks one direction, or combines parts of two. The agent does not choose on the user's behalf.

7. **Record the result.** Append the chosen direction and the rejected directions, with reasons, to `docs/DECISIONS.md`.

## Interview questions

Ask one question at a time. Skip a question when an earlier answer or an existing brand already settles it.

1. In one sentence, what should a person be able to say about the product after using it once?
2. Which three words describe how it should feel to use? Which three words must never apply?
3. Is the product used in short bursts or long sessions?
4. Should screens be dense with information or sparse? Which persona decides that?
5. How formal is the voice: plain and direct, warm, technical, playful?
6. Is there an existing brand, logo, or design file that must be respected?
7. Which products do your users already know well? Should this one feel familiar to them, or deliberately different?
8. Where is delight welcome, and where would it get in the way?
9. What is the one moment in the product that must feel best?
10. Are there accessibility, language, or device needs that are not negotiable?

Answers are recorded as given. If the user does not know, record "undecided" and carry the question to [step 4](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/04-visual-reference.md).

## Direction format

A direction describes behavior and priorities. It contains no color names, typeface names, or style labels.

```markdown
### Direction <letter>: <short name>

- **Principle:** <one sentence the team can use to settle arguments>
- **Tone of voice:** <how the product speaks>
- **Density:** <sparse | balanced | dense>, because <persona reason>
- **Pace:** <fast and quiet | guided | expressive>
- **Signature moment:** <the one interaction that carries the experience>
- **Trade-off:** <what this direction gives up>
- **Effect on each persona:** <one line per persona>
```

## Outputs

| File path in project | Contents |
|---|---|
| `docs/DECISIONS.md` | Interview answers; the chosen direction in full; each rejected direction with the reason it was rejected |
| `docs/02-requirements/prd.md` | A short "Experience direction" section that states the chosen principle and links to the decision entry |

`docs/DECISIONS.md` is append-only. A later change of direction is a new entry, not an edit.

## Gate checklist

- [ ] The interview answers are logged in `docs/DECISIONS.md`.
- [ ] Two or three directions were written, and they differ in substance.
- [ ] Each direction was tested against every persona's primary task.
- [ ] The user picked the direction.
- [ ] Rejected directions and the reasons are recorded.
- [ ] The chosen direction names no specific color, typeface, or visual style.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Directions differ only in surface | Swapping their names changes nothing in the flows | Rewrite so each has a different principle and trade-off |
| The agent chose the direction | No user decision is logged | Present the table again and wait for the user's answer |
| The direction is a list of adjectives | No principle that could settle a real disagreement | Rewrite the principle as a rule: "When X conflicts with Y, X wins" |
| Visual decisions made too early | The direction names colors, typefaces, or a style | Remove them; they belong to [step 5](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/05-design-system.md) |
| Rejected directions not recorded | The same debate restarts in a later stage | Append them to `docs/DECISIONS.md` with reasons |
| An existing brand was ignored | The direction contradicts supplied brand material | Return to procedure step 1 |
