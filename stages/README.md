# Stages

EverySprint takes a project from idea to growth in nine gated stages. Each stage file is self-sufficient: it lists the inputs, the procedure, the outputs, and the gate that must pass before the next stage starts.

In full mode, the agent loads `WORKFLOW.md` plus the current stage file. In lite mode, it loads `WORKFLOW.md` only; each stage file states what lite mode skips.

## Index

| # | Stage | Command | Gate | File |
|---|---|---|---|---|
| 1 | Discovery | `/every:discover` | Every claim sourced; unknowns listed | [01-discovery.md](01-discovery.md) |
| 2 | Requirements Definition | `/every:define` | User approves scope, non-goals, success measures | [02-requirements-definition.md](02-requirements-definition.md) |
| 3 | Architecture and Systems Engineering | `/every:architect` | User approves architecture; each significant choice has an ADR | [03-architecture-and-systems-engineering.md](03-architecture-and-systems-engineering.md) |
| 4 | Implementation Planning | `/every:plan` | Every task has acceptance checks and fits one agent | [04-implementation-planning.md](04-implementation-planning.md) |
| 5 | Design Engineering | `/every:design` | User approves design system and key screens; contrast passes WCAG 2.2 AA | [05-design-engineering.md](05-design-engineering.md) |
| 6 | Agentic Development | `/every:build` | Typecheck, lint, tests pass; app runs | [06-agentic-development.md](06-agentic-development.md) |
| 7 | Independent Verification and Validation | `/every:verify` | Zero open blockers; docs in sync | [07-independent-verification-and-validation.md](07-independent-verification-and-validation.md) |
| 8 | Deployment Engineering and Operations | `/every:ship` | Monitoring live; rollback tried once | [08-deployment-engineering-and-operations.md](08-deployment-engineering-and-operations.md) |
| 9 | Growth Engineering | `/every:grow` | Baseline metrics recorded before changes | [09-growth-engineering.md](09-growth-engineering.md) |

`/every:run` runs all stages in order, pausing at interviews and gates.

## How the stages relate

- Stages 2, 3, and 5 open with a live interview. No document is written until the interview closes.
- Stages 6 and 7 repeat once per sprint. A sprint is planned in stage 4, built in stage 6, and closed in stage 7.
- Stage 9 loops: each measured period feeds new tasks back to stage 4.

## Tracks

Two tracks add guidance across stages. Every stage file says what each track adds, or states that it adds nothing.

| Track | On when | Entry point |
|---|---|---|
| Design Engineering | The project has an interface | [../tracks/design-engineering/README.md](../tracks/design-engineering/README.md) |
| AI Engineering | The product calls a model | [../tracks/ai-engineering/README.md](../tracks/ai-engineering/README.md) |
