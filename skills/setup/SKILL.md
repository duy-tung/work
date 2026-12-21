---
name: setup
description: Set up this repo for the skill set (AGENTS.md, coding standards, issue tracker, review policy). Run once per repo, and again to change a choice.
license: MIT
disable-model-invocation: true
---

# Setup

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Explore, ask in one round, show drafts, then write. Edit what exists and keep everything the user wrote.

## 1. Explore

Read the repo instead of assuming:

- `git remote -v`: GitHub, GitLab, another host, or none.
- Check AGENTS.md, CLAUDE.md, CONTEXT.md and CONTEXT-MAP.md at the root for links before reading or proposing changes. Run `git ls-files --stage -- AGENTS.md CLAUDE.md CONTEXT.md CONTEXT-MAP.md` on its own. Mode `120000` identifies a tracked symlink. Check the working files too, including untracked links. Inspect local targets and whether CLAUDE.md already imports AGENTS.md.
- CODING_STANDARDS.md, CONTRIBUTING.md and any other file that says how code is written.
- GLOSSARY.md, GLOSSARY-MAP.md and `docs/adr/`. If CONTEXT.md or CONTEXT-MAP.md exists, inspect its contents and references. Offer a rename to the corresponding GLOSSARY name only for a legacy domain glossary or map. Include affected references in the draft. Keep agent instructions and mixed-purpose files in place.
- Evidence of different meanings for the same term. For example, “account” may mean a login in Identity and a ledger in Billing. Folder count alone says little about the vocabulary.
- `docs/agents/`: the output of an earlier run of this skill.
- The checks that exist: lint, typecheck and test commands, pre-commit hooks, CI workflows, and which of them run automatically.
- The apps in the repo (web, CLI, API, mobile, library) and how each one starts.
- `.claude/`, `.agents/`, `.cursor/` and `.pi/`: which agents already work here.

## 2. Ask in one round

Number the questions, give each a recommended answer, and skip any that exploring already settled:

1. **Tracker**: where work is tracked. GitHub Issues if the remote is GitHub, GitLab Issues if it is GitLab, markdown files under `.scratch/` for a solo repo or one without a remote, or another tool the user describes in a paragraph. A GitHub or GitLab tracker needs a reachable repo: when no remote points at that host, get the URL from the user and add it (`git remote add origin <url>`). It is reachable when `gh repo view` or `glab repo view` prints the project from this directory; if neither does, say what is missing before writing the tracker file.
2. **Agents**: which harnesses work in this repo. Claude Code reads project skills only from `.claude/skills/`; Codex, Pi, Cursor, Gemini CLI, Copilot and most others read `.agents/skills/`.
3. **Second model for review**: none (recommended), or a named model or CLI from another family, and whether it may see code only, or code and transcripts.
4. **Glossary layout** (only for multiple bounded contexts with distinct vocabularies). Offer a root `GLOSSARY-MAP.md` mapping each context to its own glossary and ADR folder. Explain the terms that diverge. Confirm the layout and preserve any existing map. For a single context keep one glossary and skip the question.

## 3. Show the drafts, then write

Preserve links and their targets. If a link is unresolved or a change would break a reference or write outside the repo, flag the conflict and leave that change pending.

Show every file below, let the user edit, then write:

- **AGENTS.md** from [templates/agents-md.md](templates/agents-md.md). If AGENTS.md exists, add only the sections it lacks. In "Where things are", keep the line about project skills to the agents named in question 2. Seed "Rules and what enforces them" with one row per check found in step 1, and one row per written rule that nothing enforces, its right-hand cell left empty.
- **GLOSSARY-MAP.md** when chosen. Give each context a row with its scope and relative paths, for example `Ordering | orders/GLOSSARY.md | orders/docs/adr/`. Mark planned paths as pending until they exist. Point both vocabulary and decision entries in AGENTS.md at the map.
- **CLAUDE.md**, only if it already exists: make sure it imports AGENTS.md with an `@AGENTS.md` line. Without a CLAUDE.md, Claude Code reads AGENTS.md directly.
- **CODING_STANDARDS.md** from [templates/coding-standards.md](templates/coding-standards.md), when no standards file exists. When one exists, point to it from AGENTS.md instead of copying it.
- **docs/agents/tracker.md** from the matching template, [GitHub](templates/tracker-github.md), [GitLab](templates/tracker-gitlab.md) or [local](templates/tracker-local.md), or written from the user's description.
- **docs/agents/review.md** from [templates/review.md](templates/review.md), with the answer to question 3.
- **.gitignore**: add `.work/`, where run state and evidence live.

New glossaries and ADR directories are created later in their agreed context, by the `glossary` skill, when the first term or decision settles.

## 4. Finish

List the files written. For each app found, tell the user to run `create-verify` for it. If no check runs automatically (no CI job and no pre-commit hook), say so: it is the first gap `retro` will raise.
