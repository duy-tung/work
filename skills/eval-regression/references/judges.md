# Judges

A judge is an assertion that reads. It is only as good as its agreement with people, so check it.

## Brief

Give each judge, and nothing else: the case input, one output, the rubric or expected property, and this shape to return:

```
case: <id>
verdict: pass | fail | unsure
criteria: <one line per rubric item: met | not met, and the evidence in the output>
note: <one sentence>
```

The judge never sees which side produced the output, other outputs for the same case, or the expected winner. Shuffle the order in which outputs reach judges.

## Video outputs

Judges that cannot watch video get frames sampled at a fixed rate plus the prompt. Rubric items for generated video usually cover: the prompt is followed; physics holds (gravity, contact, no passing through solids, no objects appearing or vanishing); geometry and identity stay consistent across frames and views; no visual artefacts (warping, flicker, smeared hands).

## Calibration

Before trusting a judge on a new rubric, have a person label 20 to 30 outputs and run the judge on the same ones. Report the agreement rate. Below about 80% agreement, sharpen the rubric or change the judge before using it for a verdict. Repeat when the rubric or judge model changes.

## Disagreement

Two judges that disagree on a case mark it `contested`. Report contested cases by id; when more than 10% of cases are contested, the verdict is inconclusive.
