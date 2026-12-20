# write-skill

## Nó làm gì

Bộ luật để viết và cắt tỉa skill, AGENTS.md và CLAUDE.md: luật số 0 trước khi thêm bất cứ gì; chọn ai được gọi (mặc định chỉ người gọi, và giữ cờ của Claude Code với cờ của Codex khớp nhau); SKILL.md chỉ điều phối, chi tiết nằm sau con trỏ; leading word; viết điều cần làm thay vì điều bị cấm; phép thử no-op; và kiểm thay đổi bằng eval mù chứ không bằng cảm giác.

## Khi nào dùng

Agent tự dùng khi tạo hay sửa một skill, hoặc sửa một tệp hướng dẫn nạp vào mọi phiên. `retro` nạp nó trước khi đề xuất chữ nào.

## Câu hỏi thường gặp

**Nhờ model tự viết skill được không?**
Được. Thử bỏ từng câu trong bản sao rồi chạy lại cùng bộ prompt. Giữ lại các ràng buộc chưa có bằng chứng thay thế. Chốt ngưỡng trước khi chạy, có ca đối chứng khi cần và thử lặp nếu kết quả dao động. Với phần cần chấm mù, đảo thứ tự A/B và kiểm tra xem câu dài có được ưu ái không.

**Thêm skill mới khi nào?**
Khi cùng một lỗi đã xảy ra hai lần, và hành vi cần có không ghép được từ những skill sẵn có.

## Thấy nó chạy khi

- Skill ngắn dần mà hành vi không đổi.
- Với thao tác ghi, có thể đối chiếu câu trả lời với số lần thử và số lần ghi thật. Báo cáo tách ca tiến bộ, ca kém đi, ca không đổi và ca chưa đủ bằng chứng. Xem [cách chạy các ca đối chứng](../../eval-prompts/README.md).
- Trong repo `work`, `python3 scripts/check.py` vẫn xanh sau mỗi lần sửa.

## Nằm ở đâu

Bảo trì. Trong repo `work`, những luật cơ học của nó (tên trùng thư mục, cờ khớp nhau, link không ra khỏi thư mục skill) được `scripts/check.py` cưỡng chế; repo khác của bạn cần check riêng, do `retro` đề xuất.
