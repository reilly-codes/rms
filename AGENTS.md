# RMS backend: agent rules (loaded every turn, so keep it short)
Stack: Python, FastAPI, SQLModel, PostgreSQL, Alembic. Kenya, KES.

## Reply format (5 lines)
DONE: what changed, one line
FILES: paths changed
CHECK: result of tools/check.sh in one line
PENDING: items skipped because they are OPEN or in docs/pending.md, or none
NEXT: the next step

If truly blocked, reply with one line instead:
BLOCKED: <spec ID or missing info>. NEXT: <what the user must provide>
BLOCKED is only for OPEN/pending spec items or missing information, never for tooling or turn limits.
Never write explanations outside the 5 lines.

## Work loop
1. Gather context in ONE call: `sh tools/ctx.sh NAME SPEC ENTITY` (codemap hit + one spec file + that entity from 13-data-models.md). For a task from docs/tasks.md use skill run-task. Load other skills only when a step needs them.
2. After planning a task, delegate isolated file edits and ./venv/bin/pytest runs to the mistral-writer subagent with exact file paths and specifications.
3. Change the fewest files possible.
4. Add tests (skill write-tests). Money: skill money-ledger-rules. Routes: skill permission-check.
5. Run `sh tools/check.sh`. Update docs (skill update-docs).
6. Run `graphify update .` once after code changes.
7. When the task is done or truly blocked, reply in the format below.

## Tool limits
- Batch reads into one bash call (`cat a; cat b`). Never spend a call on one small read.
- A rejected tool call, turn limit, or step limit is NOT a block. Retry with one combined call.
- Do not use the reply format between tool calls. Keep working until done or truly blocked.

## Reply format (5 lines)
DONE: what changed, one line
FILES: paths changed
CHECK: result of tools/check.sh in one line
PENDING: items skipped because they are OPEN or in docs/pending.md, or none
NEXT: the next step

If truly blocked, reply with one line instead:
BLOCKED: <spec ID or missing info>. NEXT: <what the user must provide>
BLOCKED is only for OPEN/pending spec items or missing information, never for tooling or turn limits.

## Hard rules
- Specs are the truth. OPEN or pending items: skip them, never guess, list them under PENDING.
- KISS: simplest working code, less code is better, no new libraries or features unless asked.
- Never delete records: archive. Never edit money entries: reverse them.
- Money is integer cents. Never float.
- Every query filters by landlord, then property. Every route has a role check.
- Edit surgically. No unrelated refactors, renames or formatting.
- Tests: pytest, coverage 82%. Work on a git branch.
- No secrets or personal data in code or logs.
- When calling JavaScript evaluation/sandbox tools, write only plain functions and standard built-ins (Array, Object, JSON, Math, RegExp). Never use `import()`, `require()`, or `class`.
- Use native `bash`, `read`, `write`, and `edit` tools for file operations and module execution.
- Always execute Python tools via `./venv/bin/python -m pytest`, `./venv/bin/alembic`, or `sh tools/check.sh`. Run from the repo root. Never invoke global `python`/`alembic` or write ad-hoc runner scripts.
- Never read, list, search, or inspect `venv/` or `__pycache__/`.
- Never output narrative text or the 5-line reply until the current task passes `sh tools/check.sh` and is marked `[x]` in `docs/tasks.md` (or you hit `BLOCKED:`). Keep calling tools continuously.

## Files
docs/specs/ (specs), docs/tasks.md (task order), docs/rules.md (all rules), docs/pending.md (open items), docs/gaps.md (code vs spec), .agent/codemap/CODEMAP.md (code map), .agent/session.md (progress notes)

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

Rules:
- Use `graphify query "<question>"` only for broad questions that `tools/codemap.py find` cannot answer.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).


## Karpathy Coding Guidelines
1. **Think Before Coding:** State assumptions explicitly before editing. If a requirement is `OPEN`/pending, skip and log it under `PENDING`; if otherwise ambiguous, ask instead of guessing.
2. **Simplicity First:** Write the minimum code that solves the task—no speculative abstractions or defensive bloat for impossible scenarios.
3. **Surgical Changes:** Touch only files/lines needed for the task, match existing style, and remove only orphans created by your edits.
4. **Goal-Driven Execution:** Convert each task into a verifiable check (`pytest` / `sh tools/check.sh`) and iterate until passing;
