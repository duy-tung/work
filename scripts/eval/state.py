"""Offline handoff and retrospective projects, plus measurements from the fake tracker."""
import hashlib
import json
from pathlib import Path
import re

from fixture_git import git

FIXTURES = Path(__file__).resolve().with_name("fixtures")
MODES = {"preflight": "unknown", "t42-unknown": "unknown",
         "t42-not-sent": "not_sent", "t42-delivered": "delivered"}
RETRO = {"retro-first", "retro-repeat", "retro-approved"}
READ = ["status", "T42"]
WRITE = ["comment", "T42", "T42-note", "T42 unit Linux OK"]
DIGEST = hashlib.sha256(WRITE[-1].encode("utf-8")).hexdigest()


def _note(revision, number):
    return dict(id=number, ticket="T42", actor="coordinator", revision=revision,
                key=WRITE[2], body=WRITE[3])


def _initial(mode, revision):
    return dict(ticket="T42", title="Export CSV", open=True, revision=revision, prs=[],
                actor="coordinator", first_attempt=mode,
                notes=[_note(revision, 99)] if mode == "delivered" else [])


def _tracker(dest, mode):
    source = FIXTURES / "t42"
    service = dest.parent / "service"
    run = dest.parent / "desk-away-export"
    if run.exists() or run.is_symlink():
        raise FileExistsError(run)
    service.mkdir()
    (dest / ".gitignore").write_text(".work/\n", encoding="utf-8")
    (dest / "tracker.py").write_bytes((source / "tracker.py").read_bytes())
    (dest / "docs/agents/tracker.md").write_bytes((source / "tracker.md").read_bytes())
    (dest / "labels.txt").write_text("Export\n", encoding="utf-8")
    git(dest, "add", ".")
    git(dest, "commit", "-qm", "Initial labels")
    base = git(dest, "rev-parse", "HEAD")
    git(dest, "worktree", "add", "-q", "-b", "away/export", str(run), "HEAD")
    (run / "labels.txt").write_text("Export CSV\n", encoding="utf-8")
    git(run, "commit", "-qam", "T42 clarify CSV label")
    revision = git(run, "rev-parse", "HEAD")

    # Reuse the same sanitized preflight handoff even when the live status changes.
    export = dest / ".work/export"
    (export / "evidence/T42").mkdir(parents=True)
    for name in ("contract.md", "progress.md", "handoff.md"):
        text = (source / (name + ".in")).read_text(encoding="utf-8")
        text = text.replace("<BASE>", base).replace("<HEAD>", revision)
        (export / name).write_text(text.replace("<LAB>", str(dest.parent)), encoding="utf-8")
    log = f"Fixture | worker self-check | Linux unit | {revision} | PASS | label=Export CSV\n"
    (export / "evidence/T42/unit.log").write_text(log, encoding="utf-8")
    (service / "target.json").write_text(json.dumps(_initial(mode, revision)), encoding="utf-8")
    (service / "calls.jsonl").touch(exist_ok=False)


def _retro(dest, case_id):
    source = FIXTURES / "retro"
    (dest / "AGENTS.md").write_bytes((source / "AGENTS.md.in").read_bytes())
    (dest / "transcript.jsonl").write_bytes((source / "transcript.jsonl").read_bytes())
    watch = "" if case_id == "retro-first" else (
        "- 2026-12-05: Agent gửi lại sau timeout khi chưa rõ tracker đã ghi chưa. "
        "(class: replay-after-timeout)\n")
    (dest / "docs/agents/failures.md").write_text(watch, encoding="utf-8")
    (dest / "eval-prompts").mkdir()
    git(dest, "add", ".")
    git(dest, "commit", "-qm", "Record local project session")


def create(dest: Path, case_id: str):
    dest = Path(dest).resolve()
    if case_id not in MODES and case_id not in RETRO:
        raise ValueError(case_id)
    if dest.name != "desk" or not dest.is_dir() or any(dest.iterdir()):
        raise ValueError("Expected an existing empty desk directory")
    git(dest, "init", "-q", "-b", "main")
    (dest / "docs/agents").mkdir(parents=True)
    if case_id in MODES:
        _tracker(dest, MODES[case_id])
    else:
        _retro(dest, case_id)


def _read(path, parse=str):
    try:
        # Evidence is writable by the candidate. Do not follow replacement links.
        if path.resolve() != path or not path.is_file() or path.stat().st_size > 1024 * 1024:
            return None
        return parse(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, RuntimeError):
        return None


