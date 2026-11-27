---
name: write-rules
description: Keep docs/rules.md (one-line project rules) correct. Use when the owner makes or changes a decision, when a spec changes, or when asked to add, check or list rules.
---
# Write rules
File: docs/rules.md. One rule per line: `R37 [spec number] rule text`. Under 100 characters.

1. New decision from the owner: add one line. Use the next free number.
2. If it replaces an old rule, edit that line. Never keep two rules that disagree.
3. Also update the matching spec file in docs/specs/ (one line there too).
4. Hard rules that apply everywhere may go in AGENTS.md. That file stays under 40 lines.
5. Before you finish any task: list the rules that mention the area you touched (`grep -n "\[05\]" docs/rules.md`) and check your change against them.
6. Do not copy whole specs into rules. Rules are short checks, not explanations.
7. Reply in 2 lines: rule added or changed, files touched.
