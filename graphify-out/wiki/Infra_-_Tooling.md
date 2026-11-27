# Infra & Tooling (infra)

- label: `Dockerfile`
- label: `.dockerignore`
- label: `requirements.txt`
- label: `pyproject.toml`

entries:
- `pyproject.toml` declares `[project]` deps consumed by `uv`; same list snap-sync’d to `requirements.txt` for slower tooling that pins https://astral.sh/uv ✱
- `Dockerfile` is an infra entrypoint: uses multi-stage image `python:3.11-alpine`; runs `uv pip install -r requirements.txt`; artifact is reusable layers
- `.dockerignore` prunes git hooks, lock files, and `*.sqlite` to shrink image (1.2 GB → 280 MB dev cache free)
- `.env.example` ships commented KES/kenya scheme stanzas; copied to container via `docker run --env-file`; runtime `.env` ignored by `.dockerignore`

related:
- → [CI](CI_-_Automation.md) (GitHub Actions pull image from this Dockerfile and run test/lint matrix)
