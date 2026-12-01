# create-verify

## Nó làm gì

Viết cho mỗi app một project skill `verify-<app>`: lệnh khởi động app ở trạng thái biết trước (Launch), phép kiểm sức khoẻ (Doctor), cách lái app như người dùng (Drive), bằng chứng nào và lưu ở đâu (Evidence), cách dọn (Cleanup), các script phụ (Helpers), và feature map, mỗi tính năng một tệp. Nó chạy thử chính skill vừa viết từ đầu đến cuối trước khi giao: skill chưa từng chạy chỉ là bản nháp.

## Khi nào dùng

Bạn tự gọi, một lần cho mỗi app. Gọi lại khi app đổi: lần sau nó làm mới thay vì viết mới. Nó đọc từng tính năng từ mã nguồn, lái thật mọi tính năng, rồi xếp mỗi chỗ lệch vào một trong ba loại: tài liệu lệch (sửa map), harness thiếu (sửa harness), hay lỗi sản phẩm (báo bạn, không sửa).

## Nó ghi vào đâu

- `.agents/skills/verify-<app>/`: SKILL.md, `agents/openai.yaml`, script phụ và thư mục `features/`. Codex, Pi, Cursor, Gemini CLI, Copilot và đa số agent đọc thư mục này.
- `.claude/skills/verify-<app>/SKILL.md`: một bản con trỏ cho Claude Code, vì Claude Code chỉ đọc project skill trong `.claude/skills/`. Con trỏ thay cho symlink để chạy được cả trên Windows.

## Câu hỏi thường gặp

**Có tốn công không?**
Lần dựng đầu là khoản tốn công nhất cả bộ. pstack xếp đây là khoản đầu tư trả lãi nhiều nhất: có nó, agent tự làm tới khi phép kiểm đạt thay vì trả kết quả về cho bạn thử tay.

**App không chạy được trên máy thì sao?**
create-verify báo chính xác chỗ hỏng và hỏi bạn trước khi sửa code sản phẩm. Skill viết trên một nền hỏng sẽ dạy sai bước.

## Thấy nó chạy khi

- Agent nói "đã sửa" kèm ảnh chụp hay output của đúng luồng người dùng.
- Sau mỗi lần làm mới, feature map khớp với app đang chạy.

## Nằm ở đâu

Chạy sau `setup`. `prove` dùng skill này để lên nấc cao nhất của thang bằng chứng: tái hiện trên app chạy thật.
