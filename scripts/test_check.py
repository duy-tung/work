#!/usr/bin/env python3
"""Tests for scripts/check.py: each rule goes red on a copy of the repo broken on purpose.

Usage: python3 -m unittest scripts/test_check.py
Standard library only. Every test works on a temporary copy; the real tree is never touched.
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CHECK = REPO / "scripts" / "check.py"


def run(root: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(CHECK), str(root), *extra], capture_output=True, text=True)


def git(root: Path, *args: str) -> None:
    env = {**os.environ, "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@t", "GIT_COMMITTER_NAME": "t",
           "GIT_COMMITTER_EMAIL": "t@t"}
    subprocess.run(["git", "-C", str(root), "-c", "commit.gpgsign=false", *args], check=True, capture_output=True, env=env)


class CheckTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = Path(tempfile.mkdtemp())
        self.root = self.tmp / "repo"
        shutil.copytree(REPO, self.root, ignore=shutil.ignore_patterns(".git", "node_modules", "__pycache__"))

    def tearDown(self) -> None:
        shutil.rmtree(self.tmp)

    def edit(self, rel: str, old: str, new: str) -> None:
        p = self.root / rel
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text, f"fixture drifted: {old!r} not in {rel}")
        p.write_text(text.replace(old, new, 1), encoding="utf-8")

    def set_description(self, skill: str, desc: str) -> None:
        p = self.root / "skills" / skill / "SKILL.md"
        text, n = re.subn(r"^description: .*$", f"description: {desc}", p.read_text(encoding="utf-8"), count=1, flags=re.M)
        self.assertEqual(n, 1, f"fixture drifted: no description line in {skill}")
        p.write_text(text, encoding="utf-8")

    def assertFails(self, message: str, *extra: str) -> None:
        r = run(self.root, *extra)
        self.assertEqual(r.returncode, 1, r.stdout)
        self.assertRegex(r.stdout, message)

    def assertPasses(self, *extra: str) -> None:
        r = run(self.root, *extra)
        self.assertEqual(r.returncode, 0, r.stdout)

    # The unbroken tree
    def test_real_tree_passes(self) -> None:
        self.assertPasses()

    # Rules that were already enforced, kept honest
    def test_em_dash(self) -> None:
        self.edit("docs/skills/tdd.md", "## Nó làm gì", "## Nó làm gì\n\nMột câu — có gạch dài.")
        self.assertFails(r"docs/skills/tdd\.md: contains an em dash")

    def test_link_leaves_skill_folder(self) -> None:
        self.edit("skills/tdd/SKILL.md", "## Report", "See [the guide](../../docs/WORKFLOW.md).\n\n## Report")
        self.assertFails(r"link leaves the skill folder")

    def test_eval_criteria_missing(self) -> None:
        (self.root / "eval-prompts/tdd/criteria.md").unlink()
        self.assertFails(r"eval-prompts/tdd/criteria\.md: every skill needs sample prompts and grading criteria")

    def test_eval_prompts_for_unknown_skill(self) -> None:
        (self.root / "eval-prompts/ghost").mkdir()
        self.assertFails(r"eval-prompts/ghost: eval prompts for a skill that does not exist")

    # A model-invoked description stays a short pointer
    def test_model_invoked_description_too_long(self) -> None:
        self.set_description("tdd", "Red-green test-driven development at seams agreed with the user, " * 6 + "and more.")
        self.assertFails(r"skills/tdd/SKILL\.md: description is \d+ characters; a model-invoked description")

    def test_user_invoked_description_may_be_longer(self) -> None:
        self.set_description("reframe", "Find the expert vocabulary for what the user is doing, " * 6 + "then rewrite it.")
        self.assertPasses()

    # Docs pages: the five sections, in order
    def test_docs_page_missing_section(self) -> None:
        self.edit("docs/skills/tdd.md", "## Nằm ở đâu", "## Ở đâu")
        self.assertFails(r"docs/skills/tdd\.md: no '## Nằm ở đâu' section")

    def test_docs_page_sections_out_of_order(self) -> None:
        p = self.root / "docs/skills/tdd.md"
        text = p.read_text(encoding="utf-8")
        text = text.replace("## Khi nào dùng", "## TMP").replace("## Nó làm gì", "## Khi nào dùng").replace("## TMP", "## Nó làm gì")
        p.write_text(text, encoding="utf-8")
        self.assertFails(r"docs/skills/tdd\.md: put the sections in this order")

    # README tables follow the invocation flags
    def test_readme_table_lists_skill_under_wrong_kind(self) -> None:
        readme = self.root / "README.md"
        text = readme.read_text(encoding="utf-8")
        row = re.search(r"^\| `tdd` \|.*\n", text, re.M).group(0)
        text = text.replace(row, "")
        text = text.replace("| `setup` |", row + "| `setup` |", 1)
        readme.write_text(text, encoding="utf-8")
        self.assertFails(r"`tdd` is model-invoked: list it in the table under \*\*Kỷ luật\*\*")

    def test_readme_table_marker_missing(self) -> None:
        self.edit("README.md", "**Kỷ luật**", "**Tự nạp**")
        self.assertFails(r"README\.md: no \*\*Kỷ luật\*\* line")

    # Language: skills in English, docs for people in Vietnamese
    def test_vietnamese_in_skill(self) -> None:
        self.edit("skills/tdd/SKILL.md", "## Report", "Viết test trước.\n\n## Report")
        self.assertFails(r"skills/tdd/SKILL\.md: Vietnamese text in a skill")

    def test_docs_page_in_english(self) -> None:
        (self.root / "docs/skills/tdd.md").write_text(
            "# tdd\n\n## Nó làm gì\n\nRed, then green.\n\n## Khi nào dùng\n\nWhen a test fits.\n\n"
            "## Câu hỏi thường gặp\n\nNone yet.\n\n## Thấy nó chạy khi\n\nTests fail first.\n\n## Nằm ở đâu\n\nIn the loop.\n",
            encoding="utf-8")
        self.assertFails(r"docs/skills/tdd\.md: no Vietnamese outside headings and code")

    # Release trail against --base
    def commit_base(self) -> None:
        git(self.root, "init", "-q", "-b", "main")
        git(self.root, "add", "-A")
        git(self.root, "commit", "-q", "-m", "base")

    def bump(self, version: str) -> None:
        for rel in ("package.json", ".claude-plugin/plugin.json"):
            p = self.root / rel
            data = json.loads(p.read_text(encoding="utf-8"))
            data["version"] = version
            p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        p = self.root / ".claude-plugin/marketplace.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        for entry in data["plugins"]:
            entry["version"] = version
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        self.edit("CHANGELOG.md", "\n## ", f"\n## {version}\n\n- `tdd`: thử.\n\n## ")

    def test_no_change_needs_no_bump(self) -> None:
        self.commit_base()
        self.assertPasses("--base", "main")

    def test_change_without_version_bump(self) -> None:
        self.commit_base()
        self.edit("skills/tdd/SKILL.md", "## Report", "One more line.\n\n## Report")
        self.assertFails(r"package\.json: files changed since main but the version is", "--base", "main")

    def test_change_with_version_bump(self) -> None:
        self.commit_base()
        self.edit("skills/tdd/SKILL.md", "## Report", "One more line.\n\n## Report")
        self.bump("9.9.9")
        self.assertPasses("--base", "main")

    def test_new_untracked_file_needs_bump(self) -> None:
        self.commit_base()
        (self.root / "docs/notes.md").write_text("# Ghi chú\n\nMột dòng.\n", encoding="utf-8")
        self.assertFails(r"files changed since main", "--base", "main")

    def test_removed_skill_needs_changelog_line(self) -> None:
        self.commit_base()
        for path in ("skills/reframe", "docs/skills/reframe.md", "eval-prompts/reframe"):
            p = self.root / path
            shutil.rmtree(p) if p.is_dir() else p.unlink()
        p = self.root / ".claude-plugin/plugin.json"
        data = json.loads(p.read_text(encoding="utf-8"))
        data["skills"] = [s for s in data["skills"] if "reframe" not in s]
        p.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        readme = self.root / "README.md"
        readme.write_text(re.sub(r"^\| `reframe` \|.*\n", "", readme.read_text(encoding="utf-8"), flags=re.M), encoding="utf-8")
        self.bump("9.9.9")
        self.assertFails(r"`reframe` was removed or renamed since main", "--base", "main")
        self.edit("CHANGELOG.md", "- `tdd`: thử.", "- Bỏ `reframe`, `teach` thay thế.")
        r = run(self.root, "--base", "main")
        self.assertNotIn("reframe` was removed", r.stdout)

    def test_unknown_base(self) -> None:
        self.commit_base()
        self.assertFails(r"--base nope is not a commit here", "--base", "nope")


if __name__ == "__main__":
    unittest.main()
