# Changelog

All notable changes to EverySprint are recorded here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added

- `tracks/design-engineering/stress-checks.md`: worst-case data, stable layout, interruptible motion, and keyboard-only checks, with nine prompts.
- Path C in the Refinement step, and matching items in Design Verification.
- Five recommended skills from emilkowalski/skills: `break-ui`, `fix-layout-shift`, `interrupt-ui`, `mobile-native`, `learn-taste`.

### Changed

- The Design Engineering track states that the chosen design system wins over every recommended skill and prompt.

### Fixed

- Skill and command headers are now valid for strict YAML parsers. Descriptions with a colon are quoted, so tools that skipped 13 of the 15 skills can read them all.
- `scripts/check.py` reads front matter as a small, strict subset of YAML and fails on anything a YAML parser would reject or misread. `scripts/test_check.py` covers it.

## [1.0.1] - 2026-12-04

### Fixed

- Links inside each skill's bundled references now resolve: links to files that a skill does not bundle point to this repository on GitHub. The link check now covers `skills/`.
- Motion skills are credited to their MIT-licensed source, emilkowalski/skills.
- One list of project types across the workflow, setup skill, templates, and example.
- Setup writes the correct state file even when it cannot read its bundled templates.
- Every skill states that `references/` is inside the skill's own folder.
- Stage 1 recommends `competitors` everywhere; duplicate headings in generated skills merged.

### Changed

- The README describes support for agents without skills more precisely, pointing to the generic adapter.
- The Claude Code adapter documents the one-time permission prompt for reading plugin files.

## [1.0.0] - 2026-12-03

### Added

- Nine gated stages, from Discovery to Growth Engineering, each with a detailed stage file.
- `WORKFLOW.md`: the complete workflow in one file (lite mode).
- Design Engineering track (nine steps plus principles, motion, interaction feel, and libraries).
- AI Engineering track (ten files, from framing to cost, latency, and observability).
- Fifteen portable skills and commands: `run`, `setup`, the nine stages, `amend`, `sync`, `status`, `next`.
- Twelve subagents, including an independent verifier and a design verifier.
- Templates for every project document, mirroring the project `docs/` layout.
- Adapters for Claude Code, Codex CLI, Gemini CLI, OpenCode, multi-agent teams, and any `AGENTS.md` agent.
- Guides for tool capabilities, model and effort selection, chat style, and recommended skills.
- A filled-in example project.
