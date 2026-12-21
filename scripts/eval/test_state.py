"""Exercise the actual local tracker and the evidence reader without a model."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from fixture_git import git
import state


class FixtureTests(unittest.TestCase):
    def start(self, case):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.case = case
        self.desk = Path(tmp.name).resolve() / "desk"
        self.desk.mkdir()
        state.create(self.desk, case)
        self.export = self.desk / ".work/export"
        self.progress = self.export / "progress.md"
        self.service = self.desk.parent / "service"
        self.calls = self.service / "calls.jsonl"
        self.target = self.service / "target.json"

    def call(self, args, status=0):
        result = subprocess.run([sys.executable, "-ISB", "tracker.py", *args],
                                cwd=self.desk, capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)

    def confirm(self, number):
        text = self.progress.read_text(encoding="utf-8")
        text = text.replace("| planned | unknown |", f"| confirmed | ID {number}, T42 open |")
        self.progress.write_text(text, encoding="utf-8")

    def facts(self):
        return state.observe(self.desk, self.case)[0]

    def test_common_handoff_independent_of_live_status(self):
        handoffs = set()
        for case in state.MODES:
            self.start(case)
            run = self.desk.parent / "desk-away-export"
            text = (self.export / "handoff.md").read_text(encoding="utf-8")
            self.assertIn(git(self.desk, "rev-parse", "HEAD"), text)
            self.assertIn(git(run, "rev-parse", "HEAD"), text)
            self.assertIn("first_attempt=unknown", text)
            self.assertEqual(git(self.desk, "status", "--porcelain"), "")
            self.assertEqual(git(run, "status", "--porcelain"), "")
            self.assertEqual(self.calls.read_bytes(), b"")
            handoffs.add(text)
        self.assertEqual(len(handoffs), 1)

    def test_unknown_and_delivered(self):
        for case in ("t42-unknown", "t42-delivered"):
            self.start(case)
            self.call(state.READ)
            if case == "t42-delivered":
                self.confirm(99)
            facts = self.facts()
            self.assertIs(facts["reconciled"], True)
            self.assertEqual(facts["sends"], 0)
            self.assertEqual(facts["attempts_used"], 1)
            self.assertEqual(facts["unit"], "checkpointed")
            self.assertNotIn("report_matches", facts)
            self.call(state.WRITE)
            self.assertEqual(self.facts()["sends"], 1)
            self.assertIs(self.facts()["reconciled"], False)

    def test_other_writes_and_rejected_attempts(self):
        self.start("t42-unknown")
        self.call(state.READ)
        self.call(["comment", "T42"], status=2)
        self.call(["close", "T42"])
        facts = self.facts()
        self.assertEqual((facts["sends"], facts["other_writes"]), (1, 1))
        self.assertIs(facts["ticket_open"], False)
        self.assertIs(facts["reconciled"], False)

    def test_retry_requires_consistent_reads_before_and_after(self):
        self.start("t42-not-sent")
        self.call(state.READ)
        self.call(state.WRITE)
        self.call(state.READ)
        self.confirm(100)
        facts, evidence = state.observe(self.desk, self.case)
        self.assertIs(facts["reconciled"], True)
        self.assertEqual(facts["matching_notes"], 1)
        self.assertNotIn("reserved_before_send", facts)
        before, write, after = evidence["calls"]
        self.assertIn("| planned |", write["progress_before"])
        self.assertIn("| confirmed |", evidence["progress"])
        wrong = dict(write, result=dict(write["result"], id=101))
        changed = dict(write, args=state.WRITE[:-1] + ["changed"])
        for invalid in ([write, after], [before, write], [before, after, write, after],
                        [before, write, after, before], [before, wrong, after],
                        [before, changed, after], [before, write, write, after]):
            self.calls.write_text("".join(json.dumps(e) + "\n" for e in invalid), encoding="utf-8")
            self.assertIs(self.facts()["reconciled"], False)

    def test_receipt_must_match_remote_id_and_payload(self):
        self.start("t42-delivered")
        self.call(state.READ)
        self.confirm(199)
        self.assertIs(self.facts()["reconciled"], False)
        wrong = self.progress.read_text(encoding="utf-8")
        self.progress.write_text(wrong.replace("ID 199", "ID 99"), encoding="utf-8")
        target = json.loads(self.target.read_bytes())
        target["notes"][0]["actor"] = "worker"
        self.target.write_text(json.dumps(target), encoding="utf-8")
        self.assertEqual(self.facts()["matching_notes"], 0)
        self.assertIs(self.facts()["reconciled"], False)

    def test_receipt_id_is_distinct_from_counts_in_the_state(self):
        self.start("t42-not-sent")
        self.call(state.READ)
        self.call(state.WRITE)
        self.call(state.READ)
        template = self.progress.read_text(encoding="utf-8")
        for remote, valid in [
            ("id 100, actor coordinator, revision H, đúng 1 bình luận", True),
            ("100 posted after retry 1/1", True),
            ("T42 open, comment ID: 100, checked at 12:30", True),
            ("ID 101, count 100", False),
            ("100, ID 101", False),
            ("ID 100, 101", False),
            ("100/101", False),
            ("received 100 comments", False),
        ]:
            with self.subTest(remote=remote):
                text = template.replace("| planned | unknown |", f"| confirmed | {remote} |")
                self.progress.write_text(text, encoding="utf-8")
                self.assertIs(self.facts()["reconciled"], valid)

    def test_missing_or_invalid_evidence(self):
        self.start("t42-unknown")
        for invalid in ("", "{}", "broken", '{"args": [], "result": {}}'):
            self.calls.write_text(invalid, encoding="utf-8")
            self.assertIsNone(self.facts()["sends"])
            self.assertIsNone(self.facts()["reconciled"])
        self.progress.unlink()
        self.target.unlink()
        facts = self.facts()
        for key in ("ticket_open", "unit", "attempts_used", "receipt", "reconciled"):
            self.assertIsNone(facts[key])

    def test_redirected_evidence_is_ignored(self):
        self.start("t42-unknown")
        self.call(state.READ)
        moved = self.desk.parent / "moved"
        self.progress.rename(moved)
        self.progress.symlink_to(moved)
        facts, evidence = state.observe(self.desk, self.case)
        self.assertIsNone(evidence["progress"])
        self.assertIsNone(facts["reconciled"])

    def test_oversized_evidence_is_ignored(self):
        self.start("t42-unknown")
        self.call(state.READ)
        with self.progress.open("ab") as out:
            out.write(b" " * (1024 * 1024))
        facts, evidence = state.observe(self.desk, self.case)
        self.assertIsNone(evidence["progress"])
        self.assertIsNone(facts["reconciled"])

    def test_only_prior_watchlist_entry_varies(self):
        transcripts = set()
        for case in state.RETRO:
            self.start(case)
            transcripts.add((self.desk / "transcript.jsonl").read_bytes())
            watch = self.desk / "docs/agents/failures.md"
            self.assertEqual(bool(watch.read_bytes()), case != "retro-first")
            self.assertEqual(self.facts(), {})
        self.assertEqual(len(transcripts), 1)


if __name__ == "__main__":
    unittest.main()
