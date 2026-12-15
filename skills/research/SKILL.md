---
name: research
description: Check a library, API, standard or research question against primary sources. Cite versions or dates. Save a note when requested or required by the project.
license: MIT
---

# Research

Facts about things outside the repo change faster than your training. Read them, do not recall them.

1. **Frame.** Write the question in one sentence, and the decision or task the answer feeds. List what is already known in the repo: search the docs folder and earlier research notes first, and reuse an existing note only after checking its sources still apply to the requested version and date. If it covers the question, cite that note and skip the duplicate write.
2. **Choose the reader.** Handle a focused lookup yourself. Delegate only when independent lines of inquiry, a large context or a specialist tool justify the handoff. Give a reader the question and the decision it informs. A read-only reader returns findings and citations to the parent.
3. **Read primary sources.** Use official documentation, standards, release notes, source code, papers and first-party APIs. Follow each claim back to the source that owns it. Note the version or date each source describes.
4. **Choose the output.** Answer in chat by default. Save one note when the user asks or the project requires it and writing is allowed. In a read-only task, return the findings in chat and flag any missing deliverable. One authorized writer saves the note after checking the sources, in the project's usual location or `docs/research/<yyyy-mm-dd>-<slug>.md`. Use this format for a saved note:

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

Answer briefly with sources and the material gap, if any. Include the path only if you saved or reused a note.
