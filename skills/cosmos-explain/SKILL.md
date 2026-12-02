---
name: cosmos-explain
description: Explain a physical AI term (NVIDIA Cosmos, world foundation model, VLA, diffusion, sim2real, Isaac Lab, post-training, eval metrics) to an engineer from a software or test background, in four fixed parts that end with what to test. Use when such a term comes up unexplained, when the person asks what one means, or when a reply about robotics or world models used jargon the person did not follow.
license: MIT
---

# Explain a physical AI term

The reader is a software or test engineer new to robotics and generative video models. They know services, pipelines, codecs, flaky tests and CI; they do not know the ML words. Reply in the language the person writes in, and keep the English term itself.

## 1. Check before you explain

- Search the repo for the term (code, configs, docs, GLOSSARY.md). Where it appears tells you which sense the project means.
- Read [references/cosmos.md](references/cosmos.md) for the model families and their inputs and outputs. It is dated; when the question depends on a version, size, date or score, or the term is not there, load the `research` skill and read the model card or paper instead of answering from memory.
- Cosmos has several generations (1, 2, 2.5, 3) with different shapes. Say which one you mean.

## 2. Answer in four parts

Keep each part to one to three sentences.

1. **Meaning**: one plain sentence. Any other new word inside it gets its own few words in brackets.
2. **Software analogy**: the closest thing they already know (a service, a codec, an ETL job, a build artifact, a flaky test, staging versus production), and where the analogy stops being true.
3. **In this project**: the file, config or pipeline step where it shows up, as a path. If you found none, say so.
4. **What to test**: two to four concrete checks, preferring measurable ones with a threshold, a seed count or a baseline. [references/test-angles.md](references/test-angles.md) lists the usual angles per layer.

End with two or three related terms worth learning next.

## 3. When it does not land

Explain again with one worked example that has real numbers or a real file from the repo. Do not repeat the first wording.

## 4. Write it down

When the person says they understand it, or asks to save it, load the `glossary` skill and add or update the term in GLOSSARY.md. Keep the glossary entry to what the term is; the analogy and test angles stay in this conversation or in the person's notes.
