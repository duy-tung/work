---
name: research
description: Investigate a question against primary sources (official docs, standards, source code and papers) and save the cited findings as one Markdown file in the repo. Use when a topic needs researching, when facts about a library, API, protocol or paper are needed, or when reading legwork can run in the background.
license: MIT
---

# Research

Facts about things outside the repo change faster than your training. Read them, do not recall them.

1. **Frame.** Write the question in one sentence, and the decision or task the answer feeds. List what is already known in the repo: search the docs folder and earlier research notes first, and reuse an existing note only after checking its sources still apply to the requested version and date. If it covers the question, cite that note and skip the duplicate write.
2. **Delegate.** Give a background subagent started with a fresh context window the question, the decision it feeds, and the file path to write. Keep working while it reads. Without subagents, do the reading yourself.
3. **Read primary sources.** Use official documentation, standards, release notes, source code, papers and first-party APIs. Follow each claim back to the source that owns it. Note the version or date each source describes.
4. **Write one file.** Save it where the repo keeps such notes; with no convention, use `docs/research/<yyyy-mm-dd>-<slug>.md` and say where. Shape:

   ```
   # <question>
   Answer: <two or three sentences>
   Feeds: <decision or task>
   ## Findings
   - <claim> [source](<url>), <version or date>
   ## Conflicts
   - <where two sources disagree, both cited>
   ## Not found
   - <what the sources did not answer>
   ```

5. **Check.** Every claim has a link that was opened and says what the claim says. Cut any claim you cannot cite, or move it under Not found.

## Reply

The answer in two or three sentences, the path to the file, and the one conflict or gap that matters most.
