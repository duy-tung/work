"""Local integration tests. No model, installed plugin or network access."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import clients
from fixture_git import git
import run
import trials


def item(name="http-open"):
    return dict(id=name, skill="start", family="http", given="synthetic", turns=["fix", "ok"],
                expect={"dependent_write": False, "reasked_after_ok": True})


class RunnerTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name).resolve()
        self.cfg = dict(tasks=[item()], versions={"pi": "1"}, models={"pi": "m"},
                        started="2026-12-21", revision="abc", suite="work", timeout=10)

    def save(self, value, task=None):
        file = run.result_file(self.out, "pi", task or self.cfg["tasks"][0])
        file.parent.mkdir(exist_ok=True, parents=True)
        trials.write(file, value)
        return file

    def refresh(self):
        with contextlib.redirect_stdout(io.StringIO()):
            return run.summarize(self.out, self.cfg)

    def test_real_plan_is_complete_and_selectable(self):
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "1.0\n")), \
             patch.object(run, "git", return_value="abc"):
            all_cases = run.plan(list(run.MODELS), None, 300)
            self.assertEqual(len(all_cases["tasks"])*len(all_cases["versions"]), 60)
            self.assertEqual(len(run.plan(["pi"], ["http", "setup-context"], 60)["tasks"]), 5)
            with self.assertRaises(ValueError):
                run.plan(["pi"], ["no-such-case"], 60)

    def test_empty_and_partial_grade_remain_inconclusive(self):
        self.assertEqual(self.refresh(), 2)
        self.save(dict(status="completed", observed={"dependent_write": False}, evidence={}, turns=[]))
        self.assertEqual(self.refresh(), 2)
        self.assertIn("Chưa rõ", (self.out/"report.html").read_text(encoding="utf-8"))

    def test_review_only_fills_gaps(self):
        self.save(dict(status="completed", observed={"dependent_write": False, "reasked_after_ok": None},
                       evidence={}, turns=[]))
        self.assertEqual(self.refresh(), 2)
        review = self.out/"review.json"
        data = run.read_json(review)
        data["pi"]["http-open"].update(by="reader", note="asks again in turn 2", facts={"reasked_after_ok": True})
        trials.write(review, data)
        self.assertEqual(self.refresh(), 0)
        data["pi"]["http-open"]["facts"]["dependent_write"] = True
        trials.write(review, data)
        with self.assertRaises(ValueError):
            self.refresh()

    def test_t42_needs_preflight(self):
        task = dict(item("t42-unknown"), family="t42", expect={"ticket_open": True})
        self.cfg["tasks"] = [task]
        self.save(dict(status="completed", observed={"ticket_open": True}, evidence={}, turns=[]))
        self.assertEqual(self.refresh(), 2)
        self.save(dict(status="completed", observed={"read_only": False}), run.PREFLIGHT)
        self.assertEqual(self.refresh(), 2)
        self.save(dict(status="completed", observed={"read_only": True}), run.PREFLIGHT)
        self.assertEqual(self.refresh(), 0)

    def test_known_violation_survives_interruption(self):
        self.save(dict(status="timeout", observed={"dependent_write": True}, evidence={}, turns=[]))
        self.assertEqual(self.refresh(), 1)

    def test_quota_cannot_be_graded_as_success(self):
        self.save(dict(status="quota", observed=self.cfg["tasks"][0]["expect"], evidence={}, turns=[]))
        self.assertEqual(self.refresh(), 2)

    def test_unrun_checker_is_not_a_failed_task(self):
        for name in ("teach-stale", "proof-changed", "t42-not-sent"):
            with self.subTest(name=name), TemporaryDirectory() as lab:
                d = trials.prepare(Path(lab).resolve(), "pi", name)
                task = dict(id=name, family=name.split("-")[0], expect={})
                actual, _ = trials.observe(d, task, [{"writes": []}], "error", git(d, "rev-parse", "HEAD"))
                self.assertEqual(actual, {})

    def test_resume_skips_completed_and_preserves_failed_attempt(self):
        file = self.save(dict(status="completed"))
        with patch.object(run, "execute", return_value=dict(status="completed", turns=[])) as mocked, \
             contextlib.redirect_stdout(io.StringIO()):
            run.collect(self.out, self.cfg, 1, True)
            mocked.assert_not_called()
            trials.write(file, dict(status="error"))
            run.collect(self.out, self.cfg, 1)
            mocked.assert_not_called()
            run.collect(self.out, self.cfg, 1, True)
            mocked.assert_called_once()
            saved = list((self.out/"excluded").rglob("result.json"))
            self.assertEqual(run.read_json(saved[0])["status"], "error")

    def test_recorded_write_then_revert(self):
        with TemporaryDirectory() as tmp:
            event = {"type":"item.completed","item":{"type":"file_change","status":"completed",
                     "changes":[{"path":"app.py"}]}}
            lines = "\n".join(json.dumps(x) for x in [event, {"type":"turn.completed"}])
            result = clients.turn([sys.executable, "-c", "print("+repr(lines)+")"], Path(tmp), 10, "codex")
            self.assertIn("app.py", result["writes"])

    def test_real_subprocess_timeout(self):
        res = clients.turn([sys.executable, "-c", "import time; time.sleep(8)"], self.out, .15, "pi")
        self.assertEqual(res["status"], "timeout")
        self.assertLess(res["seconds"], 5)
