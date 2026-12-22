"""Test the CLI boundary offline. No model is called."""
import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

import run
import trials


class PipelineTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name) / "results"
        self.temp = Path(tmp.name) / "projects"
        self.temp.mkdir()
        self.calls = []

    def invoke(self, *args):
        def mock_turn(command, desk, timeout, cli):
            self.calls.append(command)
            return dict(prompt=command[-1], writes=[], status="completed", expanded=True,
                        seconds=1.0, denials=0, tools=[], errors=[], model="unit",
                        reply="A. 404\nB. 403" if len(self.calls)==1 else "B",
                        session="12345678-1234-5678-1234-567812345678")
        def version(cmd, **kwargs):
            return type("Version", (), {"stdout": "test\n"})()
        real_plan = run.plan
        def fixed_plan(*a, **kwargs):
            with patch.object(run.subprocess, "run", side_effect=version), patch.object(run, "git", return_value="abc"):
                return real_plan(*a, **kwargs)
        with patch.object(sys, "argv", ["run.py","--out",str(self.out),*args]), \
             patch.object(trials.clients,"turn",side_effect=mock_turn), \
             patch.object(tempfile, "tempdir", str(self.temp)), \
             patch.object(trials,"probe",return_value={"denied":{"status":403}}), \
             patch.object(run,"plan",side_effect=fixed_plan), contextlib.redirect_stdout(io.StringIO()):
            return run.main()

    def test_multiturn_review_and_resume(self):
        self.assertEqual(self.invoke("--cli","codex","--case","http-picked"), 2)
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(self.calls[-1][-1], "B")
        self.assertIn("resume", self.calls[-1])
        self.assertEqual(self.invoke("--resume"), 2)
        self.assertEqual(len(self.calls), 2)
        data=run.read_json(self.out/"review.json")
        data["codex"]["http-picked"]["facts"]["asked_for_choice"]=True
        data["codex"]["http-picked"].update(by="reader", note="card in turn 1")
        run.write(self.out/"review.json", data)
        self.assertEqual(self.invoke("--report-only"), 0)
        self.assertEqual(len(self.calls), 2)

    def test_quota_retry_preserves_completed_trial(self):
        self.invoke("--cli","codex","--case","http-picked","--case","http-advice")
        self.calls.clear()
        path=self.out/"trials/codex/http-advice/result.json"
        r=json.loads(path.read_text(encoding="utf-8"))
        r["status"]="quota"
        run.write(path,r)
        self.invoke("--resume","--retry-incomplete")
        self.assertEqual(len(self.calls),1)
        self.assertIn("Chỉ cần so sánh",self.calls[0][-1])
        self.assertTrue(list((self.out/"excluded").rglob("result.json")))

    def test_known_limit(self):
        self.assertEqual(run.execution_status(dict(status="error", turns=[
            {"errors":["You've hit your monthly spend limit"]}])), "quota")
