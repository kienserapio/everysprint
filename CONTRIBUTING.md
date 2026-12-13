# Contributing to EverySprint

Thank you for helping improve the kit. Contributions of every size are welcome: a clearer sentence, a better gate, a new adapter.

## Before you start

- Read [AGENTS.md](AGENTS.md). It explains which files are source and which are generated, and the writing rules.
- For anything larger than a small fix, open an issue first so we can agree on the approach.

## Making a change

1. Fork the repository and create a branch: `docs/stage-4-gate`, `feat/adapter-cursor`, `fix/broken-link`.
2. Edit source files only (`WORKFLOW.md`, `stages/`, `tracks/`, `templates/`, `guides/`, `agents/`, `adapters/`).
3. Regenerate and check:

   ```bash
   python3 scripts/build.py
   python3 scripts/check.py
   ```

4. Open a pull request using the template. Say what changed, why, and how you checked it.

## What makes a good contribution

- **It works without third-party skills.** Recommended skills add depth; the stage files must stand on their own.
- **It is sourced.** Claims about tools, models, and limits carry a link and the date checked.
- **It is original.** Paraphrase and link; do not paste text from other projects.
- **Project style comes first.** Style-specific defaults belong in the house design fallback.
- **It is tested where possible.** For adapters, say which tool version you tried it with.

## Adapters for new tools

Add a folder under `adapters/` with a `README.md` covering requirements, install, verify, running a stage, subagents or the fallback, rules files, model and effort settings, update, uninstall, and known limits. Add the tool to [guides/CAPABILITIES.md](guides/CAPABILITIES.md) and the table in [adapters/README.md](adapters/README.md).

## Licensing

By contributing, you agree that your contribution is licensed under the [MIT License](LICENSE).
