# MEMORY.md - Workspace Memory

> **Scope:** Stable facts and lasting rules for this workspace. Read at every session
> start. It ships almost empty. Topics live in `topics/`, not here. Write in the user's
> language; keep the table structure. No names of other people, no emoji.

## Where memory lives

| Kind | File | Read when |
|------|------|-----------|
| Facts and rules | this file | session start |
| Topics | `topics/index.md`, then one record | session start, then when needed |
| Decisions about this workspace | `memory/decision-memory.md` | before changing how we work |
| Failed approaches | `memory/error-memory.md` | before trying something again |

## Facts

| Key | Value | Updated | By |
|-----|-------|---------|----|
| user-goals | missing -- ask when it first matters | | |
| time-and-money | missing -- what the user can lose without harm (P-22) | | |
| reachable-people | missing -- groups the user can reach this week | | |

## Rules

| # | Rule | Why | Added |
|---|------|-----|-------|
| | (none yet) | | |

## Write rules

- **One row for each item.** Update it in place; never add a second row for one key.
- **Write** a fact when it is stated or corrected, a rule when the user declares it, a
  decision when they confirm it (with the alternatives), an error when it is confirmed
  (with its cause).
- **Leave out** chat details, progress notes and anything a topic record already holds.

## Cleanup

- **When:** more than 30 rows here or in the error memory, more than 50 in the decision
  memory, or the user writes `MEMORY CLEANUP`.
- **How:** merge doubles and shorten. Mark a reversed decision `Superseded by <date>`.
  Never remove an active decision, an open error or a rule that the user did not retire.
- **Topics are never cleaned up.** Old records are the evidence for what repeats.
- Add one line below for each cleanup.

| Date | What was done |
|------|---------------|
