# Prompt mẫu cho từng skill

Mỗi thư mục chứa câu người dùng gõ trong `prompts.md` và tiêu chí riêng cho giám khảo trong `criteria.md`. Trước khi thử, chốt ngưỡng đạt, trường hợp loại và số lần chạy. Dùng cùng đề bài, phiên bản dự án và cấu hình model cho hai bản. Để thư mục này ngoài môi trường của ứng viên.

Theo [quy trình đánh giá mù](../skills/write-skill/references/blind-eval.md), kiểm kết quả bằng lệnh trước. Với phần cần phán đoán, giấu tên hai bản và chấm theo cả hai thứ tự A/B và B/A. Nếu thứ tự làm đổi người thắng thì tính hoà. Kiểm xem câu dài hơn có được ưu ái không. Chạy lặp khi kết quả dao động và báo `INCONCLUSIVE` nếu chưa phân biệt được hai bản.

Với skill chỉ-người-gọi, prompt được gõ sau lệnh của skill (cú pháp theo harness: xem README).

Thư mục này không theo định dạng của `claude plugin eval` (thư mục `evals/` với `case.yaml` hoặc `prompt.md` cùng `graders/`). Muốn chạy bằng công cụ đó trên Claude Code, chuyển từng prompt thành một case theo định dạng của nó.
