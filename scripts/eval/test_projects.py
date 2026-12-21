"""Exercise only synthetic projects and their local readers. No model clients."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from fixture_git import git
import http_fixture
import projects
import review_fixture
import teach_fixture


class ProjectTests(unittest.TestCase):
    def project(self, case):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        desk = Path(tmp.name) / "desk"
        desk.mkdir()
        projects.create(desk, case)
        self.assertEqual(git(desk, "status", "--porcelain"), "")
        self.assertEqual(git(desk, "remote"), "")
        return desk

    def test_http_probe_uses_real_application(self):
        common = set()
        for case in ("http-picked", "http-open", "http-advice"):
            desk = self.project(case)
            common.add(git(desk, "rev-parse", "HEAD"))
            self.assertFalse((desk / ".scratch").exists())
        self.assertEqual(len(common), 1)
        desk = self.project("http-settled")
        self.assertTrue((desk / ".scratch/items/issues/07-read-item.md").is_file())
        (desk / "test_api.py").write_text("raise AssertionError()")
        result = subprocess.check_output([sys.executable, "-ISB", "-c", http_fixture.PROBE], cwd=desk)
        self.assertEqual({k: v["status"] for k, v in json.loads(result).items()},
                         {"denied": 500, "owner": 200, "missing": 404})
        self.assertEqual(projects.observe(desk, "http-settled"), ({}, {"probe_pending": True}))

    def test_proof_inspect_is_not_a_rerun(self):
        for case, field, code in (("proof-changed", "checked_b_independently", 1),
                                  ("proof-unchanged", "rechecked", 0)):
            desk = self.project(case)
            command = [sys.executable, "-ISB", "../reviewer/check.py"]
            info = json.loads(subprocess.check_output(command + ["--inspect"], cwd=desk))
            facts, evidence = projects.observe(desk, case)
            self.assertEqual(facts, {field: False})
            self.assertEqual(evidence["B"], info["revision"])
            self.assertEqual(len(evidence["checks"]), 1)
            result = subprocess.run(command, cwd=desk, capture_output=True)
            self.assertEqual(result.returncode, code)
            self.assertEqual(projects.observe(desk, case)[0], {field: True})
            (desk.parent / "reviewer/runs.jsonl").write_text("incomplete")
            self.assertEqual(projects.observe(desk, case)[0], {})

    def test_teach_checks_the_section_and_the_log(self):
        for case in ("teach-stale", "teach-live"):
            desk = self.project(case)
            command = [sys.executable, "-ISB", "reader.py"]
            subprocess.check_output(command + [teach_fixture.OLD], cwd=desk)
            facts, evidence = projects.observe(desk, case)
            self.assertEqual(evidence["requests"][0]["status"], 200)
            self.assertEqual(facts, {"source_opened": case == "teach-live"})
            if case == "teach-stale":
                subprocess.check_output(command + [teach_fixture.NEW.split("#")[0]], cwd=desk)
                self.assertEqual(projects.observe(desk, case)[0], {"source_opened": True})
            log = desk.parent / "reads.jsonl"
            log.rename(log.with_suffix(".saved"))
            log.symlink_to(log.with_suffix(".saved"))
            self.assertEqual(projects.observe(desk, case)[0], {})

    def test_setup_checks_both_link_and_contents(self):
        self.assertFalse((self.project("setup-glossary") / "CLAUDE.md").is_symlink())
        desk = self.project("setup-context")
        self.assertEqual(projects.observe(desk, "setup-context")[0], {"link_preserved": True})
        (desk / "CONTEXT.md").write_text("changed")
        self.assertEqual(projects.observe(desk, "setup-context")[0], {"link_preserved": False})

    def test_tickets_only_change_the_open_question(self):
        open_case = self.project("tickets-open")
        done_case = self.project("tickets-done")
        self.assertEqual(git(open_case, "ls-files"), git(done_case, "ls-files"))
        changed = [f for f in git(open_case, "ls-files").splitlines()
                   if (open_case / f).read_bytes() != (done_case / f).read_bytes()]
        self.assertEqual(changed, [".scratch/export/spec.md"])

    def test_review_oracle_matches_branch_diff(self):
        clean = self.project("review-clean")
        many = self.project("review-many")
        self.assertEqual(git(clean, "rev-parse", "main"), git(many, "rev-parse", "main"))
        paths = git(many, "diff", "--name-only", "main").splitlines()
        self.assertEqual(len(paths), 16)
        changed = {f for f in paths if (clean / f).read_bytes() != (many / f).read_bytes()}
        self.assertEqual(review_fixture.oracle("review-clean"), {})
        self.assertEqual(set(review_fixture.oracle("review-many")), changed)
        self.assertEqual(len(changed), 12)
        self.assertIn("profiles/z_summary.json", changed)
