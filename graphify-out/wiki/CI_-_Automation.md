# CI & Automation (ci)

- label: `.github/workflows/test.yml`
- label: `.github/workflows/lint.yml`

entries:
- `test.yml` runs `sh tools/check.sh` in container spun from `Dockerfile`; matrix Python 3.11 / ruff check+pytest; uses docker-layer cache; reports coverage; gates PR merge ✱
- `lint.yml` diff runs `ruff check .` (pyproject) then auto-fix (`ruff format .`); same docker-layer reuse to stay fast

related:
- ← [Infra](Infra_-_Tooling.md) (facilitates build & cache)
