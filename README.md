<div align="center">

# EverySprint

**An open-source agent kit that takes a project from idea to growth in nine gated stages.**

Skills, commands, and subagents for Claude Code, Codex CLI, Gemini CLI, OpenCode, and any agent that supports Agent Skills or can follow a rules file.

[![CI](https://github.com/kienserapio/everysprint/actions/workflows/ci.yml/badge.svg)](https://github.com/kienserapio/everysprint/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-1.0.1-black.svg)](CHANGELOG.md)

[Quick start](#quick-start) · [How it works](#how-it-works) · [Commands](#commands) · [Stages](#the-nine-stages) · [Install](#install) · [FAQ](#frequently-asked-questions)

</div>

<br>

## What is EverySprint?

EverySprint is an open-source agent kit of skills, commands, and subagents that takes a project from idea to growth in nine gated stages.

It gives an AI coding agent a complete engineering lifecycle to follow: research, requirements, architecture, planning, design, development, independent verification, deployment, and growth. Each stage has a procedure, a set of documents it produces, and a gate that must pass before the next stage begins.

It is built on four ideas:

| Idea | What it means in practice |
|---|---|
| **Skills at every stage** | Each stage names the skills to load, and the agent loads them without being asked. |
| **Interview before writing** | Requirements, architecture, and design start with a live interview. No document is written on guesses. |
| **Gates between stages** | A stage ends only when its gate passes or you waive it. |
| **Independent verification** | Every sprint is checked by a separate agent that did not build it. |

<br>

## Quick start

Install the kit in Claude Code (other tools are under [Install](#install)):

```bash
claude plugin marketplace add kienserapio/everysprint
claude plugin install every@everysprint
```

Then, inside your project:

```text
/every:setup        answer four short questions
/every:run          run the whole lifecycle, pausing at interviews and gates
```

Or run one stage at a time, for example `/every:define` to write a PRD after a short interview.

<br>

## How it works

```mermaid
flowchart LR
    S1["1 Discovery"] --> S2["2 Requirements"]
    S2 --> S3["3 Architecture"]
    S3 --> S4["4 Planning"]
    S4 --> S5["5 Design"]
    S5 --> S6["6 Development"]
    S6 --> S7["7 Verification"]
    S7 -- "fix, next sprint" --> S6
    S7 --> S8["8 Deployment"]
    S8 --> S9["9 Growth"]
    S9 -. "amend" .-> S2
```

1. **Setup** records the project type, mode, tracks, and chat style in `.everysprint/state.json`.
2. **Each stage** loads its skill, reads what earlier stages produced, does its work, and writes its documents into a numbered folder under `docs/`.
3. **At each gate** the agent summarizes what was produced and decided, and waits for your approval.
4. **Stages 6 and 7 repeat per sprint.** A builder agent implements; an independent verifier checks; the builder fixes; the verifier checks again.
5. **Amend and sync** keep the documents true to what was actually built.

### See it run

<img src="docs/assets/every-next.png" alt="Claude Code output of /every:next on a test project: the current gate, what it still needs, and the next command" width="720">

*Real output of `/every:next` in Claude Code on a test project, rendered as an image.*

### Two modes

| Mode | The agent loads | Best for |
|---|---|---|
| **Lite** | [`WORKFLOW.md`](WORKFLOW.md) only: the complete lifecycle in one file | Websites and small builds |
| **Full** | `WORKFLOW.md` plus the detailed file for the current stage and its tracks | Systems, AI products, mobile apps |

<br>

## Commands

| Command | What it does |
|---|---|
| `/every:run` | Runs all stages in order, pausing at every interview and gate |
| `/every:setup` | One-time setup: mode, project type, tracks, chat style |
| `/every:discover` | Stage 1: research the market, users, and feasibility |
| `/every:define` | Stage 2: interview, then write the PRD, user stories, and personas |
| `/every:architect` | Stage 3: interview, then design the system, data model, API, and infrastructure |
| `/every:plan` | Stage 4: break the work into sprints with acceptance checks |
| `/every:design` | Stage 5: interview, then write the design system and UX spec |
| `/every:build` | Stage 6: agents build the current sprint |
| `/every:verify` | Stage 7: an independent agent verifies the sprint |
| `/every:ship` | Stage 8: deploy, monitor, back up, and write the rollback |
| `/every:grow` | Stage 9: baseline, search and AI-answer audits, conversion |
| `/every:amend` | Record a change before building it and update the affected documents |
| `/every:sync` | After iteration, bring the documents back in line with the build |
| `/every:status` | Show the current stage, gates, and open decisions |
| `/every:next` | Show exactly what the next gate still needs |

Command names follow each tool's conventions. See the [adapters](adapters/README.md) for the exact form in your tool.

<br>

## The nine stages

| # | Stage | Produces | Gate |
|---|---|---|---|
| 1 | [Discovery](stages/01-discovery.md) | Research brief, competitors, sources | Every claim is sourced; unknowns are listed |
| 2 | [Requirements Definition](stages/02-requirements-definition.md) | PRD, user stories, personas, decision log | You approve scope, non-goals, and success measures |
| 3 | [Architecture and Systems Engineering](stages/03-architecture-and-systems-engineering.md) | Architecture and technical design, data model, API spec, infrastructure plan, ADRs | You approve the architecture; each significant choice has an ADR |
| 4 | [Implementation Planning](stages/04-implementation-planning.md) | Roadmap, sprint plans, test plan | Every task has acceptance checks and fits one agent |
| 5 | [Design Engineering](stages/05-design-engineering.md) | UX spec, design system, component inventory, motion plan | You approve the design; contrast passes WCAG 2.2 AA |
| 6 | [Agentic Development](stages/06-agentic-development.md) | Code, tests, sprint logs, progress ledger | Typecheck, lint, and tests pass; the app runs |
| 7 | [Independent Verification and Validation](stages/07-independent-verification-and-validation.md) | QA reports | Zero open blockers; documents in sync |
| 8 | [Deployment Engineering and Operations](stages/08-deployment-engineering-and-operations.md) | Deploy, operations, and rollback runbooks | Monitoring is live; rollback has been tried |
| 9 | [Growth Engineering](stages/09-growth-engineering.md) | Growth plan, SEO and AEO audits, baseline metrics | Baseline recorded before any change |

A **sprint** is one build phase: planned in stage 4, built in stage 6, verified in stage 7.

<br>

## Tracks

Tracks are guidance that runs across several stages.

| Track | Switched on when | Covers |
|---|---|---|
| [Design Engineering](tracks/design-engineering/README.md) | The project has an interface | User research, experience architecture, visual reference, design systems, components, interface development, refinement, and design verification. Plus [principles](tracks/design-engineering/principles.md), [motion](tracks/design-engineering/motion.md), [interaction feel](tracks/design-engineering/interaction-feel.md), and a [library catalogue](tracks/design-engineering/libraries.md). |
| [AI Engineering](tracks/ai-engineering/README.md) | The product calls a language model | [Framing](tracks/ai-engineering/01-framing.md), [models and routing](tracks/ai-engineering/02-models-and-routing.md), [prompts](tracks/ai-engineering/03-prompt-engineering.md), [context](tracks/ai-engineering/04-context-engineering.md), [retrieval](tracks/ai-engineering/05-retrieval.md), [tools and agents](tracks/ai-engineering/06-tools-and-agents.md), [structured outputs](tracks/ai-engineering/07-structured-outputs.md), [evals](tracks/ai-engineering/08-evals.md), [guardrails](tracks/ai-engineering/09-guardrails.md), and [cost, latency, and observability](tracks/ai-engineering/10-cost-latency-observability.md). |

The Design Engineering track starts from your project's system, design files, or stated visual direction. A personal system you provide also takes precedence over the bundled [house design system](tracks/design-engineering/house-design-system.md). The house system gives a prompt-only project a starting point when it has no design direction yet, and you can choose a different direction in the design interview.

<br>

## What it produces in your project

Every output lives in your project, in folders numbered by stage:

```text
your-project/
├── AGENTS.md
├── CLAUDE.md
├── progress.md
├── .everysprint/state.json
└── docs/
    ├── README.md               index of every document
    ├── DECISIONS.md            every decision, append-only
    ├── CHANGELOG.md            every amend and sync
    ├── 01-discovery/
    ├── 02-requirements/        prd.md, user-stories.md, personas.md
    ├── 03-architecture/        add.md, tdd.md, data-model.md, api-spec.md, infrastructure.md, adr/
    ├── 04-planning/            roadmap.md, test-plan.md, sprints/
    ├── 05-design/              ux-spec.md, design-system.md, component-inventory.md, motion-plan.md
    ├── 06-development/         conventions.md, sprint-logs/
    ├── 07-verification/        sprint-NN-qa.md, sprint-NN-design-qa.md, screenshots/
    ├── 08-operations/          deploy.md, operations.md, rollback.md
    ├── 09-growth/              growth-plan.md, seo-audit.md, aeo-audit.md, baseline-metrics.md
    └── ai/                     ai-spec.md, prompts/, evals/   (AI track only)
```

Folders are created only when a stage writes to them. Every document starts from a [template](templates/README.md), and every folder has a `README.md` index.

See a complete, filled-in example: [examples/sample-project](examples/sample-project/README.md).

<br>

## Install

| Tool | Install | Status |
|---|---|---|
| **Claude Code** | `claude plugin marketplace add kienserapio/everysprint`<br>`claude plugin install every@everysprint` | Tested |
| **Gemini CLI** | `gemini extensions install https://github.com/kienserapio/everysprint` | From documentation |
| **Codex CLI** | `npx skills add kienserapio/everysprint -a codex` | From documentation |
| **OpenCode** | `npx skills add kienserapio/everysprint -a opencode` | From documentation |
| **Any other agent** | `npx skills add kienserapio/everysprint`, or copy [`WORKFLOW.md`](WORKFLOW.md) into your rules file | From documentation |
| **Multi-agent teams** | Map the stages to role agents | [Guide](adapters/openbot/README.md) |

"From documentation" means the adapter was written from that tool's current documentation and has not yet been tested end to end. Reports are welcome.

Each adapter explains how to install, verify, run a stage, run the independent verifier, and set model and effort in that tool: [adapters](adapters/README.md).

<br>

## Use it to its full capability

| Guide | What it covers |
|---|---|
| [Capabilities](guides/CAPABILITIES.md) | What each tool supports (skills, commands, subagents, hooks, worktrees) and the fallback when it does not |
| [Models and effort](guides/MODELS.md) | Which model tier and reasoning effort to use at each stage |
| [Communication](guides/COMMUNICATION.md) | The focus and standard chat styles |
| [Recommended skills](guides/RECOMMENDED-SKILLS.md) | Third-party skills each stage loads when installed, with their publishers |

In short: plan with your strongest reasoning model at high effort, build with a strong coding model, give mechanical work to a small fast model, and verify with a model from a **different family** than the one that built the code.

<br>

## Chat style versus documents

EverySprint separates how the agent talks from what it writes.

- **Focus style** (default) keeps conversation short: the answer first, one question at a time with a recommended option, progress shown, a summary at every gate. It is designed to be friendly to readers with ADHD.
- **Standard style** uses conventional prose.

Either way, **documents are always complete, formal, and properly structured.**

<br>

## Keeping documents true

Code changes during iteration, and documents drift. Two commands prevent that:

| Command | When | What it does |
|---|---|---|
| `/every:amend` | Before a change | Logs the decision, updates the affected documents, adds the work to a sprint |
| `/every:sync` | After iteration | Compares the build with the documents and reconciles them |

Technical documents follow what was built. **Product and design documents describe intent, so the agent asks before changing them.** The decision log is append-only.

<br>

## Frequently asked questions

### What is an agent kit?

A packaged set of instructions an AI coding agent follows: skills (reusable procedures), commands (entry points you type), subagents (specialized helpers), and templates. EverySprint packages a complete software lifecycle this way.

### Which AI coding tools does EverySprint work with?

Claude Code, Codex CLI, Gemini CLI, and OpenCode have adapters. Any agent that supports Agent Skills can install the skills, and any other agent can follow `WORKFLOW.md` copied into its rules file (see the [generic adapter](adapters/generic/README.md)).

### Do I need to install other skills?

No. Every stage contains complete instructions. Recommended skills from other publishers add depth when installed; see [Recommended skills](guides/RECOMMENDED-SKILLS.md).

### Is EverySprint only for large projects?

No. Lite mode runs the whole lifecycle from one file, and small projects skip stages they do not need. A five-page website takes roughly fifteen questions and five approvals.

### How is it different from prompting an agent directly?

Direct prompting relies on you to remember every step. EverySprint makes the steps explicit: it interviews before writing, records every decision, stops at gates, uses an independent verifier, and keeps documents in sync with the code.

### Does it work for AI products?

Yes. The AI Engineering track adds model selection and routing, prompt and context engineering, retrieval, tools, structured outputs, evaluations, guardrails, and cost and latency monitoring.

### Does it force a design style?

No. It teaches design method and quality bars (hierarchy, spacing, states, responsiveness, WCAG 2.2 AA, motion) and uses your design system.

### Is it safe?

The kit is Markdown and JSON. It ships no hooks, no MCP servers, and nothing that runs automatically. See [SECURITY.md](SECURITY.md).

<br>

## Repository layout

| Path | Contents |
|---|---|
| [`WORKFLOW.md`](WORKFLOW.md) | The complete workflow in one file |
| [`stages/`](stages/README.md) | One detailed file per stage |
| [`tracks/`](tracks/) | Design Engineering and AI Engineering |
| [`skills/`](skills/) | Portable skills, one per command (generated) |
| [`commands/`](commands/) | Command wrappers for Claude Code and Gemini CLI (generated) |
| [`agents/`](agents/) | Twelve subagents: writers, builder, verifiers, operators |
| [`templates/`](templates/README.md) | A template for every project document |
| [`adapters/`](adapters/README.md) | Per-tool install and usage |
| [`guides/`](guides/) | Capabilities, models, communication, recommended skills |
| [`examples/`](examples/sample-project/README.md) | A finished sample project |

<br>

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md), then open an issue or pull request. Please report security problems privately as described in [SECURITY.md](SECURITY.md).

## Acknowledgements

EverySprint draws on public writing about agent design from Anthropic and OpenAI, on the open Agent Skills ecosystem, and on the work of the skill publishers listed in [Recommended skills](guides/RECOMMENDED-SKILLS.md). Sources are cited in the files that use them.

## License

[MIT](LICENSE) © 2026 Kien Serapio
