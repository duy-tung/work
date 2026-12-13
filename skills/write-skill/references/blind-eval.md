# Blind evaluation of a skill change

## Before running

1. Specify the original, the proposed change, the task and model pairs, the number of trials, the exclusion rules and the acceptance threshold. Name the observable checks first. Reserve a rubric of 3 to 6 criteria for subjective judgements. Keep the rubric and decision rule private from the runs.
2. Pick 3 to 5 realistic prompts from `eval-prompts/<skill>/prompts.md`. Prefix each manual skill prompt with its normal command. When a change could trigger too often, add a negative control that should leave the skill idle. For a multi-part edit, include a version with one clause removed to isolate its effect.
3. Pilot the unchanged skill and check that each task can distinguish a good result from a bad one. Exclude pilot runs from scoring. Freeze the final plan before collecting scored outputs.

## Run matched pairs

Give each run its own clean project and fresh session. Hold the input, repo revision, tools and model settings constant within each pair. Expose only the assigned variant. Keep evaluation files, other variants and identifying labels out of the workspace. Use ordinary project and prompt names.

Run each side at least twice when variation could change the decision. Record the spread, missing runs and reasons for stopping. Check the transcript for the files read, commands run, skill activation and any access to the other variant. Report contaminated runs and exclusions under the rule agreed in advance. Keep sensitive data out of outputs shared for judging.

## Score and decide

Run deterministic checks first. When they settle the question, skip the judge. Otherwise show a fresh judge the rubric and anonymous outputs in both orders, A/B and B/A, using independent sessions. Use another model family only when `docs/agents/review.md` permits sharing the material. Report the family used. Count a preference that reverses with presentation order as a tie. Check whether the judge simply rewards longer answers.

Report the checks, trial counts, exclusions, ties, spread and a short pair of examples when useful. Keep a change only if it clears the preset bar with no regression on required checks. Reject demonstrated regressions. If results fall inside run-to-run noise, evidence is missing or the controls fail, report **INCONCLUSIVE** and keep the original pending a better test.
