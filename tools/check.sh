#!/bin/sh
# check.sh: one short status block (about 10 lines). Run it instead of reading test output.
echo "== map"
python tools/codemap.py check 2>&1 | head -2
echo "== tests"
python -m pytest -q -x --no-header --cov=app --cov-report=term 2>&1 | grep -E "passed|failed|error|FAILED|ERROR|^TOTAL" | head -8
[ -d tests ] || echo "no tests folder"
echo "== git"
git status --short 2>/dev/null | head -12
echo "== done: reply with the 5-line format from AGENTS.md"
