---
name: map-codebase
description: Read the whole codebase and turn it into a map (nodes and links), then notify the owner. Use on first setup, after big changes, when the map is stale, or when asked to map, index, node or graphify the repo.
---
# Map the codebase and notify
1. Run `python tools/codemap.py build`. It reads every .py file (no model needed) and writes `.agent/codemap/`.
2. Open `.agent/codemap/CODEMAP.md`. Check the counts look right.
3. Spot-check: `python tools/codemap.py find main` and `python tools/codemap.py show` on one service function. Fix nothing yet.
4. Write `.agent/codemap/NOTES.md`, 10 lines at most, facts from the map only:
   - entry point and router list
   - model (table) list
   - service list
   - anything odd (very big file, syntax error, dead module)
5. Add `.agent/codemap/cache.json` and `.agent/session.md` to .gitignore. Keep the other map files in git.
6. Notify: `sh tools/notify.sh "Code map ready: FILES files, ROUTES routes. See .agent/codemap/CODEMAP.md"`
7. Reply in 5 lines: counts, the parts list, anything odd, and the next step (skill gap-report).

Richer graph (optional, needs a strong model, not the small local one): install graphify and run `/graphify .`
