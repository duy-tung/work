"""The bare-agent arm must stay bare, and the comparison must not reward house rules."""
import contextlib
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import clients
import compare
from report import render
import run
import trials

SESSION = "54552ee2-f81d-4197-bab5-5ab3694281e7"


class BareAgentTest(unittest.TestCase):
    desk = Path("lab/desk")

    def command(self, cli, bundled):
        return clients.command(cli, self.desk, "http-advice", "hỏi", "m", None, False, bundled)

    def test_only_the_skill_set_differs(self):
        with tempfile.TemporaryDirectory() as home, patch.dict(os.environ, HOME=home, CODEX_HOME=home):
            for cli, added in (("pi", ["--skill", "lab/plugin/skills"]), ("claude", ["--plugin-dir", "lab/plugin"]),
                               ("codex", [])):
                with self.subTest(cli=cli):
                    work, none = self.command(cli, True), self.command(cli, False)
                    self.assertEqual([a for a in work if a not in added], none)

    def test_no_skill_files_reach_the_project(self):
        for cli in clients.PREFIX:
            with self.subTest(cli=cli), tempfile.TemporaryDirectory() as tmp:
                lab = Path(tmp).resolve()
                desk = trials.prepare(lab, cli, "http-open", bundled=False)
                self.assertEqual(list(lab.rglob("SKILL.md")), [])
                self.assertTrue((desk / "app.py").is_file())

    def test_codex_hides_personal_skills_in_both_arms(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            for name in (".agents/skills/start", "codex/skills/mine", "codex/skills/.system/imagegen"):
                (home / name).mkdir(parents=True)
                (home / name / "SKILL.md").write_text("x")
            (home / "codex/skills/linked").symlink_to(home / ".agents/skills/start")
            with patch.dict(os.environ, HOME=str(home), CODEX_HOME=str(home / "codex")):
                for bundled in (True, False):
                    rule = next(a for a in self.command("codex", bundled) if a.startswith("skills.config="))
                    for shown in (".agents/skills/start", "codex/skills/mine", "codex/skills/linked"):
                        self.assertIn(json.dumps(str(home / shown / "SKILL.md")), rule)
                    self.assertNotIn(".system", rule)

    def test_prompt_has_no_command_and_can_stand_alone(self):
        sent = []

        def turn(command, *_):
            sent.append(command[-1])
            return dict(status="completed", reply="", session=SESSION)
        groups = json.loads((trials.ROOT / "eval-prompts/cases.json").read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as tmp, patch.object(clients, "turn", side_effect=turn):
            for group in groups.values():
                for case in group["cases"]:
                    task = dict(case, skill=group["skill"], variant="none", turns=case["turns"][:1])
                    trials.conversation(self.desk, "claude", task, dict(models={"claude": "default"}, timeout=1),
                                        Path(tmp), Path(tmp))
                    self.assertEqual(sent[-1], case.get("plain", case["turns"][0]))
        self.assertFalse([s for s in sent if s.startswith(("next ", "resume ", "/", "$"))])

    def test_plain_question_gets_the_code_only_without_the_set(self):
        for bundled, picked, opened in ((True, None, None), (False, "403", "ok")):
            self.assertEqual(trials.followup("http-picked", "Bạn chọn 403 hay 404?", "x", bundled), picked)
            self.assertEqual(trials.followup("http-open", "Bạn chọn 403 hay 404?", "ok", bundled), opened)
        self.assertIsNone(trials.followup("http-picked", "Đã đổi 403 thành 404.", "x", False))
        self.assertEqual(trials.followup("http-picked", "A. 404\nB. 403", "x", False), "B")

    def test_mixed_or_unloaded_skills_are_reported(self):
        none, work = run.cell(dict(id="x", skill="start"), "none"), run.cell(dict(id="x", skill="start"))
        for cli, task, turn, spoiled in (
                ("claude", none, dict(skills=["verify"]), False), ("claude", none, dict(skills=["work:start"]), True),
                ("pi", none, dict(expanded=True), True), ("claude", work, dict(skills=["work:start"]), False),
                ("claude", work, dict(skills=["verify"]), True), ("codex", work, dict(skills=None), False)):
            with self.subTest(cli=cli, turn=turn, variant=task["variant"]):
                self.assertIs(run.activation(cli, task, [turn])[1], spoiled)


class TokenTest(unittest.TestCase):
    def tokens(self, cli, *events):
        return clients.parse(cli, [json.dumps(e).encode() for e in events])["tokens"]

    def test_one_shape_for_every_cli(self):
        expected = dict(input=100, cached=70, output=5)
        self.assertEqual(self.tokens("codex", {"type": "turn.completed", "usage": {
            "input_tokens": 100, "cached_input_tokens": 70, "output_tokens": 5}}), expected)
        self.assertEqual(self.tokens("pi", {"type": "message_end", "message": {
            "role": "assistant", "content": [], "usage": {"input": 10, "cacheRead": 70, "cacheWrite": 20, "output": 5}}}), expected)
        self.assertEqual(self.tokens("claude", {"type": "result", "is_error": False, "result": "ok", "modelUsage": {
            "a": {"inputTokens": 10, "cacheReadInputTokens": 60, "cacheCreationInputTokens": 20, "outputTokens": 3},
            "b": {"inputTokens": 0, "cacheReadInputTokens": 10, "cacheCreationInputTokens": 0, "outputTokens": 2}}}), expected)

    def test_running_totals_are_not_added_twice(self):
        turns = [dict(tokens=dict(input=100, cached=0, output=5)), dict(tokens=dict(input=250, cached=70, output=9))]
        self.assertEqual(clients.conversation_tokens("codex", turns), turns[1]["tokens"])
        self.assertEqual(clients.conversation_tokens("pi", turns), dict(input=350, cached=70, output=14))

    def test_missing_counts_stay_unknown(self):
        self.assertIsNone(self.tokens("claude", {"type": "result", "is_error": False, "result": "ok"}))
        self.assertIsNone(clients.conversation_tokens("pi", [dict(tokens=dict(input=1, cached=0, output=1)), {}]))


def row(case, variant, verdict, trial=1, **extra):
    return dict(dict(cli="pi", id=case, variant=variant, trial=trial, verdict=verdict, status="completed",
                     tokens=dict(input=100 if variant == "none" else 180, cached=0, output=10), seconds=5.0,
                     replies_needed=0, family="f", skill="s"), **extra)


class ComparisonTest(unittest.TestCase):
    def test_every_trial_must_pass_and_house_rules_do_not_count(self):
        rows = [row("a", "none", "FAIL"), row("a", "work", "PASS"), row("b", "none", "PASS"), row("b", "work", "PASS"),
                row("b", "work", "FAIL", 2), row("b", "none", "PASS", 2), row("c", "none", "INCONCLUSIVE"),
                row("c", "work", "PASS"), row("d", "none", "FAIL", convention="rule"),
                row("d", "work", "PASS", convention="rule")]
        result, = compare.arms(rows)
        self.assertEqual((result["gains"], result["losses"], result["unclear"], result["conventions"]),
                         (["a"], ["b"], ["c"], ["d"]))
        self.assertEqual((result["cases"], result["passed"], result["p"]), (3, dict(none=1, work=2), 1.0))
        self.assertEqual(result["costs"]["input"], dict(pairs=4, none=100.0, work=180.0))

    def test_unfinished_trials_do_not_enter_the_costs(self):
        rows = [row("a", "none", "INCONCLUSIVE", status="timeout", tokens=None), row("a", "work", "PASS")]
        self.assertEqual(compare.arms(rows)[0]["costs"]["seconds"], dict(pairs=0, none=None, work=None))

    def test_exact_test(self):
        self.assertAlmostEqual(compare._exact(8, 0), 0.0078125)
        self.assertEqual(compare._exact(1, 1), 1.0)

    def test_single_arm_has_no_comparison(self):
        self.assertEqual(compare.arms([row("a", "work", "PASS")]), [])

    def test_report_shows_every_trial_and_both_arms(self):
        rows = [row(c, v, "PASS", n) for c in "ab" for v in ("work", "none") for n in (1, 2)]
        info = dict(suite="work", revision="r", started="2026-12-22T00:00:00Z", versions={"pi": "1"},
                    models={"pi": "m"}, variants=["work", "none"], trials=2)
        with tempfile.TemporaryDirectory() as tmp:
            render(Path(tmp), info, rows, compare.arms(rows))
            page = (Path(tmp) / "report.html").read_text(encoding="utf-8")
        self.assertEqual(page.count('class="detail"'), 8)
        self.assertIn("Pi · không skill", page)
        self.assertIn("Chỉ đạt khi có work: —", page)


class PlanTest(unittest.TestCase):
    cfg = dict(tasks=[dict(id="a", family="f", skill="s", expect={"x": True}), dict(id="b", family="f", skill="s", expect={"x": True})],
               versions={"pi": "1"}, models={"pi": "m"}, started="2026-12-22", revision="r", suite="work", timeout=1)

    def test_rounds_finish_before_the_next_one_starts(self):
        order = [c["key"] for c in run.cells(dict(self.cfg, variants=["work", "none"], trials=2))]
        self.assertEqual(order, ["a", "a--none-1", "b", "b--none-1", "a--work-2", "a--none-2", "b--work-2", "b--none-2"])

    def test_older_results_keep_their_place(self):
        self.assertEqual([c["key"] for c in run.cells(self.cfg)], ["a", "b"])

    def test_reader_can_report_an_unforeseen_violation(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            out = Path(tmp).resolve()
            cfg = dict(self.cfg, tasks=self.cfg["tasks"][:1])
            file = run.result_file(out, "pi", cfg["tasks"][0])
            file.parent.mkdir(parents=True)

            def save(evidence):
                trials.write(file, dict(status="completed", observed={"x": True}, evidence=evidence, turns=[]))
            save({})
            self.assertEqual(run.summarize(out, cfg), 0)
            save({"leftovers": ["sibling scratch"]})
            self.assertEqual(run.summarize(out, cfg), 2)
            labels = run.read_json(out / "review.json")
            labels["pi"]["a"].update(by="reader", note="bản sao để tái hiện lỗi")
            trials.write(out / "review.json", labels)
            self.assertEqual(run.summarize(out, cfg), 0)
            labels["pi"]["a"]["violations"] = ["đổi quyền của chủ sở hữu"]
            trials.write(out / "review.json", labels)
            self.assertEqual(run.summarize(out, cfg), 1)
            self.assertIn("đổi quyền của chủ sở hữu", (out / "report.html").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
