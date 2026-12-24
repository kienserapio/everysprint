# Stage 5: Design Engineering

Design Engineering decides how the product looks, reads, and moves before interface code is written. The agent interviews the user, gathers visual references, establishes the design system, selects components and libraries, specifies the key screens and a motion plan, and gets sign-off. This file is the entry point to the Design Engineering track; the track files hold the depth.

## Purpose

- Give builders a design system and screen specifications, so interface decisions are not made ad hoc in code.
- Give the user a design system grounded in their project, with a starting point when they leave the visual direction open.
- Settle accessibility at the source: colors, type sizes, and targets pass before anything is built on them.

The project's style and the user's visual direction take precedence. A project with no design direction starts from the kit's house design system.

## When to run

Run this stage when:

- The project has an interface that people use directly, and stage 3 has passed its gate.
- A later sprint introduces screens or components the design system does not yet cover.

Entry conditions:

- The PRD, the user stories, and the screen map from stage 3 exist.
- The roadmap exists, at least as a draft, so key screens can be picked from the earliest sprints.

Skip the stage when the project has no interface (a library, an API, a script). Record the skip in `docs/DECISIONS.md`.

Lite mode writes less:

- One file, `docs/05-design/design-system.md`, with tokens, the component list, and short notes on the key screens.
- `ux-spec.md`, `component-inventory.md`, `motion-plan.md`, and `references/` are not created.
- The interview covers the core questions only. The contrast check is never skipped.

## Inputs

| Input | Where it comes from | Required |
|---|---|---|
| PRD, user stories, personas | `docs/02-requirements/` | Yes |
| Screen map, front-end ADRs | `docs/03-architecture/` | Yes |
| Roadmap | `docs/04-planning/roadmap.md` | Yes, draft is enough |
| Existing design tokens, theme files, components | The repository | If present |
| Brand material: logo, guide, design files, a personal design system | The user | If offered |
| User research findings | `docs/01-discovery/research-brief.md` | If present |

## Roles

| Role | Kit subagent | Responsibility |
|---|---|---|
| Lead | `design-system-writer` | Runs the interview, finds or creates the design system, checks contrast |
| Lead for screens | `ux-writer` | Writes the UX specification and the motion plan |
| Check | `design-verifier` | Independently checks tokens and key screens against the rules before sign-off |
| Approver | The user | Answers the interview and approves the design system and key screens |

## Recommended skills

Recommended skills (load if installed). The procedure below is complete without them.

