# RMS agent kit (final)
Specs, rules, skills, tools and prompts for building RMS with an AI coding agent. Written so a small local model (3.5B) can follow it, and a stronger free model can do the hard parts.

## Contents
```
README.md, prompts.md      this file and the prompts to paste
AGENTS.md                  always-on rules, about 30 lines
docs/specs/00..10, 12, 13  the full spec, one small file per topic
docs/rules.md              53 one-line rules
docs/tasks.md              20 tasks in order, each names the one spec to read
docs/pending.md            everything still open or assumed
docs/adr/0000-template.md  decision record template
tools/codemap.py           builds the code map, costs 0 tokens
tools/check.sh             one short status block: map, tests, coverage, git
tools/notify.sh            tells you when a job is done
tests/                     working pytest setup (2 smoke tests)
.opencode/skills/          10 skills
requirements-dev.txt       pytest, pytest-cov, httpx
```

## Install (5 minutes)
1. Copy everything into the root of your repo (where `app/` is). Include the dot folder `.opencode`.
2. `pip install -r requirements-dev.txt`
3. Add these lines to `.gitignore`: `.agent/codemap/cache.json`, `.agent/session.md`, `.coverage`.
4. Open OpenCode in the repo. `/skills` should list 10 skills. Your global model setup is not touched.
5. Work on a git branch.

## The flow
1. First session (stronger model): paste `Use map-codebase.` then `Use gap-report.` (both in prompts.md).
2. Open docs/pending.md. Fill what you can. Delete a line when it is done.
3. Run tasks in order: `Use run-task for T01.` ... `T20`. One task per session.
4. After each task: read the 5-line reply, run `sh tools/check.sh` yourself if you like, then commit.
5. When you decide something new: use the "A decision changed" prompt. The rules and the spec stay in step.

## How the prompts save tokens and prevent empty output
- The prompt names the exact files to read. The agent never explores the repo.
- The code map (`python tools/codemap.py find NAME`) replaces reading files.
- One task per session. Progress is written to `.agent/session.md`, so a new session resumes in a few lines.
- `sh tools/check.sh` prints about 10 lines instead of a full test log.
- The 5-line reply is required (DONE, FILES, CHECK, PENDING, NEXT). If the agent returns nothing, paste the "Empty, looping or off-topic answer" prompt from prompts.md.
- Items marked OPEN or in pending.md are skipped and listed under PENDING. The agent does not stall and does not guess.

## Which model for what
- Small local 3.5B: single-file edits, tests, docs, rules, removing dead code, map lookups.
- Stronger free model: gap report, ledger, reconciliation, roles and agencies, changes across many files, reviews.
prompts.md marks every task S (small is fine) or B (use a stronger model).

## The 10 skills
| Skill | Job |
|---|---|
| context-budget | Token rules. Loaded first. |
| run-task | Runs one task from docs/tasks.md and ends with the 5-line reply. |
| code-map | Find code through the map instead of reading files. |
| map-codebase | Builds the whole map, then notifies you. |
| gap-report | Compares code with the specs, writes docs/gaps.md. |
| write-tests | pytest, 82% coverage, test order. |
| write-rules | Keeps docs/rules.md correct. |
| update-docs | README, markdown docs, OpenAPI, ADRs after a change. |
| money-ledger-rules | Every money change follows the ledger rules. |
| permission-check | Role, agency and landlord checks on every route. |

## Download these instead of writing them
Use these exact owner/repo links. Many copies with similar names exist. Read a SKILL.md before installing: skills run with your permissions. Every installed skill adds its description to every prompt, so install only what you use, especially for the 3.5B model.

| For | Skill | Link | Install |
|---|---|---|---|
| A bigger graph of the codebase | graphify | https://github.com/safishamsi/graphify | `uv tool install graphifyy`, then `graphify install --platform opencode`, then `/graphify .`. Use a strong model. |
| KISS, surgical edits | Karpathy guidelines | https://github.com/forrestchang/andrej-karpathy-skills | `npx skills add forrestchang/andrej-karpathy-skills` |
| Write less code | ponytail | https://github.com/DietrichGebert/ponytail | Add `"plugin": ["@dietrichgebert/ponytail"]` to your OpenCode config. Use `/ponytail lite` on the small model. |
| Spec first, small steps | agent-skills (Addy Osmani) | https://github.com/addyosmani/agent-skills | `npx skills add addyosmani/agent-skills`. Take only spec-driven-development, incremental-implementation, context-engineering. |

## Notes
- The map lives in `.agent/codemap/`. Commit it, except `cache.json`.
- `docs/specs/12-codebase-gaps.md` lists the differences between your repo and the spec. Read it before the agent changes code.
- If you change a spec, change the matching line in docs/rules.md. The write-rules skill does both.
