# setup

## Nó làm gì

Agent đọc repo rồi hỏi trong một vòng về tracker, công cụ bạn dùng và quyền chia sẻ khi review. Nếu phát hiện các phần của dự án dùng thuật ngữ theo những nghĩa khác nhau, agent đề xuất tách từ điển theo ngữ cảnh. Bạn xem và chỉnh bản nháp trước khi ghi. Nội dung sẵn có được giữ lại.

## Khi nào dùng

Bạn tự gọi; agent không tự chạy nó. Chạy một lần cho mỗi repo, và chạy lại khi muốn đổi tracker hay đổi model dùng để review.

## Nó tạo ra gì

| Tệp | Nội dung |
|---|---|
| `AGENTS.md` | Bốn mục: chỗ tìm mọi thứ, luật trả lời (bằng chứng, hoặc nhãn đo được, suy ra, đoán), thứ tự xử lý ngữ cảnh ở ranh giới pha, và bảng luật kèm thứ cưỡng chế từng luật. |
| `CLAUDE.md` | Chỉ khi tệp đã có: thêm dòng `@AGENTS.md`. Không có CLAUDE.md thì Claude Code tự đọc AGENTS.md. |
| `CODING_STANDARDS.md` | Chỉ khi repo chưa có tệp chuẩn nào. Chứa luật cần phán đoán, do reviewer áp dụng; luật mà công cụ kiểm được thì thành check. |
| `docs/agents/tracker.md` | Cách tạo, đọc, chặn, nhận và đóng việc trên tracker bạn chọn: GitHub, GitLab, markdown cục bộ, hoặc tracker bạn tự mô tả. |
| `docs/agents/review.md` | Có dùng model khác họ để review không, và model đó được xem gì. Mặc định: không. |
| `GLOSSARY-MAP.md` | Khi bạn đồng ý tách từ điển, tệp này dẫn đến từng từ điển và thư mục ADR. Đường dẫn dự kiến được đánh dấu cho tới khi có nội dung. |
| `.gitignore` | Thêm `.work/`, nơi chứa trạng thái chạy và bằng chứng. |

GLOSSARY.md và `docs/adr/` không được tạo sẵn: skill `glossary` tạo chúng khi có thuật ngữ hay quyết định đầu tiên.

Bảng "Rules and what enforces them" là chỗ luật số 0 được thực thi. Mỗi luật một dòng; cột phải ghi lint, hook hay CI nào cưỡng chế nó. Ô phải còn trống nghĩa là luật đó mới chỉ là lời dặn, và `retro` tính nó là một lần lặp.

## Tracker trên GitHub hay GitLab

Tracker cần một repo truy cập được: khi chưa có remote, setup hỏi URL và thêm nó, rồi kiểm `gh repo view` hay `glab repo view` in ra đúng project. Mẫu tracker dặn agent chỉ mở issue vào repo của bạn: trong một fork, `gh` có thể mặc định đẩy sang repo gốc, nên trước issue đầu tiên của mỗi phiên agent kiểm repo đích.

## Câu hỏi thường gặp

**Có cần đổi tên CONTEXT.md không?**
Chỉ khi nội dung thực sự là từ điển miền nghiệp vụ cũ. Với CONTEXT-MAP.md, kiểm tra xem tệp có ánh xạ các từ điển hay không. Nếu tệp chứa hướng dẫn cho agent hoặc kiêm nhiều vai trò, giữ nguyên. Kiểm tra cả liên kết tượng trưng và những nơi tham chiếu trước khi đề nghị chuyển tên.

**Repo đã có CLAUDE.md dài, có bị ghi đè không?**
Không. Với tệp thường, setup đề xuất thêm dòng `@AGENTS.md` nếu thiếu. Khi có xung đột liên kết, agent giữ nguyên tệp và báo phần cần xử lý. Muốn CLAUDE.md gọn lại thì để `retro` dời dần từng dòng nhắc sang check hoặc CODING_STANDARDS.md.

**Không dùng GitHub thì sao?**
Chọn markdown cục bộ dưới `.scratch/`, hoặc mô tả tracker của bạn trong một đoạn; setup ghi lại thành `docs/agents/tracker.md` để mọi skill khác đọc. Chưa chạy setup thì `spec`, `tickets` và `away` tạm dùng bố cục markdown cục bộ.

## Thấy nó chạy khi

- AGENTS.md chỉ có con trỏ và những luật có thứ cưỡng chế, đọc hết trong một màn hình.
- Nhìn bảng luật là biết ngay luật nào chưa có gì cưỡng chế.

## Nằm ở đâu

Bước chạy một lần, trước mọi thứ khác. Tiếp theo: `create-verify` cho từng app. Bản đồ cả bộ: `start ?`.
