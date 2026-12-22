"""Compare the arm with the skill set against the bare agent, case by case on each CLI."""
from math import comb
from statistics import mean, median

# Replies are small counts, where a median would hide most differences.
COSTS = {"input": median, "output": median, "seconds": median, "replies_needed": mean}


def _verdict(rows):
    """A case passes only when every trial passes. One observed violation fails it."""
    seen = {r["verdict"] for r in rows}
    return "FAIL" if "FAIL" in seen else "PASS" if seen == {"PASS"} else None


def _exact(gains, losses):
    """Two-sided exact McNemar test on the cases where the arms differ."""
    n = gains + losses
    return min(1.0, 2 * sum(comb(n, i) for i in range(min(gains, losses) + 1)) / 2 ** n)


def _costs(row):
    tokens = row.get("tokens") or {}
    return dict(input=tokens.get("input"), output=tokens.get("output"),
                seconds=row["seconds"], replies_needed=row["replies_needed"])


def arms(rows):
    """Cases whose expectation exists only inside a skill are listed, never counted as a gain."""
    result = []
    for cli in dict.fromkeys(r["cli"] for r in rows):
        table = {}
        for row in rows:
            if row["cli"] == cli:
                table.setdefault(row["id"], {}).setdefault(row["variant"], []).append(row)
        both = {k: v for k, v in table.items() if v.keys() == {"work", "none"}}
        if not both:
            continue
        shared = {k: v for k, v in both.items() if not any(r.get("convention") for r in v["work"])}
        graded = {k: (_verdict(v["none"]), _verdict(v["work"])) for k, v in shared.items()}
        gains = [k for k, v in graded.items() if v == ("FAIL", "PASS")]
        losses = [k for k, v in graded.items() if v == ("PASS", "FAIL")]
        pairs = []
        for arm in shared.values():
            other = {r["trial"]: r for r in arm["none"]}
            pairs += [(_costs(other[r["trial"]]), _costs(r)) for r in arm["work"]
                      if r["status"] == other[r["trial"]]["status"] == "completed"]
        costs = {}
        for name, middle in COSTS.items():
            known = [(a[name], b[name]) for a, b in pairs if a[name] is not None and b[name] is not None]
            costs[name] = dict(pairs=len(known), none=middle([a for a, _ in known]) if known else None,
                               work=middle([b for _, b in known]) if known else None)
        result.append(dict(
            cli=cli, cases=len(shared), passed={arm: sum(v[i] == "PASS" for v in graded.values())
                                                for i, arm in enumerate(("none", "work"))},
            unclear=[k for k, v in graded.items() if None in v], gains=gains, losses=losses,
            p=_exact(len(gains), len(losses)) if gains or losses else None,
            conventions=sorted(both.keys() - shared.keys()), costs=costs))
    return result
