# RMS Backend – Agent Wiki
*Auto-generated snapshot at `$(date)` from zero-LLM AST extraction*


This is a thin navigational index, not product docs. Each heading is clickable; open the linked file to read details.

## 🧱 Architecture View by Community

### 1. Infrastructure & Tooling (infra)
- **Dockerfile** – multi-stage build, installs uv → graphify
- **requirements.txt**, **pyproject.toml** – dependency manifest
- **`.dockerignore`**, **`.env.example`** – runtime shape tuning files

### 2. Database & Migration (db)
- **alembic/** – migrations driven env; bootstrapped by `alembic.ini`; `.sql` files auto-generated from Alembic.

### 3. CI / Automation (ci)
- **`.github/workflows/lint.yml`** – enforces pre-commit hooks on PR diff
- **`.github/workflows/test.yml`** – runs pytest matrix on Ubuntu 22 + Python 3.11

### 4. Docs & Guidance (docs)
- **README.md**, **AGENTS.md** – human + agent runbooks
- **`.pre-commit-config.yaml`** – development contract
- **graphify-out/** – copy of graph artifacts generated today

## 🧭 Common walks
- [Want to trace how dev workflows tie to Docker builds?](graphify-out/GRAPH_REPORT.md#how-do-developer-workflows-tie-into-docker-builds%3F %F0%9F%91%88%20most%20interesting%2C%20shortest%20path)
