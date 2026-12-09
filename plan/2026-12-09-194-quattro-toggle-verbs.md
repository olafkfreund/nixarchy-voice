---
status: approved
issue: 194
spec: spec/2026-12-09-194-quattro-toggle-verbs.md
tiers:
  1: light  # five lines in one file with a new unit test
reviewers:
  - codex  # agent-team diff review
---

# Plan: accept Omarchy's bare toggle and start verbs

1. `src/omarchy_voice/cli.py` `build_parser`, after the `listen` parser: add
   `toggle` and `start` subparsers with `func=cmd_listen, action=verb, words=[]`;
   add `tests/test_quattro_verbs.py` → verify with
   `cd tests && python3 -m unittest test_quattro_verbs`, red without step 1.

## Tests

All `checks.x86_64-linux.*` build.

## Rollback

Revert the commit.
