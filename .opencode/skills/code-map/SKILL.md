---
name: code-map
description: Find code without reading files. Use BEFORE opening any source file, and when asked where something is, what calls what, or which route, model or service does something.
---
# Use the code map
The map lives in `.agent/codemap/`. It costs no tokens to build.

1. No map yet? Load skill map-codebase and build it first.
2. Run `python tools/codemap.py check`. If it says STALE, run `python tools/codemap.py build`.
3. Read `.agent/codemap/CODEMAP.md` (about 15 lines). It lists the parts.
4. Read ONE part (for example `app_services.md`) or `routes.md`.
5. Look up details:
   - `python tools/codemap.py find TEXT` finds names
   - `python tools/codemap.py show NAME` shows who calls it and what it calls
   - `python tools/codemap.py deps path/to/file.py` shows imports and users
6. Only then open the file, and read just the lines you need.
7. After you change code, run `python tools/codemap.py build` (fast, reads only changed files).
8. If `graphify-out/GRAPH_REPORT.md` exists, read it for the big picture first.
