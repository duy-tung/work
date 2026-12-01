---
name: write-skill
description: Write, edit and prune skills and the agent files every session loads (SKILL.md, AGENTS.md, CLAUDE.md). Use when creating or changing a skill, or when editing an always-loaded instruction file.
license: MIT
---

# Write a skill

## Before adding anything

Add a skill, a rule or a check only when the same failure has happened twice, and only when the behaviour cannot be composed from what already exists. A first occurrence goes on the append-only watch list `docs/agents/failures.md`, one line each: `- <date>: <what went wrong> (class: <short name>)`. Two lines with the same class make a repeat.

Prefer structure to prose. A rule a tool can enforce becomes a type, a lint rule, a hook or a CI job whose error message says how to fix it. Prose is for judgement calls.

## Choose who can invoke it

- **User-invoked**, the default: only a person typing its name runs it, and in harnesses that honour the flag (Claude Code, Codex and Pi do) it costs no context until then. Set `disable-model-invocation: true` in the frontmatter and `allow_implicit_invocation: false` under `policy` in `agents/openai.yaml`, and keep the two in sync. The description is a one-line summary for a person browsing commands.
- **Model-invoked**: the agent or another skill can reach it, and its description sits in every session. Reserve it for disciplines and references the agent must reach on its own or another skill loads. The description is a pointer: what it is, then each distinct situation that should trigger it, with the leading word first.

A user-invoked skill can load model-invoked skills and never another user-invoked one; for those, it tells the user what to run.

## Frontmatter and layout

- `name` equals the folder name: lowercase letters, digits and single hyphens, at most 64 characters. `description` is at most 1024 characters, without angle brackets.
- Every skill has `agents/openai.yaml` with `interface.display_name` and `interface.short_description`.
- SKILL.md orchestrates: who does what, in what order, and how they know it is done. Material only some branches need goes in a file beside it, behind a one-line pointer that says when to read it. Aim for one screen.
- Every link stays inside the skill's own folder, so the skill works when installed alone.
- To compose, write "Load the `<name>` skill", one model-invoked skill per sentence.
- Start every subagent with a fresh context window. Some harnesses (Codex, for one) fork the current conversation by default, and a fork carries the context the subagent was meant to escape.
- A subagent returns a fixed shape the next step can use without guessing. Brief it with pointers (paths to the spec, the ticket, the notes) instead of pasted content.

## Writing

- End each step on a **completion criterion** the agent can check, and make it demanding: "every feature driven once" beats "drive the app".
- Use **leading words** the model already knows, such as _tight_, _red_, _frontier_, _seam_ and _tracer bullet_, instead of spelling the idea out each time.
- Say what to do. A prohibition pulls the forbidden behaviour into view; keep one only as a hard guardrail, paired with the behaviour you want.
- Keep each meaning in one place. Point at config files, scripts and `--help` output instead of restating them.

## Pruning

Hunt **no-ops**: sentences the model already follows by default. Test one by deleting it and rerunning the same prompts; if behaviour does not change, delete the whole sentence. Delete a line as soon as the behaviour it describes changes. A skill should get shorter as it gets better.

## Checking a change

Judge a skill change by behaviour, not by reading it. Keep a few organic prompts for the skill in `eval-prompts/<skill>/` and rerun them before and after, blind, as [references/blind-eval.md](references/blind-eval.md) describes.

When the skills ship as a set other people install, also follow [references/release.md](references/release.md).
