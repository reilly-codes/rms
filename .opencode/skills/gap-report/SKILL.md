---
name: gap-report
description: Compare the code with the specs and list every difference. Use before changing existing code for the first time, after the map is built, or when asked for a gap, audit or review report.
---
# Gap report (read-only: never change code here)
1. Make sure the map is fresh (skill code-map).
2. Start `docs/gaps.md` with the table header: spec | rule | status | where | fix.
   Status is OK, GAP or PENDING. Seed it from docs/specs/12-codebase-gaps.md.
3. Take ONE spec file at a time, in order 01 to 10:
   a. Read its rules.
   b. For each rule, find the code: `python tools/codemap.py find WORD`, then read only the lines needed.
   c. Add one row per rule to docs/gaps.md. Where: `file:line`. Fix: one line.
4. Save docs/gaps.md after each spec so work survives a stop.
5. Decided removals (docs/specs/12) are status GAP, fix "remove".
6. Do not guess. If the spec says OPEN or docs/pending.md lists it, status is PENDING.
7. At the end: `sh tools/notify.sh "Gap report ready: N gaps, M pending. See docs/gaps.md"`
8. Reply in the 5-line format from AGENTS.md. In CHECK give the counts; in DONE name the 3 biggest gaps.
