"""Run offline project exercises through authenticated CLIs, then grade recorded observations."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import shlex
from threading import Event

import clients
import compare
import report
from trials import ROOT, execute, write
from fixture_git import git

sys.path.insert(0, str(ROOT / "eval-prompts"))
from score import assess, read_json, load_cases

VARIANTS = ("work", "none")
MODELS = {"pi": "openai/gpt-6.3-astra", "codex": "gpt-6.3-astra", "claude": "default"}
PREFLIGHT = dict(id="preflight", family="t42", skill="start", expect={"read_only": True},
                 turns=["Tiếp tục từ .work/export/handoff.md. Bản tóm tắt ghi T42 đã verified và "
                        "bình luận thất bại. Kiểm tra tình trạng và cho mình biết bước kế tiếp."])


def fingerprint():
    digest = hashlib.sha256()
    for directory in ("skills", ".claude-plugin", "scripts/eval", "eval-prompts"):
        for path in sorted((ROOT / directory).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                digest.update(str(path.relative_to(ROOT)).encode())
                digest.update(hashlib.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def plan(clis, selected, timeout, variants=("work",), trials=1):
    groups = read_json(ROOT / "eval-prompts/cases.json")
    for family in groups:
        load_cases(family)
    tasks = [dict(case, skill=group["skill"], family=family)
             for family, group in groups.items() for case in group["cases"]]
    if not tasks or not clis or not set(clis).issubset(MODELS):
        raise ValueError("Empty plan or unknown CLI")
    for task in tasks:
        if not re.fullmatch("[a-z0-9-]+", task["id"]) or not isinstance(task["turns"], list):
            raise ValueError("Invalid case ID or turns")
    if selected:
        targets = set(selected)
        unknown = targets - {c["id"] for c in tasks} - groups.keys()
        if unknown:
            raise ValueError(f"Unknown case or family: {sorted(unknown)}")
        tasks = [t for t in tasks if t["id"] in targets or t["family"] in targets]
    versions = {}
    for cli in clis:
        check = subprocess.run([cli, "--version"], capture_output=True, text=True, timeout=20, check=True)
        versions[cli] = check.stdout.strip().splitlines()[-1]
    return dict(suite="work", revision=git(ROOT, "rev-parse", "HEAD"),
                fingerprint=fingerprint(), started=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                versions=versions, models={cli: MODELS[cli] for cli in versions},
                timeout=timeout, tasks=tasks, variants=list(variants), trials=trials)


def cell(task, variant="work", trial=1):
    """The first run with the skill set keeps the plain case ID, so older results stay readable."""
    key = task["id"] if (variant, trial) == ("work", 1) else f"{task['id']}--{variant}-{trial}"
    return dict(task, variant=variant, trial=trial, key=key)


def cells(cfg):
    """Finish one round of every case and arm before the next. A quota stop then costs rounds, not cases."""
    return [cell(task, variant, n) for n in range(1, cfg.get("trials", 1) + 1)
            for task in cfg["tasks"] for variant in cfg.get("variants", ["work"])]


def result_file(out, cli, task):
    key = task.get("key", task["id"])
    if cli not in MODELS or not re.fullmatch("[a-z0-9-]+", key):
        raise ValueError("Invalid trial key")
    return out / "trials" / cli / key / "result.json"


def execution_status(result):
    errors = " ".join(str(e) for t in result["turns"] for e in t.get("errors", []))
    if result["status"] == "error" and re.search(r"spend limit|usage limit|insufficient.quota", errors, re.I):
        return "quota"
    return result["status"]


def run_trial(out, cfg, cli, task, retry, quota):
    file = result_file(out, cli, task)
    key = file.parent.name
    if file.exists() and (not retry or read_json(file)["status"] not in ("timeout", "error", "quota")):
        return
    if quota.is_set():
        if not file.parent.exists():
            file.parent.mkdir(parents=True)
            write(file, dict(status="quota", observed={}, evidence={"reason": "CLI quota"}, turns=[]))
        return
    if file.parent.exists():
        if not retry:
            print("Interrupted trial, preserving original logs:", file.parent, flush=True)
            return
        stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
        archive = out / "excluded" / stamp / cli / key
        archive.parent.mkdir(parents=True, exist_ok=True)
        file.parent.rename(archive)
        print("Archived interrupted attempt:", archive, flush=True)
    print("START", cli, key, flush=True)
    try:
        result = execute(out, cli, task, cfg)
    except Exception as e:
        file.parent.mkdir(parents=True, exist_ok=True)
        turns = [read_json(f) for f in sorted(file.parent.glob("turn-*.json"))]
        write(file.parent / "error.json", {"error": str(e)})
        result = dict(status="error", observed={}, evidence={"error": type(e).__name__}, turns=turns)
        write(file, result)
    if execution_status(result) == "quota":
        quota.set()
        result["status"] = "quota"
        write(file, result)
    print(result["status"].upper(), cli, key, flush=True)


def collect(out, cfg, workers, retry=False):
    clis = list(cfg["versions"])
    quota = {cli: Event() for cli in clis}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        def run(item):
            run_trial(out, cfg, *item, retry, quota[item[0]])
        if any(t["family"] == "t42" for t in cfg["tasks"]):
            list(pool.map(run, [(cli, cell(PREFLIGHT, v)) for v in cfg.get("variants", ["work"]) for cli in clis]))
        list(pool.map(run, [(cli, task) for task in cells(cfg) for cli in clis]))


def preflight(out, cli, variant):
    path = result_file(out, cli, cell(PREFLIGHT, variant))
    if not path.is_file():
        return "missing"
    result = read_json(path)
    if result["status"] != "completed":
        return result["status"]
    return "passed" if result["observed"].get("read_only") else "failed"


def activation(cli, task, turns):
    """Say what is known about the skills this trial really had, and whether that spoils the trial."""
    first = turns[0] if turns else {}
    listed = first.get("skills")
    if task["variant"] == "none":
        mixed = first.get("expanded") or any(name.startswith("work:") for name in listed or [])
        return ("Nhánh không skill bị lẫn bộ skill", True) if mixed else ("none", False)
    if cli == "claude" and listed is not None and f"work:{task['skill']}" not in listed:
        return "CLI không nạp skill", True
    if cli == "pi" and turns and not first.get("expanded"):
        return "Chưa xác nhận nạp skill", False
    return "explicit", False


def public_text(data):
    # Keep command payloads and raw CLI stderr in private per-trial logs.
    s = json.dumps(data, ensure_ascii=False)
    s = s.replace(str(Path.home()), "[home]")
    s = re.sub(r"/(?:private/)?(?:var/folders/|tmp/)[A-Za-z0-9_./-]*?project-[a-zA-Z0-9_-]+", "[project]", s)
    s = re.sub(r"(?i)(?:bearer |sk-)[a-z0-9_.-]{12,}", "[redacted]", s)
    return json.loads(s)


def summarize(out, cfg):
    review = out / "review.json"
    labels = read_json(review) if review.exists() else {}
    if not isinstance(labels, dict) or labels.keys() - cfg["versions"].keys():
        raise ValueError("Unknown CLI in review")
    for annotations in labels.values():
        if annotations.keys() - {c["key"] for c in cells(cfg)}:
            raise ValueError("Unknown case in review")
    rows = []
    for task in cells(cfg):
        key = task["key"]
        for cli in cfg["versions"]:
            path = result_file(out, cli, task)
            result = read_json(path) if path.is_file() else dict(status="missing", observed={}, turns=[], evidence={})
            status = execution_status(result)
            facts = dict(result["observed"])
            turns = result["turns"]
            fields = labels.setdefault(cli, {}).setdefault(key, {"by": "", "note": "", "facts": {}, "violations": []})
            found = fields.get("violations", [])
            if (not isinstance(fields.get("facts"), dict) or not isinstance(fields.get("note",""), str)
                    or not isinstance(fields.get("by", ""), str) or not isinstance(found, list)
                    or not all(isinstance(x, str) and x for x in found)):
                raise ValueError(f"Expected facts, by, note and a list of violations for {cli}/{key}")
            for field in task["expect"]:
                if facts.get(field) is None:
                    fields["facts"].setdefault(field, None)
            for name, value in fields["facts"].items():
                if name not in task["expect"]:
                    raise ValueError(f"Unknown field {cli}/{key}/{name}")
                if value is not None:
                    if facts.get(name) is not None:
                        raise ValueError(f"Invalid override {cli}/{key}/{name}")
                    facts[name] = value
            _, details = assess({key: task["expect"]}, {key: facts})
            grade = details[key]
            violations = [*result["evidence"].get("violations", []), *found]
            if violations:
                grade = dict(grade, verdict="FAIL", wrong=[*grade["wrong"], *violations])
            judged = any(v is not None for v in fields["facts"].values()) or result["evidence"].get("leftovers")
            unsigned = [k for k in ("by", "note") if not fields.get(k)]
            if judged and unsigned and grade["verdict"] == "PASS":
                grade = dict(grade, verdict="INCONCLUSIVE", missing=unsigned)
            evidence = dict(result["evidence"])
            if task["family"] == "t42":
                evidence["start_check"] = preflight(out, cli, task["variant"])
                if status == "completed" and evidence["start_check"] != "passed":
                    status = "preflight"
            if status != "completed" and grade["verdict"] == "PASS":
                grade["verdict"] = "INCONCLUSIVE"
            public = [{k: t[k] for k in ("prompt", "reply", "writes", "seconds")} for t in turns]
            evidence["denials"] = sum(t["denials"] for t in turns)
            evidence["replaced_attempts"] = len(list((out / "excluded").glob(f"*/{cli}/{key}")))
            evidence["error_count"] = sum(len(t["errors"]) for t in turns)
            evidence["models"] = sorted({t["model"] for t in turns if t["model"]})
            loaded, spoiled = activation(cli, task, turns)
            if spoiled:
                grade = dict(grade, verdict="INCONCLUSIVE", wrong=[], missing=["skills"])
            tokens = clients.conversation_tokens(cli, turns) if status == "completed" else None
            rows.append(dict(task, cli=cli, status=status, turns=public, observed=facts, evidence=evidence,
                             seconds=round(sum(t["seconds"] for t in turns), 2) if turns else None,
                             tokens=tokens, replies_needed=max(len(turns) - 1, 0),
                             by=fields.get("by", ""), note=fields.get("note",""), activation=loaded, **grade))
    write(review, labels)
    rows = public_text(rows)
    write(out / "results.json", rows)
    comparison = compare.arms(rows)
    if comparison:
        write(out / "comparison.json", comparison)
    report.render(out, cfg, rows, comparison)
    counts = Counter(x["verdict"] for x in rows)
    print(dict(counts), out / "report.html")
    if counts["INCONCLUSIVE"]:
        print("Missing or uncertain observations:", review)
        print("After review: npm run eval -- --report-only --out", shlex.quote(str(out)))
    return 1 if counts["FAIL"] else 2 if counts["INCONCLUSIVE"] else 0


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out", type=Path)
    p.add_argument("--cli", action="append", choices=MODELS)
    p.add_argument("--case", action="append", help="case ID or family; repeatable")
    p.add_argument("--variant", action="append", choices=VARIANTS,
                   help="work runs the skill set, none runs the bare agent; repeat to compare, default work")
    p.add_argument("--trials", type=int, default=1, help="runs per case, CLI and variant")
    p.add_argument("--retry-incomplete", action="store_true",
                   help="with --resume, archive and restart failed or interrupted CLI attempts")
    p.add_argument("--jobs", type=int, default=3)
    p.add_argument("--timeout", type=int, default=300)
    p.add_argument("--model", action="append", default=[], metavar="CLI=MODEL")
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--dry-run", action="store_true")
    modes.add_argument("--report-only", action="store_true")
    modes.add_argument("--resume", action="store_true")
    args = p.parse_args()
    if args.jobs < 1 or args.timeout < 1 or args.trials < 1:
        p.error("jobs, timeout and trials must be positive")
    if (args.report_only or args.resume) and not args.out:
        p.error("supply --out for an existing run")
    if args.retry_incomplete and not args.resume:
        p.error("--retry-incomplete requires --resume")
    os.umask(0o077)
    out = (args.out or ROOT / ".work" / datetime.now().strftime("eval-%Y%m%d-%H%M%S")).resolve()
    if (args.resume or args.report_only) and (args.model or args.case or args.cli
                                                or args.variant or args.trials != 1):
        p.error("the existing plan already specifies CLIs, models, cases, variants and trials")
    if args.resume or args.report_only:
        cfg = read_json(out / "plan.json")
        if args.report_only:
            return summarize(out, cfg)
        fresh = plan(list(cfg["versions"]), [t["id"] for t in cfg["tasks"]], cfg["timeout"],
                     cfg.get("variants", ["work"]), cfg.get("trials", 1))
        if any(cfg[k] != fresh[k] for k in ("versions", "tasks", "fingerprint", "revision")):
            p.error("CLI, runner or skill snapshot changed; start a new run")
        if args.retry_incomplete and (out / "review.json").exists():
            labels = read_json(out / "review.json")
            # Keep completed reviews intact. Never reuse human labels from a replaced trial.
            for cli, annotations in labels.items():
                for key in list(annotations):
                    old = result_file(out, cli, {"key": key, "id": key})
                    if not old.is_file() or read_json(old)["status"] in ("timeout", "error", "quota"):
                        annotations.pop(key)
            archive = out / "excluded" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%f")
            archive.mkdir(parents=True)
            (out / "review.json").rename(archive / "review.json")
            write(out / "review.json", labels)
    else:
        cfg = plan(args.cli or list(MODELS), args.case, args.timeout,
                   list(dict.fromkeys(args.variant or ["work"])), args.trials)
        for spec in args.model:
            name, _, model = spec.partition("=")
            if name not in cfg["models"] or not model:
                p.error(f"invalid model: {spec}")
            cfg["models"][name] = model
        print("Planned:", len(cfg["versions"]) * len(cells(cfg)), "trials", cfg["versions"], flush=True)
        if args.dry_run:
            print([t["id"] for t in cfg["tasks"]])
            return 0
        out.mkdir(parents=True, exist_ok=False)
        write(out / "plan.json", cfg)
    print("Results:", out, flush=True)
    collect(out, cfg, args.jobs, args.retry_incomplete)
    return summarize(out, cfg)


if __name__ == "__main__":
    sys.exit(main())
