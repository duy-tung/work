# Notes: feature map

This folder is the maintained source for proving the user-facing behaviour of Notes. Read this index, then the file for the feature you are proving.

## Baseline

- Launch Notes at `http://127.0.0.1:4173` with a throwaway data directory: `NOTES_DATA_DIR=/tmp/notes-verify-$RUN_ID`.
- Seed two notes: `Quarterly plan` (body `Draft budget`) and `Grocery list`.
- Run doctor and require the expected URL, data directory and build.
- Drive only an instance this run started.

## Conventions

- Start every recipe from the baseline unless its preconditions say otherwise.
- Find elements by ARIA role and accessible name, not CSS selectors or position.
- Restore seeded data after a change. Keep proof artifacts through cleanup.

## Proof

- Save every artifact under `$EVIDENCE_DIR`, the evidence folder the verify skill names (default `.work/<slug>/evidence/`).
- UI: an accessibility snapshot and a screenshot with the app visible.
- CLI: the command, stdout, stderr and exit code.
- A change to stored data: a second, read-only view of the stored value.
- Record the feature ID and entry point with every artifact. Report an unreachable entry point with the command tried and the missing precondition.

## Feature file shape

An H1 title, one paragraph on the user-visible behaviour, then exactly four sections: `Sub-features` (short IDs, one line each), `How to get to it` (every user entry point), `Driving it` (preconditions, then each action paired with an exact command and the observable result), `Gotchas` (traps that waste or invalidate a run). No implementation details.

## Features

- [Search notes](./search.md): toolbar, keyboard and CLI search, with match, empty and clear states.
