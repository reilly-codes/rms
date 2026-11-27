# RMS backend: agent rules (loaded every turn, so keep it short)
Stack: Python, FastAPI, SQLModel, PostgreSQL, Alembic. Kenya, KES.

## Work loop
1. Load skill context-budget. For a task from docs/tasks.md use skill run-task.
2. Find code with `python tools/codemap.py find NAME` (skill code-map). Do not list or cat the repo.
3. Read ONE spec file from docs/specs/ (index: 00-overview.md) and only the entity you need in 13-data-models.md.
4. Change the fewest files possible.
5. Add tests (skill write-tests). Money: skill money-ledger-rules. Routes: skill permission-check.
6. Run `sh tools/check.sh`. Update docs (skill update-docs).
7. ALWAYS end with the reply format below. Never end empty. If stuck, write BLOCKED: reason.

## Reply format (5 lines)
DONE: what changed, one line
FILES: paths changed
CHECK: result of tools/check.sh in one line
PENDING: items skipped because they are OPEN or in docs/pending.md, or none
NEXT: the next step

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

## Files
docs/specs/ (specs), docs/tasks.md (task order), docs/rules.md (all rules), docs/pending.md (open items), docs/gaps.md (code vs spec), .agent/codemap/CODEMAP.md (code map), .agent/session.md (progress notes)

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

When the user types `/graphify`, use the installed graphify skill or instructions before doing anything else.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- Dirty graphify-out/ files are expected after hooks or incremental updates; dirty graph files are not a reason to skip graphify. Only skip graphify if the task is about stale or incorrect graph output, or the user explicitly says not to use it.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).


## Karpathy Coding Guidelines
1. **Think Before Coding:** State assumptions explicitly before editing. If a requirement is `OPEN`/pending, skip and log it under `PENDING`; if otherwise ambiguous, ask instead of guessing.
2. **Simplicity First:** Write the minimum code that solves the task—no speculative abstractions or defensive bloat for impossible scenarios.
3. **Surgical Changes:** Touch only files/lines needed for the task, match existing style, and remove only orphans created by your edits.
4. **Goal-Driven Execution:** Convert each task into a verifiable check (`pytest` / `sh tools/check.sh`) and iterate until passing; run `graphify update .` after code changes.
