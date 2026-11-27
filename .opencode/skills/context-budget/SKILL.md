---
name: context-budget
description: Keep token use low. Load at the start of EVERY task, and again whenever the chat gets long, before reading files or running commands.
---
# Context budget
Goal: finish with the fewest tokens. Stay under about 4k tokens of context.

1. Plan in one line. Name the 1 to 3 files you must change.
2. Find files with the map, never by listing the repo: `python tools/codemap.py find NAME`.
3. Files under 100 lines (all specs except 13): read them whole. Longer files: read a slice with sed -n '40,90p' path. Never repeat a search that returned nothing.
4. Read only the one spec file for this task from docs/specs/. Never read all specs.
5. Run commands quietly: `-q`, `| tail -20`, `| head -20`.
6. Do not paste file contents, diffs or logs into your answer. Quote only the failing line.
7. Do not re-read a file you already read, unless it changed.
8. One task per session. When done: write 3 lines (what changed, what to check, next step) and stop.
9. If the chat is long, tell the owner to start a new session or run /compact.