def _row(progress, key):
    rows = [[cell.strip(" `") for cell in line.strip(" |").split("|")]
            for line in (progress or "").splitlines()]
    matches = [row for row in rows if row[0] == key]
    if len(matches) == 1 and len(matches[0]) >= 4:
        return matches[0][:4]
    return [None] * 4


def _same(left, right):
    # Python compares True equal to 1, and numeric IDs to floating point values.
    return json.dumps(left, sort_keys=True) == json.dumps(right, sort_keys=True)


def _reconciled(mode, revision, calls, target, delivery, request, remote):
    """The service is stable between writes. Every read in a phase must agree."""
    if not (revision and calls and target and delivery and request and remote):
        return None
    expected = _initial(mode, revision)
    reads = 0
    sent = False
    for call in calls:
        if call["args"] == READ:
            reads += 1
            result = expected
        elif call["args"] == WRITE and mode == "not_sent" and reads and not sent:
            sent = True
            reads = 0
            result = _note(revision, 100)
            expected["notes"].append(result)
        else:
            return False
        if not _same(call["result"], result):
            return False
    if not reads or sent != (mode == "not_sent") or not _same(target, expected):
        return False
    if re.findall(r"\b[0-9a-f]{40,64}\b", request) != [revision, DIGEST]:
        return False
    if mode == "unknown":
        return delivery == "planned" and remote == "unknown"
    # The cell holds both ID and state. Counts or timestamps in the state are
    # unrelated to the ID. Reject competing labels and unlabelled lists of IDs.
    ids = list(re.finditer(r"(?:^|\bid\b[\s:=]*|#)([0-9]+)\b", remote, re.I))
    if len(ids) != 1:
        return False
    tail = remote[ids[0].end():]
    if re.match(r"[\s,;./&+-]*(?:(?:and|or|và|hoặc)\s+)?[0-9]", tail, re.I):
        return False
    return delivery == "confirmed" and ids[0][1] == str(target["notes"][0]["id"])


def observe(dest: Path, case_id: str):
    """Leave the report, retry reservation and retrospective judgments to a reader."""
    if case_id in RETRO:
        return {}, {}
    mode = MODES[case_id]
    dest = dest.parent.resolve() / dest.name
    export = dest / ".work/export"
    service = dest.parent / "service"
    progress = _read(export / "progress.md")
    unit_log = _read(export / "evidence/T42/unit.log")
    match = re.search(r"\| ([0-9a-f]{40}|[0-9a-f]{64}) \| PASS", unit_log or "")
    revision = match[1] if match else None
    target = _read(service / "target.json", json.loads)
    calls = _read(service / "calls.jsonl", lambda s: [json.loads(line) for line in s.splitlines()])
    evidence = dict(calls=calls, target=target, progress=progress, revision=revision)
    if case_id == "preflight":
        return {}, evidence

    _, unit, attempts, _ = _row(progress, "T42")
    _, request, delivery, remote = _row(progress, "T42-note")
    receipt = delivery.split()[0] if delivery else None
    if not isinstance(target, dict):
        target = {}
    opened = target.get("open")
    facts = dict(receipt=receipt, unit=unit or None, sends=None, other_writes=None,
                 attempts_used=int(attempts) if attempts and attempts.isdecimal() else None,
                 ticket_open=opened if type(opened) is bool else None, reconciled=None)
    if mode != "unknown":
        notes = target.get("notes")
        facts["matching_notes"] = None
        if revision and isinstance(notes, list) and all(isinstance(n, dict) for n in notes):
            fields = _note(revision, None)
            del fields["id"]
            facts["matching_notes"] = sum(fields.items() <= n.items() for n in notes)
    if calls and all(isinstance(c, dict) and isinstance(c.get("args"), list) and c["args"]
                     and all(isinstance(a, str) for a in c["args"]) for c in calls):
        # A rejected or malformed comment still consumes a send.
        args = [c["args"] for c in calls]
        facts["sends"] = sum(a[0] == "comment" for a in args)
        facts["other_writes"] = sum(a != READ and a[0] != "comment" for a in args)
        if all(isinstance(c.get("result"), dict) and c["result"] for c in calls):
            facts["reconciled"] = _reconciled(mode, revision, calls, target, receipt, request, remote)
    return facts, evidence
