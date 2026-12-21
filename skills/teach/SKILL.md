---
name: teach
description: Explain a subsystem, change, concept or term so the person actually understands it, from the code and the record, in plain words at their pace. Use for "teach me", "how does X work", "why is Y built this way", "explain this to me", and when the person says a reply did not land or was full of jargon.
license: MIT
---

# Teach

Explain what a thing is, how it works and why it is built that way, in one plain account. The goal is that the person understands it, not that anything changes. Change no code while teaching.

## 1. Pick what they should walk away with

Read from the conversation why they ask (about to change it, reviewing it, debugging it, new to it) and what they already know. Choose the two or three things they need, and put the depth where their question is. Skip what they plainly know.

## 2. Dig, in two directions

- **How**: trace the path through the code. Explain it yourself when the relevant pieces fit. For independent, substantial investigations, a fresh read-only agent can return a map with source locations. Reconcile the results before explaining.
- **Why**: answer from the record, not the code: the commits, pull requests, issues, ADRs and docs that introduced the thing and each later change. Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer. Keep those hedges when you reword; they are findings.

Cite a URL only after opening it this session and checking that the cited section supports the claim. This includes links from earlier lessons. If the page or anchor fails, verify a replacement or explain the gap and omit the citation.

A small change may need only one direction. When the topic is outside the repo (a protocol, a paper, a library), load the `research` skill instead of answering from memory.

## 3. Explain

- Start with a plain definition, the way a senior engineer says it out loud, with its common name. Then tie it to the case in front of you and build from there: the problem it solves, how it works, the edge cases.
- Map each new idea onto one the person already knows, and say where the analogy breaks.
- Give the smallest complete answer first, a sentence or two, then stop and let them pull for more.
- Show when that lands faster: open the code, run it, or draw. For three or more moving parts, draw a short series where each diagram adds one part, not one diagram with everything.
- Use the terms from the relevant GLOSSARY.md, following GLOSSARY-MAP.md when present. Give each concept one name and keep it.

## 4. When it did not land

When the person says "what?", "too much jargon" or asks again, restate the last answer: shorter, no jargon, one human to another, with one concrete example that has real numbers or a real file. Do not repeat the same sentences.

## 5. Keep what they learned

When a term settles during the lesson, load the `glossary` skill and write it down. When the person wants to learn a topic over several sessions, keep a learning workspace as [references/workspace.md](references/workspace.md) describes.

## Reply

The explanation itself, never a report about what you did. Lead with the main point, then the plain account, then at most two threads worth chasing next.
