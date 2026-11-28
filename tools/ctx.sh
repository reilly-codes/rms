#!/bin/sh
# usage: sh tools/ctx.sh NAME SPEC_FILE ENTITY
./venv/bin/python tools/codemap.py find "$1"
echo "--- SPEC: $2 ---"
cat "docs/specs/$2"
echo "--- ENTITY: $3 ---"
grep -n -i -A25 "$3" docs/specs/13-data-models.md