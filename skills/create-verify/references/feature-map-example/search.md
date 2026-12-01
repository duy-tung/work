# Search notes

Search finds notes by title or body text, opens a match, and tells "no matches" apart from "search unavailable".

## Sub-features

- `search-open`: opens search from each entry point.
- `search-match`: returns title and body matches without changing any note.
- `search-empty`: shows a complete empty state when nothing matches.
- `search-cli`: returns the same matches from the terminal.

## How to get to it

- The `Search` button in the toolbar.
- The `/` key while focus is outside a text field.
- `notes search <query>` in a terminal.

## Driving it

Preconditions: the baseline is healthy, and `Quarterly plan` exists with body `Draft budget`.

- **Toolbar entry.** Run `drive click --role button --name "Search"`. A dialog named `Search notes` opens with focus in its search box.
- **Keyboard entry.** Close it, then run `drive press --key "/"`. The same dialog opens and no slash is typed into the page.
- **Body match.** Run `drive fill --role searchbox --name "Search notes" --value "budget"`. `Quarterly plan` is listed with a body excerpt.
- **Empty state.** Run `drive fill --role searchbox --name "Search notes" --value "volcano"`. A status named `No matching notes` appears.
- **CLI.** Run `notes search "quarterly" --format json`. Exit code 0, and stdout holds one object titled `Quarterly plan`.
- **Proof.** Run `drive snapshot --path "$EVIDENCE_DIR/search/results.aria.txt"` and `drive screenshot --path "$EVIDENCE_DIR/search/results.png"` on the match state.

## Gotchas

- `/` typed while a text field has focus inserts a character instead of opening search.
- Results update after a short debounce: wait for the result list or the empty status, never a fixed sleep.
- The CLI prints human-readable text by default; use `--format json` for stable assertions.
