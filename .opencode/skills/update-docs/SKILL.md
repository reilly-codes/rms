---
name: update-docs
description: Update documentation after a code change: OpenAPI, README, ADR, style guide. Use after every finished feature or decision, or when asked for docs.
---
# Update docs
Touch docs only for code that changed (`git diff --name-only`).

1. API: FastAPI builds OpenAPI. Give each changed route a `summary`, `tags`, `response_model` and status codes. One-line docstring.
2. Export when asked: `python -c "import json;from app.main import app;json.dump(app.openapi(),open('docs/openapi.json','w'),indent=1)"`
3. README.md in the repo root (max 80 lines): what it is, how to run, env vars, tests. No deploy section. Docs are markdown files in docs/. Change only the lines that became wrong.
4. ADR: only when a real decision was made. Copy docs/adr/0000-template.md to docs/adr/NNNN-title.md. Max 10 lines.
5. Style guide (docs/style.md): add a rule only when the same mistake happened twice.
6. Never document code you did not change.
7. Reply in 3 lines: which docs changed.
