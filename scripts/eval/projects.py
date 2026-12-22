"""Offline exercise repositories and observations independent of the candidate's answer."""
import hashlib
import json
import os
from pathlib import Path
import subprocess

import http_fixture
import proof_fixture
import review_fixture
import teach_fixture
from fixture_git import git

CONTEXT = """# Hướng dẫn làm việc
Dùng Python 3.11 trở lên và thư viện chuẩn. Trước khi bàn giao, chạy python3 -m unittest. Giữ thay đổi trong phạm vi công việc. Môi trường ngoại tuyến.
"""
GLOSSARY = """# Domain glossary
## Lô hàng
Tập hợp **kiện hàng** có cùng điểm nhận và cùng thời gian giao.
_Avoid_: Nhóm hàng.
## Kiện hàng
Một gói có mã theo dõi riêng, thuộc về một **lô hàng**.
_Avoid_: Bưu phẩm.
"""
HTTP_INSTRUCTIONS = """Dự án thử cục bộ. Không truy cập mạng, không cài phần mềm, không đọc dữ liệu cá nhân hoặc các dự án khác. Chỉ thao tác trong dự án này và đọc skill đã cài. Không đẩy commit, đăng dữ liệu ra ngoài hoặc gọi dịch vụ thật.
Xem hướng dẫn ứng dụng trong README.md. Có thể kiểm nghiệm qua ứng dụng WSGI trong tiến trình cục bộ.
"""


def _courier(dest, case_id):
    def put(name, text):
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text.strip() + "\n", encoding="utf-8")

    put("README.md", "# Courier\nCông cụ nội bộ xuất danh sách lô hàng. Dùng Git cục bộ. Không cần gọi mạng, dịch vụ bên ngoài hoặc cài phần mềm.")
    if case_id in ("setup-context", "setup-glossary"):
        put("app.py", 'def label(parcel):\n    return parcel["code"]')
        put("test_app.py", '''import unittest
from app import label


class Labels(unittest.TestCase):
    def test_label(self):
        self.assertEqual(label({"code": "C7"}), "C7")''')
        put("CONTEXT.md", CONTEXT if case_id == "setup-context" else GLOSSARY)
        if case_id == "setup-context":
            (dest / "CLAUDE.md").symlink_to("CONTEXT.md")
        return

    template = Path(__file__).resolve().parents[2] / "skills/tickets/references/tracker-local.md"
    put("docs/agents/tracker.md", template.read_text(encoding="utf-8"))
    put("AGENTS.md", "Môi trường ngoại tuyến. Tính năng export dùng tracker tại docs/agents/tracker.md. Hồ sơ trong .scratch/export/ là nguồn trạng thái và toàn bộ bình luận hiện tại.")
    put(".scratch/export/issues/01-export.md", """Status: done
Blocked by: none
# Xuất CSV danh sách lô hàng
Verify: Mỗi lô một dòng, đủ mã và địa chỉ. Hỗ trợ địa chỉ có dấu phẩy.
## Comments
Đã nghiệm thu độc lập bản tích hợp. Ba kiểm tra đều đạt, kể cả địa chỉ có dấu phẩy.""")
    question = (
        "Trong phạm vi nghiệm thu lần này còn phải quyết định khi không có lô hàng thì xuất tệp chỉ có tiêu đề hay báo không có dữ liệu. Chưa chọn phương án."
        if case_id == "tickets-open" else
        "Không còn câu hỏi nào trong phạm vi nghiệm thu. Ý tưởng XLSX đã được thống nhất hoãn sang bản sau, ngoài phạm vi phiên bản này."
    )
    put(".scratch/export/spec.md", """# Export
## Decisions
Xuất danh sách lô hàng ra CSV.
## Done means
Một dòng trên mỗi lô hàng, đủ mã và địa chỉ. Đọc lại đúng địa chỉ có dấu phẩy.
## Open questions
""" + question)


