# Prompts (copy, paste, replace the words in CAPS)
Every prompt does four things: it names the exact files to read, it asks for one small job, it says how to check the result (`sh tools/check.sh`), and it forces the 5-line reply (DONE, FILES, CHECK, PENDING, NEXT). That keeps tokens low and stops empty answers.
Model: S = the 3.5B local model is fine. B = use a stronger free model.

## Every session
Start (S):
```
Follow AGENTS.md. Use context-budget. Read .agent/session.md if it exists. Say in one line what you will do next. Read nothing else yet.
```
Resume after a cut-off or a new session (S):
```
Continue. Read .agent/session.md and run git status --short. Say what is done and what is left in 3 lines. Then do the next step only.
```
Context is getting long (S):
```
Write 5 lines to .agent/session.md: done, left, files, decisions, next. Then stop.
```
Empty, looping or off-topic answer (S):
```
You returned nothing useful. Reply now in the 5-line format using what you have done so far. If you did nothing, write BLOCKED: and the reason.
```

## First setup (B)
```
Use map-codebase.
```
```
Use gap-report. One spec at a time. Save docs/gaps.md after each spec. Notify when done.
```

## Run a task from docs/tasks.md
```
Use run-task for T07. Read only the spec named on its line. Do not start another task.
```
| Task | Job | Model |
|---|---|---|
| T01 | Setup, map, gap report | B |
| T02 | Test base | S |
| T03 | Remove subscriptions and Account | S |
| T04 | Remove M-Pesa STK push | S |
| T05 | Remove expenses | S |
| T06 | Archive instead of delete | B |
| T07 | Tokens | S |
| T08 | Users, links, lock | S |
| T09 | Money to cents | B |
| T10 | Ledger | B |
| T11 | Tenancy and units | B |
| T12 | Property settings | S |
| T13 | Invoices | B |
| T14 | Reconciliation | B |
| T15 | Roles and agencies | B |
| T16 | Maintenance | S |
| T17 | Notifications | S |
| T18 | Private files | S |
| T19 | Cleanup and indexes | S |
| T20 | Tests, README, docs | S |

## Work straight from a spec (S or B)
```
Implement docs/specs/05-invoices.md, section "Invoice number". Read only that section and the entity Invoice in docs/specs/13-data-models.md. Use money-ledger-rules. Change at most 5 files. Add tests. Run sh tools/check.sh. Reply in the 5-line format.
```
Change the file name, the section and the entity. Other examples:
- `docs/specs/01-auth.md`, section "Tokens", entity RefreshToken
- `docs/specs/07-reconciliation.md`, section "Bank statements", entity Statement
- `docs/specs/02-roles-permissions.md`, section "Agency", entity PropertyAssignment

## Tests only (S)
```
Use write-tests for app/services/NAME.py. Read only that file. Cover every branch. Run only the new tests, then sh tools/check.sh. Reply in the 5-line format.
```

## Money change (B)
```
Use money-ledger-rules. Task: DESCRIBE. Read docs/specs/06-receipts-ledger-credit.md and the entity LedgerEntry in docs/specs/13-data-models.md. Change at most 5 files. Add tests for normal, zero, overpay, underpay, duplicate. Run sh tools/check.sh. Reply in the 5-line format.
```

## Permission audit (B)
```
Use permission-check. Audit all routes. Write the table to docs/permissions-audit.md. Do not change code. Reply in the 5-line format.
```

## Review before merging (B)
```
Run git diff --stat. Then read only the changed files. Check against rules R03, R04, R05, R33, R36. List problems as file:line - issue - fix. Maximum 10 lines. No code.
```

## Docs (S)
```
Use update-docs. Only for the files in git diff --name-only. Reply in the 5-line format.
```

## A decision changed (S)
```
Use write-rules. Decision: WRITE IT IN ONE SENTENCE. Update docs/rules.md and the matching line in the spec file. Do not touch code.
```

## A pending item is ready (S or B)
```
docs/pending.md item P02 is ready: the Equity statement sample is at PATH. Use run-task for T14, Equity only. Remove P02 from the pending list for Equity when done.
```
