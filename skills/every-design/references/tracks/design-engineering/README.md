# Design Engineering track

The Design Engineering track is the cross-stage guidance an agent follows whenever a project has an interface. It defines a method, a set of rules, and quality bars. It does not define a look.

Design is for the user first and the look second. Steps 1 to 3 decide whether the product works for people. Steps 4 to 6 decide how it looks. Steps 7 to 9 build it and prove it.

## What this track is not

The track is look-agnostic. It never prescribes a color, a typeface, or a visual style.

Every visual decision comes from the project's own design system. This track only says what a design system must contain, how it is applied, and how the result is checked.

## The nine steps

The steps run across five lifecycle stages. Each step has one output and one gate.

| Step | Runs in stage | Output | Gate | File |
|---|---|---|---|---|
| 1. User research | [1 Discovery](https://github.com/kienserapio/everysprint/blob/main/stages/01-discovery.md) | `docs/02-requirements/personas.md`, product teardown in `docs/01-discovery/competitors.md` | Every persona has one primary task | [01-user-research.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/01-user-research.md) |
| 2. Concept ideation | [2 Requirements Definition](https://github.com/kienserapio/everysprint/blob/main/stages/02-requirements-definition.md) | Chosen and rejected directions in `docs/DECISIONS.md` | The user picks the direction | [02-concept-ideation.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/02-concept-ideation.md) |
| 3. Experience architecture | [2 Requirements Definition](https://github.com/kienserapio/everysprint/blob/main/stages/02-requirements-definition.md) | `docs/05-design/ux-spec.md` | Every persona task can be finished in the flows | [03-experience-architecture.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/03-experience-architecture.md) |
| 4. Visual reference | [5 Design Engineering](../../stages/05-design-engineering.md) | Reference board in `docs/05-design/references/` | Every reference states what to take from it | [04-visual-reference.md](04-visual-reference.md) |
| 5. Design system | [5 Design Engineering](../../stages/05-design-engineering.md) | `docs/05-design/design-system.md`, `docs/05-design/motion-plan.md` | The user approves it; contrast passes WCAG 2.2 AA | [05-design-system.md](05-design-system.md) |
| 6. Component and library selection | [5 Design Engineering](../../stages/05-design-engineering.md) | `docs/05-design/component-inventory.md` | No component without a source; no library default colors or fonts | [06-component-and-library-selection.md](06-component-and-library-selection.md) |
| 7. Interface development | [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Working interface, screenshots at three widths | Matches the references and the tokens; all states present | [07-interface-development.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/07-interface-development.md) |
| 8. Refinement | [6 Agentic Development](https://github.com/kienserapio/everysprint/blob/main/stages/06-agentic-development.md) | Refined interface, updated motion plan | Nothing animates that is used 100 or more times a day | [08-refinement.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/08-refinement.md) |
| 9. Design verification | [7 Independent Verification and Validation](https://github.com/kienserapio/everysprint/blob/main/stages/07-independent-verification-and-validation.md) | `docs/07-verification/sprint-NN-design-qa.md` | Zero open blockers | [09-design-verification.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/09-design-verification.md) |

Stages 3, 4, 8, and 9 have no track step. They still honor the outputs: the architecture respects the UX spec, sprints schedule interface work, and growth changes follow the design system.

## Reference files

These five files hold the rules that the step files point to. Steps 5 to 9 depend on them.

| File | Contents |
|---|---|
| [principles.md](principles.md) | Hierarchy, spacing, words, layout, states, responsiveness, accessibility, indicators, visualization, content |
| [motion.md](motion.md) | When to animate, duration ranges, easing, physicality, springs, performance, reduced motion |
| [interaction-feel.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/interaction-feel.md) | Feedback on hover, press, and success; sound and haptics; thresholds and restraint |
| [stress-checks.md](https://github.com/kienserapio/everysprint/blob/main/tracks/design-engineering/stress-checks.md) | Worst-case data, stable layout, interruptible motion, keyboard-only use; prompts for each |
| [libraries.md](libraries.md) | A neutral catalog of component, motion, and icon libraries by need |

## How the track switches on

The track is on whenever the project has an interface: a website, a web app, a mobile app, a desktop app, or an extension with visible screens.

The track is off for projects with no interface, such as a library, a command-line tool with plain output, or a background service.

1. The agent decides in stage 1 whether the project has an interface, and records the answer in `docs/DECISIONS.md`.
2. In full mode, each stage command loads the stage file plus the track step files that run in that stage.
3. Each stage file has a section named "Design Engineering in this stage" that links back to the steps above.
4. In lite mode the agent loads `WORKFLOW.md` only. Open a step file directly when a task needs it.

If an interface is added to a project later, turn the track on and run steps 1 to 3 before any screen is built.

## Design system source order

The agent never invents a look when one already exists. It uses the first source in this list that is available.

| Order | Source | What the agent does |
|---|---|---|
| 1 | The project's own design system, or a supplied design file such as a Figma file | Read it, extract its tokens, and record them in `docs/05-design/design-system.md`. Fill gaps only, and ask before filling them. |
| 2 | The user's personal design system, if they have one | Ask where it lives, read it, and adapt only what the project needs. |
| 3 | Neither exists | Run the interview in [05-design-system.md](05-design-system.md) and create one. |

The source that was used is recorded in `docs/DECISIONS.md`.

The chosen design system also wins over every recommended skill and prompt. A skill may find a problem; the design system decides how the fix looks.

## Roles

| Step | Kit subagent that leads |
|---|---|
| 1 | researcher |
| 2, 3 | ux-writer |
| 4, 5, 6 | design-system-writer |
| 7, 8 | sprint-executor |
| 9 | design-verifier |

The design-verifier is an independent verifier. It runs with fresh context, reports findings, and never fixes them.

## Recommended skills

Each step file lists recommended skills from other publishers. They are loaded if installed and are never required.

Every step file contains full instructions, so the track works with none of them installed. The full list is in [RECOMMENDED-SKILLS.md](https://github.com/kienserapio/everysprint/blob/main/guides/RECOMMENDED-SKILLS.md).

## Project files the track produces

```text
docs/
  DECISIONS.md                         direction, design system source, deviations
  01-discovery/competitors.md          product teardown (step 1)
  02-requirements/personas.md          personas and primary tasks (step 1)
  05-design/
    README.md                          index, status, gate result
    ux-spec.md                         sitemap, flows, screen hierarchy (step 3)
    references/                        reference board (step 4)
    design-system.md                   tokens and rules (step 5)
    motion-plan.md                     what animates and how (steps 5 and 8)
    component-inventory.md             need, component, source, restyle (step 6)
  07-verification/
    sprint-NN-design-qa.md             design verification report (step 9)
    screenshots/                       evidence at 360, 768, 1280 (steps 7 and 9)
```

The design system describes intent. After the user approves it, it is never changed without asking the user.
