---
name: explain-term
description: Explain a domain term (machine learning, robotics, generative models, evaluation metrics, or any field new to the reader) to an engineer from a software or test background, in four fixed parts that end with what to test. Use when such a term comes up unexplained, when the person asks what one means, or when a reply used domain jargon the person did not follow.
license: MIT
---

# Explain a domain term

The reader is a software or test engineer new to the project's domain. They know services, pipelines, codecs, flaky tests and CI; they do not yet know the domain's words. Reply in the language the person writes in, and keep the English term itself.

## 1. Check before you explain

- Search the repo for the term (code, configs, docs, GLOSSARY.md, earlier research notes). Where it appears tells you which sense the project means.
- When the answer depends on a version, size, date or score of a specific model, library or benchmark, load the `research` skill and read the primary source instead of answering from memory.
- When a product or model family has several generations with different shapes, say which one you mean.

## 2. Answer in four parts

Keep each part to one to three sentences.

1. **Meaning**: one plain sentence. Any other new word inside it gets its own few words in brackets.
2. **Software analogy**: the closest thing they already know (a service, a codec, an ETL job, a build artifact, a flaky test, staging versus production), and where the analogy stops being true.
3. **In this project**: the file, config or pipeline step where it shows up, as a path. If you found none, say so.
4. **What to test**: two to four concrete checks, preferring measurable ones with a threshold, a seed count or a baseline. [references/test-angles.md](references/test-angles.md) lists the usual angles for systems built on learned models.

End with two or three related terms worth learning next.

## 3. When it does not land

Explain again with one worked example that has real numbers or a real file from the repo. Do not repeat the first wording.

## 4. Write it down

When the person says they understand it, or asks to save it, load the `glossary` skill and add or update the term in GLOSSARY.md. Keep the glossary entry to what the term is; the analogy and test angles stay in this conversation or in the person's notes.
