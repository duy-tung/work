---
name: eval-regression
description: Run a golden set against a new model checkpoint or config, several seeds per case and several judges per output, compare with the baseline by threshold, and give a pass or fail verdict with evidence.
license: MIT
disable-model-invocation: true
argument-hint: "<candidate checkpoint or config> [baseline] [golden set path]"
---

# Eval regression

Run this skill only when the user asked for it by name, as a command or in words. If you loaded it on your own, stop and tell the user what it does and how to start it.

Generative models give a different output on every run, so one run and one opinion prove nothing. Spend tokens on repeats and on independent judges instead.

## 1. Pin what is compared

Write down, before running anything: the candidate and the baseline (checkpoint id or hash, engine, precision such as BF16 or FP8, sampling settings), the golden set path and its version, and the decision the result feeds. A side you cannot name exactly is not comparable; stop and ask.

## 2. Check the golden set

The set lives where the repo keeps it; with none, propose `eval/golden/` in the layout of [references/golden-set.md](references/golden-set.md) and ask before creating it. Check every case has an input, an expected property or rubric, and a tag for its layer. Report the count per tag. Fewer than 20 cases is a smoke test: say so in the verdict.

## 3. Agree the bar first

For each metric, write the threshold that would fail the candidate and the noise you expect between runs, before you see any candidate output. Take thresholds from the repo's docs or the last report; ask the user when there are none. A bar set after seeing the numbers is not a bar.

## 4. Run

- Each case runs K times per side with seeds recorded (default K = 5; K = 1 only for a fully deterministic path, and prove it is deterministic by running twice).
- Run both sides on the same hardware, alternating (A, B, A, B) so warmup and drift favour neither.
- Store every output with its case id, side, seed, checkpoint, config and timestamp under `.work/<slug>/eval/`. Before the first write, run `git check-ignore -q .work/`; if it fails, add `.work/` to the file `git rev-parse --git-path info/exclude` names.
- Count errors, empty outputs, truncations and timeouts as their own metric. A fast failure is not a fast success.

## 5. Judge

Score each output with automatic metrics where they exist, and with 2 or 3 judges for anything that needs reading or watching. Judges follow [references/judges.md](references/judges.md): each is a subagent started with a fresh context window, sees one output and the rubric, never the side label, and returns a fixed shape. Use different model families when available. Where judges disagree on a case, put it in the report; do not average it away.

## 6. Compare

Per metric: median and spread per side, the difference, and whether it is outside the run-to-run noise. Use a rank-sum test or bootstrap interval when the call is close. Break the result down by tag so a gain in one layer cannot hide a loss in another. For latency, throughput or memory numbers, also answer the questions in [references/perf.md](references/perf.md).

## 7. Verdict

Load the `prove` skill for the evidence rules, then give one verdict per metric and one overall:

- **PASS**: every metric within its bar.
- **FAIL**: a metric outside its bar, with the cases that drove it.
- **INCONCLUSIVE**: too few cases, judges in disagreement on many cases, an unpinned side, or uncounted errors.

## Reply

```
Compared: <candidate> vs <baseline>, golden set <path>@<version>, <N> cases x <K> seeds
Bar: <metric: threshold, expected noise>, one per line
Results: <metric: baseline median (spread) -> candidate median (spread), outside noise yes or no>
By tag: <only the tags that moved>
Worst cases: <up to 5 case ids, with what changed and the judges' notes>
Judges: <models, agreement rate, cases in disagreement>
Errors: <count per side>
Evidence: <path>
Verdict: <PASS | FAIL | INCONCLUSIVE>
```

To stress the result, the user can run `interrogate` on the report.