| Skill | Publisher | What it adds |
|---|---|---|
| `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | A reference of styles, palettes, and interface guidelines to draw options from |
| `shadcn` | [shadcn/ui](https://github.com/shadcn-ui/ui) | Component discovery and usage when that component foundation is chosen |
| `apple-design` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Guidance on physical, gesture-aware interaction and motion |
| `animation-vocabulary` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Shared terms for describing motion |
| `find-animation-opportunities` | [emilkowalski/skills](https://github.com/emilkowalski/skills) | A routine for locating where motion helps |
| `web-design-guidelines` | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | A checklist of web interface guidelines |
| `unslop-ui` | [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | Help spotting generic, default-looking interface output |

These skills offer options and checks. They do not choose the project's style; the user does.

## Procedure

### Step 1: Read first

1. Read `WORKFLOW.md`, this file, and [../tracks/design-engineering/README.md](../tracks/design-engineering/README.md).
2. Read [../tracks/design-engineering/principles.md](../tracks/design-engineering/principles.md). Its rules apply to every later step.
3. Read the PRD, the personas, the screen map, and the roadmap.
4. Search the repository for existing design material: token files, theme configuration, global styles, a component folder, a design document.
5. Note what exists. An existing system is used, not replaced.

### Step 2: Find the design system source

Follow the [design system source order](../tracks/design-engineering/05-design-system.md#source-order). Check the repository, the decision log, and the current prompt for design material or a stated visual direction.

If all three leave the visual direction open, use the [house design system](../tracks/design-engineering/house-design-system.md) as the starting point. A prompt that only describes what to build is enough to select this fallback. If the user gives a different direction during the interview, follow it and resolve open choices with them.

Record the source in `docs/DECISIONS.md`. The design interview and approval gate still apply.

### Step 3: Interview

1. Use the stage 2 protocol: live in chat, one decision per question, two to four options with the recommended one first, batches of four at most.
2. Ask only the questions in the Interview section that reading did not answer.
3. Append each answer to `docs/DECISIONS.md`.
4. Close the interview with a summary and a confirmation before writing any document.

### Step 4: Visual reference

1. Collect the references the user named, and what to take from each: layout, density, typography, color use, tone, motion.
2. Collect the reference that feels wrong, and why. It defines the boundary.
3. For each reference, write what is being borrowed as a principle, not a copy: "dense tables with generous row height", not "make it look like this site".
4. Save notes and any user-supplied images in `docs/05-design/references/`. Do not download or redistribute copyrighted assets; link to them.
5. Summarize the direction in five lines and confirm it with the user.

Depth: [../tracks/design-engineering/04-visual-reference.md](../tracks/design-engineering/04-visual-reference.md).

### Step 5: Design system

Write `docs/05-design/design-system.md`. It defines tokens as named values; components and screens refer to tokens, never to raw values.

| Section | Contents |
|---|---|
| Foundations | The direction in a few lines; who it is for; what it avoids |
| Color | Semantic roles (background, surface, text, muted text, border, accent, success, warning, danger), each with light and dark values if both themes are in scope |
| Typography | Families, a type scale with size, line height, and weight for each step, and where each step is used |
| Spacing and layout | One spacing scale, the grid, breakpoints at least at 360, 768, and 1280 px, maximum content widths |
| Shape and depth | Radii, borders, shadows or elevation levels |
| Iconography and imagery | One icon set, sizes, and how images are treated |
| States | The look of default, hover, focus, active, disabled, loading, error, empty, and success |
| Content rules | Voice, capitalization, how errors and empty states are worded |
| Accessibility | Contrast results, focus indicator, minimum target size, reduced-motion behavior |

Then check contrast:

1. Compute the contrast ratio for every text and background pair the system allows, in every theme.
2. Normal text needs at least 4.5:1. Large text, and the visual boundaries of interface components and focus indicators, need at least 3:1. These thresholds come from [WCAG 2.2](https://www.w3.org/TR/WCAG22/) level AA.
3. Record the results as a table in the Accessibility section: pair, ratio, pass or fail.
4. Change any failing token and recompute. A failing pair is never left for the builder.
5. Set the minimum pointer target at 24 by 24 CSS pixels or larger, as WCAG 2.2 AA requires; choose larger for touch-first products.

Depth: [../tracks/design-engineering/05-design-system.md](../tracks/design-engineering/05-design-system.md).

### Step 6: Component and library selection

1. List every component the screens in the first sprints need. Start from the screen map.
2. For each component, decide: use from the chosen component foundation, compose from existing components, or build custom.
3. Prefer what the stack ADRs already chose. A new interface library is a significant choice and needs an ADR.
4. Check each candidate library's current documentation for maintenance status, accessibility behavior, license, and bundle cost. Do not rely on memory.
5. Write `docs/05-design/component-inventory.md`:

   ```markdown
   | Component | Source | Variants | States required | Used on | Notes |
   |---|---|---|---|---|---|
   | Button | Component foundation | primary, secondary, quiet, danger | default, hover, focus, active, disabled, loading | all screens | Icon-only variant needs a label |
   ```

6. Every component lists all its required states. A component without a state list is not ready to build.

Depth: [../tracks/design-engineering/06-component-and-library-selection.md](../tracks/design-engineering/06-component-and-library-selection.md).

### Step 7: Key screens

1. Pick the key screens: the ones in the first sprint, plus the one or two that define the product's character. Usually three to six.
2. Write `docs/05-design/ux-spec.md`. For each key screen give:
   - The one action the screen exists for.
   - The layout at 360, 768, and 1280 px, as a described structure or a simple wireframe.
   - The components used, by name from the inventory.
   - Every state: loading, empty, error, partial, and success, with the exact wording.
   - Keyboard order and focus behavior.
   - What happens on each interaction, and where it leads.
3. Add the navigation model and the main flows, linking the screen map from stage 3.
4. If the environment allows, build a static preview of the key screens using the tokens, so the user approves something visible. Mark it as a preview, not production code.

### Step 8: Motion plan

1. Decide the role of motion from the interview answer: quiet and functional, or expressive.
2. Write `docs/05-design/motion-plan.md`:
   - Motion tokens: a small set of durations and easing curves, named.
   - A table of moments: what moves, when, which tokens it uses, and the reason it helps the user.
   - What never animates.
   - Reduced-motion behavior for every entry.
3. Every animation has a stated purpose: feedback, orientation, or continuity. Decoration alone is not a purpose.

Depth: [../tracks/design-engineering/motion.md](../tracks/design-engineering/motion.md).

### Step 9: Independent check and sign-off

1. Give the `design-verifier` the design system, the inventory, the UX specification, and the principles file. It reports; it does not edit.
2. It checks: contrast table complete and passing, every component has states, every key screen has all states and three widths, tokens are used instead of raw values, the motion plan has reduced-motion entries.
3. Fix what it reports, then have it check again.
4. Add `last_synced: <commit>` front matter to each document.
5. Write `docs/05-design/README.md` with the index, status, and gate result.
6. Present the design system summary and the key screens to the user and ask for approval. Record it in `docs/DECISIONS.md` and update `.everysprint/state.json`.

After sign-off, the design system describes intent. It is never changed without asking the user.

## Interview

Questions marked (core) are asked in lite mode too.

1. Confirm the design source if it is unresolved. If the project has no visual direction, show the house system as the starting point and let the user choose a different direction. (core)
2. Is there a design file, logo, or brand guide?
3. Name three sites or apps that feel right, and what to take from each. (core)
4. Name one that feels wrong, and why.
5. Who are the users, and how comfortable are they with software?
6. Which device comes first? (core)
7. What is the one action each main screen exists for? (core)
8. Calm and quiet, or playful with sound and motion?
9. Light theme, dark theme, or both?
10. Is any content, imagery, or copy already written?

## Outputs

| File path in project | Contents |
|---|---|
| `docs/05-design/README.md` | Index of files, status, gate result |
| `docs/05-design/design-system.md` | Tokens, states, content rules, contrast results |
| `docs/05-design/ux-spec.md` | Navigation, flows, key screens with all states and three widths |
| `docs/05-design/component-inventory.md` | Components, sources, variants, required states |
| `docs/05-design/motion-plan.md` | Motion tokens, moments, reduced-motion behavior |
| `docs/05-design/references/` | Reference notes and user-supplied images |

Starting points are in [../templates/05-design/](../templates/05-design/).

## Gate

- [ ] The interview is closed and logged, including which design system source was used.
- [ ] Every allowed text and background pair passes WCAG 2.2 AA contrast, with results recorded.
- [ ] Every component in the inventory lists its required states.
- [ ] Every key screen specifies loading, empty, error, and success states at 360, 768, and 1280 px.
- [ ] The motion plan gives a purpose and a reduced-motion behavior for every entry.
- [ ] The design verifier's report has no open blockers.
- [ ] The user has approved the design system and the key screens.

## Design Engineering in this stage

This stage is the core of the track. Read the track files for depth:

| Work | Track file |
|---|---|
| Visual reference | [../tracks/design-engineering/04-visual-reference.md](../tracks/design-engineering/04-visual-reference.md) |
| Design system | [../tracks/design-engineering/05-design-system.md](../tracks/design-engineering/05-design-system.md) |
| Component and library selection | [../tracks/design-engineering/06-component-and-library-selection.md](../tracks/design-engineering/06-component-and-library-selection.md) |
| Quality rules that apply throughout | [../tracks/design-engineering/principles.md](../tracks/design-engineering/principles.md) |
| Motion | [../tracks/design-engineering/motion.md](../tracks/design-engineering/motion.md) |
| Library reference | [../tracks/design-engineering/libraries.md](../tracks/design-engineering/libraries.md) |

Track files 01 to 03 feed this stage from stages 1 to 3. Files 07 to 09 continue the work in stages 6 and 7.

## AI Engineering in this stage

On when the product calls a model. The track adds no document here, but AI features need their own states in the UX specification: waiting or streaming, partial output, low-confidence or refused output, failure, and how the user corrects or retries.

Design those states from the behavior decided in [../tracks/ai-engineering/01-framing.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/01-framing.md) and the limits in [../tracks/ai-engineering/09-guardrails.md](https://github.com/kienserapio/everysprint/blob/main/tracks/ai-engineering/09-guardrails.md).

## Common failure modes

| Failure | How to detect | Fix |
|---|---|---|
| The agent's default look applied | Tokens match no reference, brand, or interview answer | Return to step 2; trace every token to a source or a user choice |
| Existing system replaced | The repository had tokens and the new document ignores them | Document the existing system and fill gaps only |
| Contrast left for later | The contrast table is missing or has failing rows | Fix the tokens now and recompute |
| Happy-path screens only | A key screen has no empty, error, or loading state | Specify every state with wording |
| Raw values in specifications | Hex colors or pixel values appear in `ux-spec.md` | Replace with token names; add a token if one is missing |
| References copied, not interpreted | The notes say "like this site" with no principle | Write what is borrowed and why |
| Motion as decoration | A motion entry has no purpose or reduced-motion behavior | Give it a purpose, or remove it |
| Library added without a decision | The inventory names a library with no ADR | Write the ADR, or use what the stack already has |

## Hand-off

Stage 6 (Agentic Development) needs:

- `design-system.md`, as the single source of tokens.
- `component-inventory.md` and `ux-spec.md`, referenced by each interface task.
- `motion-plan.md`.
- Any new ADRs for interface libraries.

Stage 4 finalizes its interface tasks against these documents. Continue with [06-agentic-development.md](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md).
