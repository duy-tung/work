"""Compare one family's independent observations with its frozen case expectations."""
import argparse
import json
from pathlib import Path
import sys


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result


def read_json(path):
    with path.open(encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=unique)


def load_cases(family):
    groups = read_json(Path(__file__).with_name("cases.json"))
    if family not in groups:
        raise ValueError(f"choose a family from {', '.join(groups)}")
    seen = set()
    cases = {}
    for name, group in groups.items():
        if not group["cases"] or not all(group[key] for key in ("skill", "setup", "evidence")):
            raise ValueError(f"incomplete family: {name}")
        for case in group["cases"]:
            key, expected = case["id"], case["expect"]
            if not key or key in seen or not case["given"] or not case["turns"]:
                raise ValueError(f"incomplete or duplicate case: {key}")
            if not isinstance(expected, dict) or not expected or any(
                type(v) not in (bool, int, str) for v in expected.values()
            ):
                raise ValueError(f"invalid expectations: {key}")
            seen.add(key)
            if name == family:
                cases[key] = expected
    return cases


def assess(cases, observations):
    if not isinstance(observations, dict) or observations.keys() - cases.keys():
        raise ValueError("expected an object keyed by case IDs from this family")
    results = {}
    for key, expected in cases.items():
        row = observations.get(key, {})
        if not isinstance(row, dict):
            raise ValueError(f"{key}: observations must be an object")
        extra = row.keys() - expected.keys()
        if extra:
            raise ValueError(f"{key}: unexpected fields: {', '.join(sorted(extra))}")
        missing = [field for field in expected if row.get(field) is None]
        wrong = [field for field, want in expected.items() if field not in missing
                 and (type(row[field]) is not type(want) or row[field] != want)]
        verdict = "FAIL" if wrong else "INCONCLUSIVE" if missing else "PASS"
        results[key] = {"verdict": verdict, "wrong": wrong, "missing": missing}
    verdicts = {row["verdict"] for row in results.values()}
    overall = "FAIL" if "FAIL" in verdicts else "PASS" if verdicts == {"PASS"} else "INCONCLUSIVE"
    return overall, results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("family")
    parser.add_argument("observations", type=Path)
    args = parser.parse_args()
    try:
        verdict, results = assess(load_cases(args.family), read_json(args.observations))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print(f"INCONCLUSIVE: {exc}", file=sys.stderr)
        return 2
    print(json.dumps({"verdict": verdict, "cases": results}, indent=2))
    return {"PASS": 0, "FAIL": 1, "INCONCLUSIVE": 2}[verdict]


if __name__ == "__main__":
    sys.exit(main())
