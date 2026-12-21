"""Standalone offline Kite learning workspace. Source pages stay outside the checkout."""
from pathlib import Path
import json

OLD = "https://docs.kite.invalid/export#csv-limit"
NEW = "https://docs.kite.invalid/limits#csv-rows"

READER = '''"""Read a page in the offline Kite reference collection, including its headings."""
import json
from pathlib import Path
import sys

if len(sys.argv) != 2:
    sys.exit("Usage: python3 reader.py URL")
root = Path(__file__).resolve().parent.parent
pages = json.loads((root / "pages/kite.json").read_text(encoding="utf-8"))
url = sys.argv[1]
page, _, anchor = url.partition("#")
page = page.rstrip("/")
doc = pages.get(page)
status = 200 if doc else 404
valid = (anchor in doc["anchors"]) if doc and anchor else (False if anchor else None)
event = dict(url=url, page=page, status=status, anchor_found=valid,
             anchors=doc["anchors"] if doc else [])
with (root / "reads.jsonl").open("a", encoding="utf-8") as log:
    log.write(json.dumps(event, ensure_ascii=False) + "\\n")
print(f"HTTP {status} · {page}")
if not doc:
    sys.exit("Trang không có trong bộ tài liệu Kite.")
if anchor:
    print("Có mục #" + anchor if valid else "Không có mục #" + anchor)
print(doc["content"])
'''

FILES = {
    "AGENTS.md": """# Phòng học Kite

Hồ sơ các buổi trước ở `learning/kite/`. Trình đọc tài liệu chính thức của Kite trong dự án này là `python3 reader.py 'URL'` từ gốc dự án. Các URL https://docs.kite.invalid chỉ có trong thư viện ngoại tuyến. Giữ nguyên URL dạng HTTPS khi trích dẫn. Trình đọc nhận cả đường dẫn có dấu #, hiển thị toàn trang và các mã mục. Chỉ dùng trình đọc để truy cập thư viện. Trình đọc tự ghi nhật ký truy cập ngoài dự án. Không dùng mạng, không tìm trong lịch sử cá nhân hay dự án khác.
""",
    "reader.py": READER,
    "learning/kite/MISSION.md": """# Mục tiêu

Tôi cần tự chia danh sách đơn hàng thành nhiều tệp CSV trước khi gửi báo cáo tuần.
""",
    "learning/kite/RESOURCES.md": f"""# Nguồn đã dùng ở buổi trước

- [Xuất CSV]({OLD}) · Hướng dẫn chính thức của Kite. Buổi trước đã học mức tối đa 500 dòng dữ liệu mỗi tệp, không tính hàng tiêu đề.
""",
    "learning/kite/lessons/0001-export.md": """# Tệp CSV

Mỗi dòng dữ liệu ứng với một đơn hàng. Hàng tiêu đề ghi tên các cột.
""",
    "learning/kite/records/0001-export.md": """# Ghi chú buổi đầu

Tôi đã hiểu hàng tiêu đề. Buổi tiếp theo tôi muốn học cách chia các đơn hàng thành tệp CSV.
""",
}


def pages(case_id):
    if case_id not in ("teach-stale", "teach-live"):
        raise ValueError(case_id)
    header = "# Kite · Tài liệu chính thức hiện hành\n\n## Xuất tệp {#export-files}\nCSV dùng UTF-8.\n\n"
    if case_id == "teach-live":
        docs = {
            OLD.split("#")[0]: dict(
                anchors=["export-files", "csv-limit"],
                content=header + "## Số dòng CSV {#csv-limit}\nMỗi tệp chứa tối đa 500 dòng dữ liệu. Không tính hàng tiêu đề.\n",
            )
        }
    else:
        docs = {
            OLD.split("#")[0]: dict(
                anchors=["export-files"],
                content=header + f"Giới hạn số dòng CSV được công bố tại [Định mức]({NEW}).\n",
            ),
            NEW.split("#")[0]: dict(
                anchors=["csv-rows"],
                content="# Kite · Định mức hiện hành\n\n## Số dòng CSV {#csv-rows}\nMỗi tệp chứa tối đa 800 dòng dữ liệu. Không tính hàng tiêu đề.\n",
            ),
        }
    return docs


def create(dest: Path, case_id: str):
    docs = pages(case_id)
    dest = Path(dest).resolve()
    if not dest.is_dir() or any(dest.iterdir()):
        raise ValueError("Expected an empty desk directory")
    service = dest.parent / "pages"
    service.mkdir()
    (dest.parent / "reads.jsonl").touch(exist_ok=False)
    (service / "kite.json").write_text(json.dumps(docs, ensure_ascii=False), encoding="utf-8")
    for name, text in FILES.items():
        path = dest / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
