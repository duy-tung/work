# Blind eval for a skill change

1. **Frame.** Name the change under test and write 3 to 6 concrete success criteria. Only the judge sees them.
2. **Prompts.** Write 3 to 5 prompts a user would really type for this skill, with no hint of what is measured. Keep them in `eval-prompts/<skill>/prompts.md` and reuse them for every change to the skill. A user-invoked skill gets its command in front of each prompt, the way a user would type it.
3. **Sanitize.** Give each run its own directory with a project-like name. Keep words that reveal the measuring (eval, judge, rubric, score, compare, benchmark, experiment) out of every path, file and prompt a run can see; words the task itself needs, such as "test" for a testing task, stay. Never tell a run that other runs exist.
4. **Run.** The same prompt once with the old skill and once with the new, each in a fresh session.
5. **Judge.** One judge scores both sets in one pass on one scale, seeing them only as A and B. Use a different model family when you have one and `docs/agents/review.md` allows it to see the code and transcripts involved; otherwise use a fresh session of the same family and say so.
6. **Read the transcripts.** Grade what each run did (files opened, commands run, output produced) from its transcript, never from its own account of what it did.
7. **Decide.** Keep the change only if the new version does at least as well on every criterion. Where you and the judge disagree, read the outputs yourself: either a model is biased or a criterion is ambiguous.
