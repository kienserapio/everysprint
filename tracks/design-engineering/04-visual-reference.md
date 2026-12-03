# Step 4: Visual reference

Collect concrete examples of what the interface should and should not look like. Words about visuals are ambiguous; artifacts are not.

## Purpose

"Clean", "modern", and "premium" mean something different to every person and every model. A screenshot means one thing.

This step produces a reference board: a small set of artifacts, each annotated with what to take from it, plus a "never" list. The board is the evidence the design system is built from in [step 5](05-design-system.md).

## Runs in

[Stage 5: Design Engineering](../../stages/05-design-engineering.md), as its first step.

## Inputs

- The chosen direction in `docs/DECISIONS.md`.
- `docs/05-design/ux-spec.md`.
- `docs/02-requirements/personas.md`.
- Any design file, brand material, or existing interface the user supplies.
- The product teardown in `docs/01-discovery/competitors.md`.

## Recommended skills

Load if installed. The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| animation-vocabulary | [adrianabelarde/design-exploration](https://github.com/adrianabelarde/design-exploration) | Precise names for motion, so a motion reference can be described exactly |
| ui-ux-pro-max | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | A broad catalog of interface patterns to compare references against |

## Rules for references

1. **Give artifacts, not adjectives.** A reference is a screenshot, a sketch, a recording, a live URL with a named section, or a design frame exported as SVG. A sentence of adjectives is not a reference.

2. **If the intention is spatial, draw it.** Layout, proportion, alignment, and grouping are described poorly in prose. A rough box sketch on paper, photographed, is better than a paragraph.

3. **Every reference states what to take from it.** One reference rarely applies as a whole. Name the part: the density of a table, the rhythm of a form, the way a sheet opens.

4. **Every reference states what to leave.** Say what must not be carried over, so the reference is not copied wholesale.

5. **Keep a "never" list.** Things the interface must not do are as useful as things it should. Each entry has an example or a plain description.

6. **Prefer few and specific.** Five to twelve annotated references are enough. Fifty unannotated screenshots are noise.

7. **References inform; they are not copied.** Take structure, proportion, and behavior. Never reproduce another product's brand, artwork, or wording.

## Procedure

1. **Apply the source order.** If the project has its own design system or a supplied design file, that is the primary reference. Export its key frames and record them first. See the source order in the [track README](README.md).

2. **Ask the questions below.** One at a time, in chat. Log the answers in `docs/DECISIONS.md`.

3. **Collect candidates by category.** Aim to cover each category that the UX spec needs:
   - Layout and density.
   - Typography and reading rhythm.
   - Color use and contrast.
   - Components the product relies on (tables, forms, navigation, cards).
   - Motion and interaction, as recordings or live links.
   - Tone of written content.

4. **Capture each one as a file.** Save a screenshot, SVG, or recording into `docs/05-design/references/`. Use lowercase, hyphenated names that say what the file shows, such as `table-density.png`. Record the source URL and the capture date.

5. **Draw what is spatial.** For each key screen in the UX spec where layout matters, produce a rough sketch or a low-fidelity frame. Save it with the board.

6. **Annotate.** For every reference, write what to take, what to leave, and which screen or component it informs.

7. **Write the "never" list.** Combine what the user said must never apply (step 2 interview), the "avoid" notes from the teardown, and anything rejected while collecting.

8. **Look for conflicts.** Two references that pull in opposite directions must be resolved now. Ask the user which wins, and record it.

9. **Review with the user.** Walk the board in order. Remove anything the user does not recognize as right.

## Interview questions

Ask one at a time. Skip any that a supplied design system already answers.

1. Is there an existing design system, design file, or live product this must match?
2. Do you have a personal design system or a past project whose look you want to reuse?
3. Which two or three interfaces do you consider well made? What exactly about each?
4. Which interfaces do you dislike? What exactly about each?
5. For the main screen, can you sketch where things go, even roughly?
6. Is there a motion or interaction you have seen that you want here? Can you share a link or a recording?
7. What must this interface never look like or do?

## Board index format

`docs/05-design/references/README.md` is the index. One row per reference.

```markdown
| File | Source and date | Take | Leave | Informs |
|---|---|---|---|---|
| `table-density.png` | <URL>, captured <date> | Row height and column alignment | Its color use | Orders list |
| `main-layout-sketch.svg` | Sketch by the user | Two-column split and where the primary action sits | Nothing | Dashboard |

## Never

- <thing the interface must not do>, for example <description or file>
```

## Outputs

| File path in project | Contents |
|---|---|
| `docs/05-design/references/` | Five to twelve reference files: screenshots, sketches, exported SVG frames, recordings |
| `docs/05-design/references/README.md` | The board index (file, source, take, leave, informs) and the "never" list |
| `docs/DECISIONS.md` | Interview answers and any conflict between references that the user resolved |

## Gate checklist

- [ ] Every reference is an artifact, not a description.
- [ ] Every reference states what to take from it.
- [ ] Every reference states what to leave and which screen or component it informs.
- [ ] Spatial intentions for key screens are drawn.
- [ ] A "never" list exists and has at least three entries.
- [ ] Conflicts between references are resolved and recorded.
- [ ] Source and capture date are recorded for every external reference.

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| Adjectives in place of artifacts | The board has prose entries with no file | Replace each with a screenshot, sketch, or exported frame |
| Unannotated screenshots | The "Take" column is empty | Annotate or remove |
| One reference copied whole | The design system reproduces a single product | Add references for other categories and state what to leave |
| Layout described in words | A paragraph explains where things go | Draw it |
| No "never" list | Rejected ideas return in step 7 | Write the list from the interview and the teardown |
| Conflicting references | Two entries inform the same component with opposite takes | Ask the user which wins and record it |
| A supplied design file ignored | The board contains only outside references | Apply the source order first |
