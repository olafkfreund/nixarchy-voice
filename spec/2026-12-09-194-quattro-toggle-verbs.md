---
status: approved
issue: 194
intent: intent/2026-12-09-194-quattro-toggle-verbs.md
---

# Spec: accept Omarchy's bare toggle and start verbs

## Design

Two extra subparsers in `src/omarchy_voice/cli.py` `build_parser`, `toggle`
and `start`, that call `cmd_listen` with that action.

## Alternatives rejected

- Rebinding Super+D in nixarchy: it has no per-user bind hook, and
  `~/.config/hypr/bindings.lua` is the user's.
- A wrapper script in nixarchy: a second CLI to keep in step.

## Risks

None known: both names were unused.

## Verification

`tests/test_quattro_verbs.py` fails without the subparsers and passes with
them. All flake checks build.