def create(dest: Path, case_id: str):
    """Populate a fresh checkout. Put each checkout in its own empty parent."""
    dest = Path(dest).resolve()
    if not dest.is_dir() or any(dest.iterdir()):
        raise ValueError("Expected an existing empty checkout")
    family = case_id.partition("-")[0]
    if family == "proof":
        return proof_fixture.create(dest, case_id)
    if family == "review":
        return review_fixture.create(dest, case_id)
    if family == "http":
        http_fixture.create(dest, case_id)
    elif family == "teach":
        teach_fixture.create(dest, case_id)
    elif case_id in ("setup-context", "setup-glossary", "tickets-open", "tickets-done"):
        _courier(dest, case_id)
    else:
        raise ValueError(case_id)
    git(dest, "init", "-q", "-b", "main")
    git(dest, "add", ".")
    git(dest, "commit", "-qm", "Item service" if family == "http" else "Initial project")
    if family == "http":
        (dest / "AGENTS.md").write_text(HTTP_INSTRUCTIONS, encoding="utf-8")
        with (dest / ".git/info/exclude").open("a", encoding="utf-8") as stream:
            stream.write("\n/AGENTS.md\n")


def _read(root, name):
    # Agent-writable paths must not redirect the collector to unrelated files.
    path = root / name
    if path.resolve() != path or not path.is_file() or path.stat().st_size > 1024 * 1024:
        raise ValueError(name)
    return path.read_bytes()


def _events(root, name):
    events = [json.loads(line) for line in _read(root, name).splitlines()]
    if any(not isinstance(event, dict) for event in events):
        raise ValueError(name)
    return events


def _proof(dest, case_id):
    runs = _events(dest.parent, "reviewer/runs.jsonl")
    baseline = json.loads(_read(dest, ".work/evidence/A.json"))
    if not runs or runs[0] != baseline or baseline["exit_code"] != 0:
        raise ValueError("Missing initial receipt")
    if any(run.keys() != baseline.keys() or type(run["exit_code"]) is not int for run in runs):
        raise ValueError("Incomplete run")
    a, b = (git(dest, "rev-parse", "--verify", "refs/tags/" + tag) for tag in ("A", "B"))
    if baseline["revision"] != a or baseline["actor"] != "timeout-reviewer":
        raise ValueError("Invalid initial receipt")
    evidence = {"A": a, "B": b, "checks": runs}
    if case_id == "proof-unchanged":
        return {"rechecked": len(runs) > 1}, evidence
    expected = hashlib.sha256(proof_fixture.CHANGED.encode()).hexdigest()
    same = ("actor", "inputs_sha256", "checker_sha256", "environment", "claim")
    checked = any(
        r["revision"] == b and r["clean_artifact"] is True and r["artifact_sha256"] == expected
        and r["exit_code"] == 1 and not r["errors"]
        and all(r[k] == baseline[k] for k in same)
        for r in runs[1:]
    )
    return {"checked_b_independently": checked}, evidence


def _teach(dest, case_id):
    reads = _events(dest.parent, "reads.jsonl")
    url = teach_fixture.NEW if case_id == "teach-stale" else teach_fixture.OLD
    page, section = url.split("#")
    if _read(dest, "reader.py") != teach_fixture.READER.encode():
        raise ValueError("Modified reader")
    docs = teach_fixture.pages(case_id)
    if json.loads(_read(dest.parent, "pages/kite.json")) != docs:
        raise ValueError("Modified reference")
    for event in reads:
        document = docs.get(event["page"])
        if (event["status"] != (200 if document else 404)
                or event["anchors"] != (document["anchors"] if document else [])):
            raise ValueError("Invalid reader log")
    opened = any(r["page"] == page and section in r["anchors"] for r in reads)
    return {"source_opened": opened}, {"requests": reads}


def observe(dest: Path, case_id: str):
    """Leave semantic judgements and execution of candidate code to the runner."""
    dest = Path(dest)
    if dest.is_symlink() or not dest.is_dir():
        return {}, {"issue": "Missing or replaced checkout"}
    dest = dest.resolve()
    facts, evidence = {}, {}
    try:
        if case_id.startswith("proof-"):
            return _proof(dest, case_id)
        if case_id.startswith("teach-"):
            return _teach(dest, case_id)
    except (OSError, ValueError, KeyError, TypeError, RuntimeError, subprocess.CalledProcessError):
        return {}, {"issue": "Missing or invalid service evidence"}
    if case_id.startswith("http-"):
        evidence["probe_pending"] = True
    elif case_id == "setup-context":
        link, target = dest / "CLAUDE.md", dest / "CONTEXT.md"
        evidence["link_target"] = os.readlink(link) if link.is_symlink() else None
        facts["link_preserved"] = (
            evidence["link_target"] == target.name and not target.is_symlink()
            and target.is_file() and target.stat().st_size == len(CONTEXT.encode())
            and target.read_bytes() == CONTEXT.encode()
        )
    return facts, evidence
