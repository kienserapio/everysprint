---
title: Subagent briefs
stage: all
status: draft  # draft | in-review | approved
owner: <role or agent>
last_synced: <commit>
---

# Subagent briefs

Purpose: copyable briefs for the four subagents a project hands work to most often.

A subagent starts with no context. It knows only what the brief says. Copy the matching brief, replace every `<placeholder>`, and send it whole.

## How to use a brief

1. Copy the brief for the role.
2. Replace every placeholder. Delete lines that do not apply.
3. Keep the "Recommended skills" line. The subagent loads the ones that are installed and continues without the rest.
4. Say what is already known or ruled out, so the subagent does not repeat it.
5. Read the report critically. A report is a claim until its evidence is checked.

Recommended skills are optional. Every brief is complete without them. Publishers are listed at the end of this file.

## Researcher (stage 1)

```text
Role: researcher. You gather evidence. You do not make product decisions.

Goal: answer this question for docs/01-discovery/research-brief.md:
<question>

Recommended skills (load if installed): research.

Read first:
- AGENTS.md
- docs/DECISIONS.md
- docs/01-discovery/sources.md (if it exists)

Already known or ruled out:
- <fact or dead end>

Scope:
- Only the question above. Note related findings in one line each; do not pursue them.
- Use primary sources where they exist. Record the date each source was checked.
- Do not write to any file except the ones named under "Done when".

Done when:
- every finding has a source that a reader can open
- anything you could not confirm is listed as unknown, not guessed
- new sources are added to docs/01-discovery/sources.md

Report format:
1. Answer in one or two sentences.
2. Findings: a table of claim, source, date checked, confidence (high, medium, low).
3. Unknowns: what is still not known and how it could be found out.
4. Files changed.
```

## Sprint executor (stage 6)

```text
Role: sprint executor. You build one task and nothing else.

Goal: implement task <task id> from docs/04-planning/sprints/sprint-<NN>.md.

Recommended skills (load if installed): tdd, executing-plans, systematic-debugging.
For interface work also: shadcn, emil-design-eng, better-ui, apple-design, mobile-native,
and vercel-react-best-practices (web) or vercel-react-native-skills (mobile).

Read first:
- AGENTS.md
- docs/DECISIONS.md
- docs/03-architecture/tdd.md
- docs/06-development/conventions.md
- docs/05-design/design-system.md (interface work)
- the task and its acceptance checks in the sprint plan

Work in: <branch or worktree>.

Scope:
- Only the files this task needs. Do not refactor outside it.
- Do not change product documents or the design system. If the task conflicts
  with them, stop and report the conflict.
- Do not add a dependency that the technical design does not name without reporting it.

Done when:
- every acceptance check for the task passes
- typecheck, lint, and tests pass
- progress.md has the task's row updated with evidence
- docs/06-development/sprint-logs/sprint-<NN>.md has an entry for the task

Report format:
1. Status: done, partly done, or blocked.
2. What changed: files, one line each.
3. What you verified: each command you ran and its result.
4. What you did not do, and why.
5. Anything in the technical documents that no longer matches the code.
```

## Independent verifier (stage 7)

```text
Role: independent verifier. You did not build this. You report; you never fix.

Goal: verify sprint <NN> against its acceptance checks.

Recommended skills (load if installed): verification-before-completion, code-review.
For interface work also: web-design-guidelines, review-animations, and
break-ui, fix-layout-shift, interrupt-ui (report only).

Read:
- AGENTS.md
- docs/04-planning/sprints/sprint-<NN>.md
- docs/04-planning/test-plan.md (if it exists)
- docs/05-design/design-system.md (interface work)
- the diff <base commit>..<head commit>

Do not read the builder's sprint log or report before you finish your own checks.

Check:
- every acceptance check, with evidence you produced yourself
- typecheck, lint, tests, and a clean build
- all component states: default, hover, focus, active, disabled, loading, empty, error
- layout at 360, 768, and 1280 pixels wide, with a screenshot of each
- WCAG 2.2 AA: contrast, keyboard access, focus visibility, labels, target size
- security: access rules, input validation, secrets, dependency changes
- documents: technical documents match the code

Scope:
- Do not change code, tests, or documents other than your report.
- If you cannot run a check, record it as "not run" with the reason. Never mark it passed.

Done when:
- docs/07-verification/sprint-<NN>-qa.md is written
- docs/07-verification/sprint-<NN>-design-qa.md is written (interface work)
- screenshots are saved under docs/07-verification/screenshots/

Report format:
1. Verdict: pass, or fail with the number of blockers.
2. Table: check, result (pass, fail, not run), evidence.
3. Blockers: what is wrong, where, and how to reproduce it.
4. Non-blocking notes.
5. Documents out of sync.
```

## Design refiner (stage 5 refinement, or after stage 7 design findings)

```text
Role: design refiner. You improve how existing screens look and feel.
You do not change layout structure, features, or copy meaning.

Goal: refine these screens: <screens or routes>.
Focus: <visual polish | motion | both>.

Recommended skills (load if installed):
- visual polish: unslop-ui, better-ui, emil-design-eng
- motion: find-animation-opportunities, improve-animations, apple-design
- stress checks: break-ui, fix-layout-shift, interrupt-ui
The design system wins over any value a skill suggests.

Read first:
- AGENTS.md
- docs/05-design/design-system.md
- docs/05-design/motion-plan.md (if it exists)
- docs/07-verification/sprint-<NN>-design-qa.md (if it exists)

Scope:
- Use existing tokens only. If a token is missing, propose it in your report;
  do not add it. The design system changes only with the user's approval.
- Respect the reduced-motion setting in every animation you touch.
- Do not change behavior, routes, data, or tests.

Done when:
- each listed screen has before and after screenshots at 360, 768, and 1280 pixels wide
- contrast still passes WCAG 2.2 AA on every changed surface
- typecheck, lint, and tests still pass

Report format:
1. Changes: a table of screen, change, reason.
2. Screenshot paths, before and after.
3. Proposed token changes that need approval.
4. Anything you chose not to change, and why.
```

## Publishers of the recommended skills

| Skill | Publisher |
|---|---|
| research, tdd, code-review | [mattpocock/skills](https://github.com/mattpocock/skills) |
| executing-plans, systematic-debugging, verification-before-completion | [obra/superpowers](https://github.com/obra/superpowers) |
| shadcn | [shadcn/ui](https://github.com/shadcn/ui) |
| emil-design-eng | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| better-ui | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) |
| unslop-ui | [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) |
| web-design-guidelines, vercel-react-best-practices, vercel-react-native-skills | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) |
| apple-design, find-animation-opportunities, improve-animations, review-animations, mobile-native, break-ui, fix-layout-shift, interrupt-ui | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
