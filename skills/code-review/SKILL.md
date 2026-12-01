---
name: code-review
description: Review the changes since a fixed point on two separate axes, Standards and Spec, each in its own subagent, and report them side by side. Use when asked to review a branch, a pull request or work in progress, and after building a feature.
license: MIT
---

# Code review

The agent that wrote the change never reviews it. Each axis runs in its own subagent, started with a fresh context window rather than forked from this conversation, so no reviewer sees the author's reasoning or another axis.

## 1. Pin the fixed point

Use what the user named: a commit, branch, tag, `main`, `HEAD~3`. If they named none, use the default branch and say so. Take the base as `git merge-base <fixed-point> HEAD`; stop here if it does not resolve. The change under review is everything since the base, committed or not: `git diff <base>` for tracked files, plus the untracked files `git status --porcelain` lists. Stop if both are empty. Note the commits with `git log --oneline <base>..HEAD`.

## 2. Find the spec

In this order: issue references in the commit messages (fetched the way `docs/agents/tracker.md` says; skip this source when that file is missing), a path the user gave, a spec file matching the branch, the done means agreed in this session. Add the technical choices the user picked, from the spec's Decisions, the ticket, the commit messages or this session; in an unattended run, the defaults its decision log records count as picks. Give the reviewer what was agreed in this session word for word, the closing summary the user confirmed and each later pick, not your summary of it. If none exists, the Spec axis reports "no spec" and does not run.

## 3. Find the standards

Every file in the repo that says how code should be written, CODING_STANDARDS.md and CONTRIBUTING.md at least. Add the smell baseline in [references/smells.md](references/smells.md); a documented repo standard always overrides it. Leave out anything a tool already enforces.

## 4. Run the axes in parallel

Start the subagents together. Brief each with the base, the diff commands, the commit list, its sources and [references/brief.md](references/brief.md):

- **Standards**: where does the change break a written standard? Each finding cites the file and the rule. Baseline smells are judgement calls, never hard violations.
- **Spec**: what is missing or partial, what was built that nobody asked for, and what looks implemented but wrong? Brief it with [references/spec.md](references/spec.md): the reviewer lists every behaviour and technical choice in the change, matches each to a source line, and reports the ones no source settles as **Unasked**. Each finding quotes the spec line.

Add a third axis, **Risk**, only for a one-way door: auth, money, deleting or migrating data, concurrency, a public API, or a diff too large to read in one sitting. Brief it with [references/risk.md](references/risk.md).

If `docs/agents/review.md` names a second model family and allows it to see code, run one axis on it. Otherwise every axis shares one model family; say so in the report, because their blind spots overlap.

Without subagents, run each axis as a separate non-interactive session of the agent's CLI (such as `claude -p`, `codex exec` or `pi -p`) given only its brief. If that is not possible either, review the axes one after another yourself and label the report self-reviewed.

## 5. Judge within each axis

Findings are hypotheses: open the cited line before accepting one, and rerun each Risk finding's command. A Risk finding whose rerun does not show the failure is Dismissed; an Unproven one goes no higher than Consider. The judge is not the author either: if you wrote the change, give the axis reports and the diff to a subagent with a fresh context window, or a separate non-interactive session, to sort. Without either, sort them yourself, label the report self-judged, and list every Dismissed finding in full so the user can overrule you. The Spec axis's lists are not sorted. Check each Settled line and move the item to Unasked when the quoted words do not say it; drop an Unasked item only when you can quote the source line that settles it. Sort each axis's findings into:

- **Act on**: real problems that would block a merge.
- **Consider**: legitimate, but fixing now may cost more than it saves.
- **Noted**: valid, not actionable now.
- **Dismissed**: wrong, a preference, or missing context, each with a one-line reason.

## Report

One section per axis, `## Standards`, `## Spec`, and `## Risk` when it ran, each with its four buckets. The Spec section ends with its Unasked list in full: those choices are the user's to keep or reverse. End with one line per axis: how many findings, and the worst one in that axis. Keep the axes apart and rank only within an axis: code can meet every standard and build the wrong thing, or build the right thing and break every standard.
