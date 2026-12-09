---
status: approved
issue: 194
author: olafkfreund
---

# Intent: accept Omarchy's bare toggle and start verbs

## Problem

Omarchy quattro binds Super+D to `omarchy-voice toggle`. On nixarchy with
this package on, `omarchy-voice` is ours (nixarchy#2200), and our CLI rejects
`toggle`, so Super+D does nothing.

## Proposed outcome

`omarchy-voice toggle` and `omarchy-voice start` do what `listen toggle` and
`listen start` do.

## Affected users and systems

Nixarchy machines on quattro with programs.omarchy-voice on.

## Constraints

No change to existing verbs.

## Open questions

None. Pre-approved by the owner.
