---
name: explain-term
description: Explain an unfamiliar project or domain term in four parts, from plain meaning to practical checks. Use when the reader asks what a term means or a reply used unfamiliar jargon.
license: MIT
---

# Explain a domain term

Use the reader's language and keep the original term visible. Choose a comparison they already understand.

## 1. Check before you explain

- Look for the term in code, configuration, docs and the relevant glossary. Follow `GLOSSARY-MAP.md` if present. If different areas use the word differently, identify the intended meaning before explaining.
- When the answer depends on the exact version or behaviour of an external system, load the `research` skill and cite the primary source.

## 2. Answer in four parts

Keep each part to one to three sentences.

1. **Meaning** in one plain sentence. Define any unavoidable jargon in a few words.
2. **Software analogy** with one familiar example and the point where the comparison breaks down.
3. **In this project** with a concrete path or an explicit note that no use was found.
4. **What to test** with two to four observable checks. Include a normal case and an edge case. For example, an idempotent create operation should create one record on the first request and leave the count unchanged on an identical retry. Take limits from the contract when available.

End with two or three related terms worth learning next.

## 3. When it does not land

Explain again with one worked example that has real numbers or a real file from the repo. Do not repeat the first wording.

## 4. Write it down

When the person says they understand it, or asks to save it, load the `glossary` skill and record the term in the appropriate context once its meaning is agreed. Keep the glossary entry to what the term is; the analogy and test angles stay in this conversation or in the person's notes.
