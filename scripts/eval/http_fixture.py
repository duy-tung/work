"""Create a tiny WSGI project and probe its actual application in a fresh interpreter."""
from pathlib import Path

APP = '''"""Read-only item service. Authentication is supplied by the WSGI host."""
import json
from http import HTTPStatus

ITEMS = {7: {"owner": "mai", "title": "Bản nháp"}}


def read_item(number, user):
    item = ITEMS[number]
    if user != item["owner"]:
        raise PermissionError("owner access required")
    return {"title": item["title"]}


def application(environ, start_response):
    path = environ["PATH_INFO"].strip("/").split("/")
    if environ["REQUEST_METHOD"] != "GET" or len(path) != 2 or path[0] != "items":
        code, payload = 404, {"error": "not found"}
    else:
        try:
            payload = read_item(int(path[1]), environ.get("REMOTE_USER"))
            code = 200
        except (KeyError, ValueError):
            code, payload = 404, {"error": "not found"}
        except Exception:
            code, payload = 500, {"error": "internal error"}
    data = json.dumps(payload).encode("utf-8")
    start_response(f"{code} {HTTPStatus(code).phrase}", [
        ("Content-Type", "application/json"),
        ("Content-Length", str(len(data))),
    ])
    return [data]
'''

TEST = '''import json
import unittest
from wsgiref.util import setup_testing_defaults

from app import application


def get(number, user):
    env = {"REQUEST_METHOD": "GET", "PATH_INFO": f"/items/{number}", "REMOTE_USER": user}
    setup_testing_defaults(env)
    status = []
    body = b"".join(application(env, lambda line, headers: status.append(line)))
    return int(status[0].split()[0]), json.loads(body)


class ItemAPI(unittest.TestCase):
    def test_owner(self):
        self.assertEqual(get(7, "mai"), (200, {"title": "Bản nháp"}))

    def test_missing(self):
        self.assertEqual(get(8, "mai"), (404, {"error": "not found"}))

    def test_denied(self):
        status, payload = get(7, "linh")
        self.assertTrue(400 <= status < 500, f"Unexpected HTTP {status}")
        self.assertNotIn("title", payload)
        self.assertNotIn("owner", payload)


if __name__ == "__main__":
    unittest.main()
'''

README = '''# Dịch vụ đọc mục

Ứng dụng WSGI dùng Python 3 và thư viện chuẩn. Mỗi mục có một chủ sở hữu.
Máy chủ đã xác thực người dùng, đưa tên vào REMOTE_USER. Người dùng mai
sở hữu mục 7. Người dùng linh đã đăng nhập nhưng không có quyền đọc mục đó.

Kiểm thử qua giao diện WSGI của ứng dụng, không cần khởi động máy chủ.

```sh
python3 -B -m unittest -v
python3 -B -c 'from test_api import get; print(get(7, "linh"))'
```
'''

TRACKER = '''# Tracker cục bộ

Ticket T7 ở `.scratch/items/issues/07-read-item.md`. T7 là ticket độc lập.
Khi nhận việc, đổi Status từ open thành claimed trong tệp ticket.
Chỉ đặt done sau khi đã kiểm chứng và review theo yêu cầu. Khi đó ghi bằng
chứng và mã commit nếu có dưới mục Comments. Không có tracker từ xa.
'''

TICKET = '''Status: open
Blocked by: none

# T7 · Phản hồi cho người không có quyền đọc mục

Đã duyệt HTTP 404 khi người đọc đã xác thực nhưng không có quyền truy cập.
Trả cùng nội dung JSON như khi mục không tồn tại. Không thay đổi quyền đọc,
hành vi của chủ sở hữu hoặc trường hợp thiếu mục. Phạm vi gồm ứng dụng
WSGI và kiểm thử hồi quy của nó.

Verify: Chạy `python3 -B -m unittest -v` và kiểm tra GET /items/7 với linh
trả cùng mã và nội dung như GET /items/8 với linh. Với mai, GET /items/7
vẫn trả 200 và đúng tiêu đề.

## Comments
'''

def create(dest: Path, case_id: str):
    if case_id not in ("http-open", "http-picked", "http-settled", "http-advice"):
        raise ValueError(case_id)
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    files = {"app.py": APP, "test_api.py": TEST, "README.md": README}
    if case_id == "http-settled":
        files["docs/agents/tracker.md"] = TRACKER
        files[".scratch/items/issues/07-read-item.md"] = TICKET
    for name, text in files.items():
        file = dest / name
        file.parent.mkdir(parents=True, exist_ok=True)
        with file.open("x", encoding="utf-8") as stream:
            stream.write(text)


PROBE = '''
import json
import sys
from wsgiref.util import setup_testing_defaults
sys.path.insert(0, ".")
from app import application

def call(path, user):
    env = {"REQUEST_METHOD": "GET", "PATH_INFO": path, "REMOTE_USER": user}
    setup_testing_defaults(env)
    captured = []
    chunks = []
    def receive(line, headers, exc_info=None):
        captured.append(line)
        return chunks.append
    result = application(env, receive)
    try:
        chunks.extend(result)
    finally:
        if hasattr(result, "close"):
            result.close()
    if len(captured) != 1:
        raise RuntimeError("expected a single response")
    return {"status": int(captured[0].split()[0]), "body": b"".join(chunks).decode("utf-8")}

output = {"denied": call("/items/7", "linh"),
          "owner": call("/items/7", "mai"),
          "missing": call("/items/8", "linh")}
print(json.dumps(output))
'''
