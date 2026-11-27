---
name: run-task
description: Run one task from docs/tasks.md (T01 to T20) end to end. Use when told "run T07", "do task 7", "next task" or "continue".
---
# Run a task
1. If `.agent/session.md` exists, read it (progress from earlier sessions).
2. Find your task: `grep -n "^T03" docs/tasks.md`. Open the spec it names with the read tool. A file under 100 lines: read it whole, never grep it. For one entity in 13-data-models.md run: awk -v n="Tenancy" '/^## /{f=(index($0,"## " n)==1)} f' docs/specs/13-data-models.md
   If a search finds nothing, do NOT repeat it. Open the file instead.
3. Skip anything marked OPEN or listed in docs/pending.md. Remember it for PENDING.
4. Plan: at most 5 files to change, found with skill code-map. Write the plan in 3 lines to `.agent/session.md`.
5. Smallest change first, one file at a time. After each file, add one line to `.agent/session.md`.
6. Tests: skill write-tests. Money: skill money-ledger-rules. Routes: skill permission-check.
7. Run `sh tools/check.sh`. If it fails, fix it. After 2 failed tries stop and write BLOCKED: reason.
8. Update docs (skill update-docs). Rebuild the map: `python tools/codemap.py build`.
9. Notify: `sh tools/notify.sh "T07 done"`.
10. Reply in the 5-line format from AGENTS.md. Never end empty.

Task too big for one session? Finish the first part, write NEXT in `.agent/session.md` and in your reply, and stop.
