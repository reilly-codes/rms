# RMS agent kit
Specs, rules and skills for building RMS with OpenCode, free models and a small local model (3.5B on Ollama, through OmniRoute). Everything is short on purpose, so small models can follow it.

## What is inside
```
AGENTS.md                  always-on rules (about 30 lines)
opencode.json              example config (OmniRoute + local model)
docs/specs/00..12-*.md     the full spec, one small file per topic
docs/tasks.md              16 tasks in order, one session each
docs/rules.md              43 one-line rules
docs/adr/0000-template.md  decision record template
tools/codemap.py           builds the code map, costs 0 tokens
tools/notify.sh            tells you when a job is done
tests/                     working pytest setup (2 smoke tests pass on your repo)
.opencode/skills/          9 skills (below)
```

## Install (5 minutes)
1. Copy everything into the root of your repo (the folder that holds `app/`). Include the dot folders.
2. `pip install -r requirements-dev.txt`
3. Open the repo with `opencode`. Type `/skills`: you should see 9 skills.
4. First message: `Use map-codebase.` Then: `Use gap-report.` Then work through docs/tasks.md one task at a time.

## Model setup
1. `npm install -g omniroute`, then run `omniroute`. Open http://localhost:20128.
2. Providers: add a free provider (several need no key) and your local Ollama.
3. List the model ids: `curl http://localhost:20128/v1/models`. Paste your Ollama id into `opencode.json`.
4. Set the Ollama context to at least 8192 (Modelfile line `PARAMETER num_ctx 8192`). The skills fit in about 4k, but small defaults can cut off the rules.
5. In OpenCode, switch models with `/models`.

Which model for what:
- 3.5B local: one-file edits, tests, docs, rules, map lookups.
- Stronger free model (`auto`): gap-report, ledger and reconciliation logic, changes across many files, reviews, graphify.

## The 9 skills (written for this project)
| Skill | Job |
|---|---|
| context-budget | Token rules. Load first on every task. |
| code-map | Find code through the map instead of reading files. |
| map-codebase | Build the whole map, then notify you. |
| gap-report | Compare code with specs, write docs/gaps.md. |
| write-tests | pytest, 82% coverage, test order. |
| write-rules | Keep docs/rules.md correct. |
| update-docs | OpenAPI, README, ADR after a change. |
| money-ledger-rules | Every money change follows the ledger rules. |
| permission-check | Role and landlord checks on every route. |

## Download these instead of writing them
Use these exact owner/repo links. Many copies with similar names exist on GitHub. Read a SKILL.md before you install it: skills run with your permissions.

| For | Skill | Link | Install |
|---|---|---|---|
| Graph of the codebase (bigger than my map) | graphify | https://github.com/safishamsi/graphify | `uv tool install graphifyy` then `graphify install --platform opencode`, then `/graphify .`. Use a strong model, not the 3.5B. |
| KISS, surgical edits, clear goals | Karpathy guidelines | https://github.com/forrestchang/andrej-karpathy-skills | `npx skills add forrestchang/andrej-karpathy-skills` |
| Write less code, reuse before building | ponytail | https://github.com/DietrichGebert/ponytail | Add `"plugin": ["@dietrichgebert/ponytail"]` to opencode.json. Use `/ponytail lite` on the small model. |
| Spec first, small steps, context | agent-skills (Addy Osmani) | https://github.com/addyosmani/agent-skills | `npx skills add addyosmani/agent-skills`. For the small model take only spec-driven-development, incremental-implementation and context-engineering. |
| Free model gateway | OmniRoute | https://github.com/diegosouzapw/OmniRoute | `npm install -g omniroute` |

Every installed skill adds its description to every prompt. Install only what you use, or the 3.5B model runs out of room.

## Notes
- The map lives in `.agent/codemap/`. Commit it. Ignore `cache.json`.
- `docs/specs/12-codebase-gaps.md` lists the differences I saw in your repo. Read it before the agent changes code.
- Open items are in `docs/specs/11-open-items.md`. The agent asks you about them instead of guessing.
