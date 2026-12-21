# Learning workspace

Use this when the person wants to learn a topic over several sessions, not for a one-off question. The workspace is a folder the person names, by default `learning/<topic>/` in the repo, or a separate folder when the topic is not about the repo.

| File | Holds |
|---|---|
| `MISSION.md` | Why they are learning this, in their words: the job it serves. Ask once if it is missing. Every lesson ties back to it. |
| `RESOURCES.md` | Primary sources found so far, one line each: link, what it covers, how far to trust it. Fill it before teaching from memory. [Recheck](../SKILL.md#2-dig-in-two-directions) the links you cite in each lesson. |
| `lessons/0001-<slug>.md` | One lesson each: one tightly scoped thing, short enough to finish in minutes, one tangible win, one primary source to read, two or three recall questions at the end. |
| `records/0001-<slug>.md` | What they learned and what still confuses them, written after each lesson. Read these to pick the next lesson just past what they can already do. |

Rules:

- Knowledge first, then practice. Practice uses retrieval: questions they answer from memory, spaced over sessions, with immediate feedback.
- In a multiple-choice question, every option has the same length and the right answer moves position.
- Terms go in the project's GLOSSARY.md, not in a separate list; load the `glossary` skill.
- When the mission changes, confirm with the person, update `MISSION.md`, and write a record of why.
