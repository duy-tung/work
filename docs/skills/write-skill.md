# write-skill

## Nó làm gì

Bộ luật để viết và cắt tỉa skill, AGENTS.md và CLAUDE.md: luật số 0 trước khi thêm bất cứ gì; chọn ai được gọi (mặc định chỉ người gọi, và giữ cờ của Claude Code với cờ của Codex khớp nhau); SKILL.md chỉ điều phối, chi tiết nằm sau con trỏ; leading word; viết điều cần làm thay vì điều bị cấm; phép thử no-op; và kiểm thay đổi bằng eval mù chứ không bằng cảm giác.

## Khi nào dùng

Agent tự dùng khi tạo hay sửa một skill, hoặc sửa một tệp hướng dẫn nạp vào mọi phiên. `retro` nạp nó trước khi đề xuất chữ nào.

## Câu hỏi thường gặp

**Nhờ model tự viết skill được không?**
Được, nhưng bản đầu thường dài. Chạy phép thử no-op: xoá từng câu, chạy lại cùng bộ prompt, câu nào không làm đổi hành vi thì xoá cả câu.

**Thêm skill mới khi nào?**
Khi cùng một lỗi đã xảy ra hai lần, và hành vi cần có không ghép được từ những skill sẵn có.

## Thấy nó chạy khi

- Skill ngắn dần mà hành vi không đổi.
- Trong repo `work`, `python3 scripts/check.py` vẫn xanh sau mỗi lần sửa.

## Nằm ở đâu

Bảo trì. Trong repo `work`, những luật cơ học của nó (tên trùng thư mục, cờ khớp nhau, link không ra khỏi thư mục skill) được `scripts/check.py` cưỡng chế; repo khác của bạn cần check riêng, do `retro` đề xuất.
