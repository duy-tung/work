---
name: code-review
description: Review a branch, PR or working change against standards and spec. Use for review requests, project requirements, material risks and unattended acceptance. Match depth to risk.
license: MIT
---

# Code review

Keep review independent of the author. For a routine, reversible change use one fresh reviewer for Standards and Spec, reported separately. That reviewer can also verify by running the acceptance checks independently when permitted. Reuse a completed review only for the same scope, requirements, review depth and tested state (including uncommitted and untracked inputs). After a fix, revisit affected findings and changed paths. For high risk, explicit multi-axis requests or project requirements, give each axis its own fresh context, without the author's reasoning or other reports.

## 1. Pin the fixed point

Use what the user named: a commit, branch, tag, `main`, `HEAD~3`. If they named none, use the default branch and say so. Take the base as `git merge-base <fixed-point> HEAD`; stop here if it does not resolve. The change under review is everything since the base, committed or not: `git diff <base>` for tracked files, plus the untracked files `git status --porcelain` lists. Stop if both are empty. Note the commits with `git log --oneline <base>..HEAD`.

## 2. Find the spec

In this order: issue references in the commit messages (fetched the way `docs/agents/tracker.md` says; skip this source when that file is missing), a path the user gave, a spec file matching the branch, the done means agreed in this session. Add the technical choices the user picked, from the spec's Decisions, the ticket, the commit messages or this session; in an unattended run check logged defaults against the authority granted by the contract. Flag choices beyond that authority. Check that the reviewer can read every cited spec and evidence file. For chat-only sources, include in the brief what was agreed in this session word for word, the closing summary the user confirmed and each later pick, not your summary of it. If none exists, the Spec axis reports "no spec" and does not run.

## 3. Find the standards

Every file in the repo that says how code should be written, CODING_STANDARDS.md and CONTRIBUTING.md at least. Add the smell baseline in [references/smells.md](references/smells.md); a documented repo standard always overrides it. Leave out anything a tool already enforces.

## 4. Assign the review

Before sharing a brief, check the configured reviewer against the user's grants, project policy (including `docs/agents/review.md`) and any run contract. Respect separate limits for code and chat. Never change models or expand access to get around a restriction.

Run separate axes in parallel when available. Brief each reviewer with the base, diff commands, commits, sources and [references/brief.md](references/brief.md). A single reviewer applies the brief once per applicable axis.

- **Standards**: where does the change break a written standard? Each finding cites the file and the rule. Baseline smells are judgement calls, never hard violations.
- **Spec**: what is missing or partial, what was built that nobody asked for, and what looks implemented but wrong? Brief it with [references/spec.md](references/spec.md): the reviewer lists every behaviour and technical choice in the change, matches each to a source line, and reports the ones no source settles as **Unasked**. Each finding quotes the spec line.

High risk includes auth, money, deletion or migration of data, concurrency, public APIs, other hard-to-undo changes and diffs too large for one sitting. Add a separate **Risk** reviewer for these or when requested, using [references/risk.md](references/risk.md).

If `docs/agents/review.md` assigns a second family to an axis, follow that policy within the approved scope. Otherwise use the configured reviewer. When multiple axes share one model family, note their shared blind spots.

If subagents are unavailable, use separate sessions only when permitted. Otherwise label the result self-reviewed. Independent review is mandatory for high risk, material unresolved risks, unattended acceptance and explicit user or project requirements. If unavailable, mark review incomplete and keep the work open.

## 5. Judge within each axis

Findings are hypotheses: open the cited line before accepting one, and rerun each Risk finding's command. A Risk finding whose rerun does not show the failure is Dismissed; an Unproven one goes no higher than Consider. For routine work the same independent reviewer can judge the findings. For high risk or required separation, have a non-author outside the review contexts judge them, using a fresh agent if needed. If no such judge is available, mark required separation incomplete, sort findings provisionally, label the report self-judged, and list every Dismissed finding in full so the user can overrule you. The Spec axis's lists are not sorted. Check each Settled line and move the item to Unasked when the quoted words do not say it; drop an Unasked item only when you can quote the source line that settles it. Sort each axis's findings into:

- **Act on**: real problems that would block a merge.
- **Consider**: legitimate, but fixing now may cost more than it saves.
- **Noted**: valid, not actionable now.
- **Dismissed**: wrong, a preference, or missing context, each with a one-line reason.

## Report

Report each axis separately. Include all supported findings and any unchecked scope. Omit empty buckets. Distinguish a clean review from an incomplete one. The Spec section ends with its Unasked list in full: those choices are the user's to keep or reverse. End with one line per axis: how many findings, and the worst one in that axis. Keep the axes apart and rank only within an axis: code can meet every standard and build the wrong thing, or build the right thing and break every standard.
