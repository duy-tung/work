---
name: create-verify
description: Create or refresh the verify skill for an app, a project skill that drives the app the way a user does and saves evidence. Run once per app, and again when the app changes.
license: MIT
disable-model-invocation: true
argument-hint: "[app name]"
---

# Create verify

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Every app needs a scripted way to launch it, drive a feature the way a user would, and capture proof. This skill writes that as a project skill, `verify-<app>`, for the next agent to read cold, mid-task, with no memory of the app.

If `.agents/skills/verify-<app>/` already exists, skip to [Refresh](#refresh).

## 1. Interview the repo

Answer from the code; ask the user only what you cannot observe.

- **Surface**: what a user touches: web UI, CLI or TUI, desktop app, API, mobile app, library. Pick the primary one and note the rest.
- **Run**: how the app starts locally, using the repo's own documented command. Ports, environment variables, seed data, auth.
- **Drive**: how an agent can operate it: existing Playwright or Cypress specs, scripts, a debug port, curl-able endpoints first; otherwise a browser driver for web, a tmux or PTY session for CLI and TUI, plain HTTP for services.
- **Observe**: what evidence exists: screenshots, terminal transcripts, response bodies, logs, exit codes, stored data.
- **Isolate**: whether two instances can run side by side (ports, data directories, profiles). If not, the skill says so and refuses to drive an instance it did not start.

If the app does not build or start as it is, report exactly what fails and ask before changing product code to fix it. A skill written against a broken start teaches wrong steps.

## 2. Write the skill

Write `.agents/skills/verify-<app>/SKILL.md` from [references/verify-template.md](references/verify-template.md), with every section filled from what the interview found: real commands, real selectors, no placeholders left. Add `agents/openai.yaml` beside it with `interface.display_name` and `interface.short_description`. Any helper script is executable and its invocation appears in the skill.

If the repo uses Claude Code (AGENTS.md says so, there is a `.claude/` folder or a CLAUDE.md, or you are Claude Code), also write `.claude/skills/verify-<app>/SKILL.md` from [references/claude-pointer.md](references/claude-pointer.md), with the same name and description.

## 3. Seed the feature map

Create `.agents/skills/verify-<app>/features/README.md` and one file beside it for each of the top 3 to 5 user-facing features (from routes, commands, menus, docs), in the shape of [references/feature-map-example/](references/feature-map-example/README.md). Each file says what the feature is, every way a user reaches it, how to drive it, and what end state proves it works. When seed data lacks a precondition a journey needs, the journey reports a failure and the reason goes in that feature's Gotchas; the journey stays as demanding as the real one.

## 4. Prove the skill before handing it over

Follow the new skill end to end once, as the next agent would: launch, doctor, drive one mapped feature, capture evidence, clean up. Before the first evidence write, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names. Then confirm the evidence still exists where the skill says. Fix what fails, and run the cleanup after every failed attempt so nothing is left running. A skill that was never run is a draft.

Tell the user what the skill covers, what you proved with it, and to run this skill again when the app changes.

## Refresh

A feature map rots as the app changes. Keep it honest, editing only the verify skill's own folder; product code stays untouched.

1. **Index.** Make `features/README.md` list exactly the feature files that exist.
2. **Read from source.** For each feature file, a read-only subagent with a fresh context window explains from the code how that feature works now, cites likely drift, and returns one live recipe. Run them in parallel; without subagents, read them yourself one at a time.
3. **Drive live.** Drive every feature at least once on a fresh, healthy instance. Run doctor before the first drive and after any failure. Evidence survives every cleanup, and nothing a drive started outlives it.
4. **Sort what you found.** A wrong or missing description is doc drift: fix the map. Working behaviour the harness cannot drive is a harness gap: fix the harness and drive it again. Behaviour that is actually broken is a product bug: report it to the user, outside this change.
5. **Report one outcome.** Clean (nothing to change), changed (the corrections, each proven live), or blocked (exactly what stopped you).
