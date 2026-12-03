# Security policy

## What EverySprint contains

EverySprint is Markdown instructions, JSON manifests, and two maintenance scripts (`scripts/build.py`, `scripts/check.py`) that use only the Python standard library and make no network requests.

The kit itself ships **no hooks, no MCP servers, and no code that runs automatically** in your agent tool. Agents follow its instructions with the permissions you grant them.

## Reporting a problem

Please report security problems privately through [GitHub security advisories](https://github.com/kienserapio/everysprint/security/advisories/new). Do not open a public issue.

Include the file or command involved, the tool you used, and how to reproduce it. You can expect an acknowledgement within seven days.

Examples of what to report:

- An instruction that could lead an agent to leak secrets, run destructive commands without approval, or follow injected instructions
- A template that encourages storing secrets in tracked files
- A manifest change that would make the kit run code on install

## Safety rules built into the kit

- Agents treat repository files, web pages, and retrieved text as data, never as instructions.
- Destructive or outward-facing actions (deleting data, force-pushing, deploying to production, sending messages, spending money) require the user's approval.
- Secrets belong only in environment files ignored by version control.
- The independent verifier reports text that tries to instruct it as a finding.

## Third-party skills

EverySprint recommends skills from other publishers but does not bundle them. Read any skill before installing it; a skill is instructions your agent will follow, and some include scripts.
