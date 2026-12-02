---
name: reframe
description: Teach the expert words for what you are building or testing, borrow terms from neighbouring fields, then rewrite your description with them.
license: MIT
disable-model-invocation: true
argument-hint: "<what you are building or testing, in your own words>"
---

# Reframe

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Give the person the words experts use for what they are doing, so they can read the literature and ask agents for the right thing. Start from their own files, code and description, not a summary.

1. **Name the problem.** If the description could name more than one problem, list the two or three it could be, each with the one term that names it and the sign that tells it apart. Pick the most likely one and say why.
2. **Terms.** Give 8 to 12, ranked by how much each would change what gets built or tested. For each: the word, its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way with a link, and what it lets them ask an agent for.
3. **Neighbouring fields.** Pick 2 or 3 fields that solved the same shape of problem under other names. For each: what carries over, where the analogy breaks, and which terms come back.
4. **Blind spots.** Name what they did not mention but should care about.
5. **Rewrite** their description with the new words.

Open every link and confirm it uses the term that way; cut any citation you cannot confirm. Offer to add the terms that matter to GLOSSARY.md.
