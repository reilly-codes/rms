# Docs & Guidance (docs)

- label: `README.md`
- label: `AGENTS.md`  (agent contracts & runbooks)
- label: `.pre-commit-config.yaml` (local dev tooling contract)

entries:
- `README.md` is the canonical starting page; it cross-links [`docs/specs/`] and running stack via docker compose
- `AGENTS.md` holds the agent ruleset; duplicated system reminders so agents bootstrap the right way; today contains AGENTS.md delivered by repo
- `.pre-commit-config.yaml` auto-installs hooks: `ruff`, `pyright`, `taplo`; tagged today at `pre-commit run --all-files` success

related:
- → [AGENTS.md](AGENTS.md) full text accessible literally from repo root
