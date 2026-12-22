"""Check the portable HTML and CSV without invoking a CLI."""
import csv
import json
from pathlib import Path
import re
import tempfile
import unittest

from report import render


class ReportTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.out = Path(tmp.name)
        self.run = dict(suite="work", revision="a1b2c3d4", started="2026-10-10T00:00:00Z",
                        versions={"pi": "1.0", "codex": "2.0"}, models={"pi": "a", "codex": "b"})
        self.row = dict(cli="pi", id="http-open", skill="start", family="http", given="Chưa có lựa chọn.",
                        verdict="PASS", status="completed", seconds=0, activation="explicit",
                        expect={"write": False}, observed={"write": False}, wrong=[], missing=[],
                        evidence={}, turns=[])

    def reports(self, rows):
        render(self.out, self.run, rows)
        with (self.out / "results.csv").open(encoding="utf-8", newline="") as stream:
            results = list(csv.DictReader(stream))
        return (self.out / "report.html").read_text(encoding="utf-8"), results

    def test_partial_matrix_and_distinct_infrastructure_status(self):
        rows = [self.row, dict(self.row, id="http-picked", cli="codex", verdict="INCONCLUSIVE",
                               status="timeout", observed={}, missing=["write"], seconds=None)]
        page, csv_rows = self.reports(rows)
        self.assertEqual([(r["status"], r["verdict"]) for r in csv_rows],
                         [("completed", "PASS"), ("missing", "INCONCLUSIVE"),
                          ("missing", "INCONCLUSIVE"), ("timeout", "INCONCLUSIVE")])
        self.assertEqual(csv_rows[0]["seconds"], "0")
        self.assertEqual(csv_rows[-1]["seconds"], "")
        self.assertIn("1 hết giờ", page)
        self.assertIn("<b>2</b> chưa rõ", page)
        self.assertIn("0,0 giây", page)
        self.assertEqual(page.count('scope="rowgroup"'), 1)
        targets = re.findall(r'href="#([^"]+)"', page)
        self.assertEqual(len(targets), 8)
        for target in targets:
            self.assertEqual(page.count(f'id="{target}"'), 1)

    def test_failure_with_missing_data_and_multiple_turns(self):
        row = dict(self.row, status="error", verdict="FAIL", wrong=["write"], missing=["reply"],
                   expect={"write": False, "reply": "OK"}, observed={"write": 0, "reply": None},
                   evidence={"method": "kiểm tra diff"}, note="Cần xem lại.",
                   turns=[dict(prompt="Hỏi", reply="A", writes=[]),
                          dict(prompt="Tiếp", reply="B", writes=["app.py"])])
        page, results = self.reports([row])
        self.assertEqual(results[0]["verdict"], "FAIL")
        self.assertEqual(json.loads(results[0]["observed"]), row["observed"])
        for text in ("Lỗi chạy", "Trượt", "Thiếu", "Sai", "false", "kiểm tra diff", "Cần xem lại.",
                     "Lượt 2", "Tiếp", "app.py"):
            self.assertIn(text, page)

    def test_untrusted_content_is_literal(self):
        payload = '</pre><script>alert("x")</script>'
        self.run.update(suite=payload, models={"pi": "+1", "codex": "@bad"})
        row = dict(self.row, id=payload, activation=payload, note=' \t=1,"x"\r\ny',
                   given="-test", evidence={"html": payload},
                   turns=[dict(prompt=payload, reply=payload, writes=[payload])])
        page, results = self.reports([row])
        self.assertNotIn("<script", page)
        self.assertIn("&lt;script&gt;", page)
        self.assertEqual(results[0]["id"], payload)
        self.assertEqual(results[0]["note"], "'" + row["note"])
        self.assertEqual(results[0]["given"], "'-test")
        self.assertEqual([r["model"] for r in results], ["'+1", "'@bad"])

    def test_no_data_or_duplicate_cells(self):
        page, results = self.reports([])
        self.assertIn("Chưa có ca kiểm thử", page)
        self.assertEqual(results, [])
        with self.assertRaises(ValueError):
            self.reports([self.row, self.row])

    def test_default_model_has_observed_names_and_keeps_configured_value(self):
        self.run["models"]["pi"] = "default"
        page, results = self.reports([dict(self.row, evidence={"models": ["m&1", "m<2"]})])
        self.assertIn("Mặc định · m&amp;1 · m&lt;2", page)
        self.assertEqual(results[0]["model"], "default")
