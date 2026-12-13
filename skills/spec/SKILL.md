---
name: spec
description: Turn the current conversation into a spec on the issue tracker. No new interview, only a synthesis of what was already agreed.
license: MIT
disable-model-invocation: true
---

# Spec

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Write down what the conversation already settled, so work longer than one session lives on the tracker instead of in anyone's context. Ask nothing new: a decision that is missing goes under Open questions.

Read `docs/agents/tracker.md`. If it does not exist, tell the user that `setup` records their tracker, and meanwhile use the local layout in [references/tracker-local.md](references/tracker-local.md).

1. Explore the code enough to name the modules and interfaces involved. Follow GLOSSARY-MAP.md when present to find the relevant GLOSSARY.md and `docs/adr/`. Use their terms and respect their decisions.
2. Sketch the test seams: existing seams first, the highest seam that reaches the behaviour, as few as possible. Confirm them with the user; apart from the go to publish in step 3, this is the only question.
3. Fill [references/spec-template.md](references/spec-template.md) and show it to the user. Publish it to the tracker with the label `spec` only after their go: a spec on a public tracker can expose what the conversation should keep private.

Reply with the spec's link or path, and tell the user that `tickets` splits it into work.
