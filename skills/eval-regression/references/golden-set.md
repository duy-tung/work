# Golden set layout

One folder, versioned in git, small media kept in git LFS or referenced by a stable path.

```
eval/golden/
  VERSION            # bump on any change to a case
  cases.jsonl        # one case per line
  media/             # input videos and images, or a README naming where they live
```

One case:

```json
{"id": "pick-cup-occluded-03", "tag": "reasoning", "input": {"video": "media/pick-cup-03.mp4", "prompt": "Is the cup still reachable after the box moves?"}, "expect": {"kind": "answer", "value": "yes"}, "rubric": ["mentions the box", "does not invent a second cup"], "source": "real", "added": "2026-12-02"}
```

- `tag`: the layer it tests, such as `reasoning`, `generation`, `transfer`, `action`, `service`.
- `expect.kind`: `answer` (exact or normalized match), `property` (a check a script can run, such as "object count stays 3"), or `rubric` (judged).
- `source`: `real`, `sim` or `synthetic`, so results can be split by where the data came from.
- Add trap cases: a question about an object that is not in the video, a prompt that asks for physically impossible motion, an input at the edge of the allowed length or fps.
- A case that fails for a reason outside the model (a broken file, a wrong label) is fixed or removed with a note, and VERSION goes up.
