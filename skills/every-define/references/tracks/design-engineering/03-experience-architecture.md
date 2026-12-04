# Step 3: Experience architecture

Decide what screens exist, how people move between them, and what matters most on each one. This is the structure the visuals will later be applied to.

## Purpose

Most interface problems are structural: a task that takes too many steps, a screen with three competing actions, a dead end after an error. These are cheap to fix on paper and expensive to fix in code.

This step produces the UX spec: a sitemap, user flows, a content hierarchy for each screen, and one primary action per screen.

## Runs in

[Stage 2: Requirements Definition](../../stages/02-requirements-definition.md), after [step 2](02-concept-ideation.md) and before the stage 2 gate.

## Inputs

- `docs/02-requirements/personas.md`, with one primary task per persona.
- The chosen direction in `docs/DECISIONS.md`.
- `docs/02-requirements/prd.md` and `docs/02-requirements/user-stories.md`, in draft or final form.
- The product teardown in `docs/01-discovery/competitors.md`.

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| site-architecture | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | Page hierarchy and navigation planning, mainly for websites |
| prototype | [mattpocock/skills](https://github.com/mattpocock/skills) | A quick throwaway build to test a flow before it is specified |
| grilling | [mattpocock/skills](https://github.com/mattpocock/skills) | Finds gaps and dead ends in a flow |

## Procedure

1. **List the screens.** Start from the tasks, not from features. For every persona task, name the screens needed to finish it. Remove any screen that serves no task.

2. **Draw the sitemap.** Show every screen and how it is reached. Mark which screens need sign-in and which are overlays (dialogs, sheets) and not full screens.

3. **Write one flow per primary task.** Number the steps from entry to completion. For each step record the screen, what the user does, and what the system answers.

4. **Add the unhappy paths.** For each flow, write what happens on: invalid input, no data yet, a failed request, no permission, and no network. Each ends in a way forward, never a dead end.

5. **Count the steps.** Compare the step count with the comparable products from step 1. If the flow is longer, justify it or shorten it.

6. **Set the content hierarchy per screen.** List what the screen shows in order of importance. The first item is what the user came for. Anything below the fifth item needs a reason to be there.

7. **Name one primary action per screen.** It is the action that moves the primary task forward. Other actions are secondary or tertiary. A screen with no action states what it is for (for example, reading).

8. **Decide the navigation model.** State where the user is, where they can go, and how they get back. Location is always visible; see [principles.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/principles.md).

9. **Plan for three widths.** For each screen, note what changes at 360, 768, and 1280 pixels wide: what stacks, what collapses, and what moves into an overlay. Start with the width the main persona uses.

10. **Mark the states that need content.** For each screen, list its loading, empty, error, and success states and what each one says.

11. **Trace every persona task.** Walk each primary and secondary task through the flows. A task that cannot be finished is a gap; fix the flow.

12. **Write the spec.** Use the structure under Outputs. Use a diagram for each flow and a table for each screen.

## Screen entry format

```markdown
### Screen: <name>

- **Reached from:** <screens>
- **Serves:** <persona and task>
- **Primary action:** <verb phrase>
- **Secondary actions:** <list>

| Order | Content | Why it is here |
|---|---|---|
| 1 | <what the user came for> | <reason> |
| 2 | <next> | <reason> |

| State | What the screen shows |
|---|---|
| Loading | <skeleton of the final layout> |
| Empty | <what belongs here, and the first action> |
| Error | <what happened, and what to do next> |
| Success | <confirmation, and the next step> |

**Width notes:** 360: <...>. 768: <...>. 1280: <...>.
```

Flows are drawn as diagrams. Mermaid is a good default because it lives in the Markdown file:

```mermaid
flowchart LR
  A[Entry screen] --> B[Fill form]
  B -->|valid| C[Confirmation]
  B -->|invalid| D[Inline error] --> B
```

## Outputs

| File path in project | Contents |
|---|---|
| `docs/05-design/ux-spec.md` | Sitemap; navigation model; one flow per primary task with unhappy paths; one screen entry per screen; a task trace table |
| `docs/05-design/README.md` | Folder index listing the UX spec and its status |
| `docs/DECISIONS.md` | Any structural decision that had a real alternative, with the reason |

The UX spec lives in the stage 5 folder because stages 5 to 7 read it. It is written and approved in stage 2.

## Gate checklist

- [ ] Every screen serves at least one persona task.
- [ ] Every primary task has a numbered flow from entry to completion.
- [ ] Every flow has unhappy paths, and none ends in a dead end.
- [ ] Every screen has a content hierarchy and exactly one primary action.
- [ ] Every screen lists its loading, empty, error, and success states.
- [ ] Width notes exist for 360, 768, and 1280.
- [ ] The task trace shows that every persona task can be finished.
- [ ] The spec contains no colors, typefaces, or styling.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Screens derived from features | A screen that no task passes through | Remove it or attach it to a task |
| Several primary actions on one screen | Two or more actions with equal weight in the entry | Choose one; demote the rest |
| Only the happy path is specified | No error, empty, or offline branch in the flow | Complete procedure step 4 |
| A dead end | A flow step with no outgoing arrow that is not completion | Add a way forward or back |
| The flow is longer than the alternatives | The step count exceeds the teardown without a reason | Merge steps, add defaults, or defer optional input |
| Desktop-only thinking | Width notes are empty for 360 | Decide what stacks and what collapses |
| Styling crept in | The spec names colors or typefaces | Move them to [step 5](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/05-design-system.md) |
