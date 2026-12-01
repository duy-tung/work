# Prompt mẫu cho từng skill

Mỗi skill có một thư mục: `prompts.md` là những câu người dùng gõ thật, `criteria.md` là tiêu chí chỉ giám khảo đọc. Chạy lại cùng bộ prompt trước và sau mỗi lần sửa skill, theo cách mù trong `skills/write-skill/references/blind-eval.md`: mỗi lần chạy một thư mục tên giống dự án thật, không lộ chữ nào cho thấy đang bị đo, một giám khảo chấm hai bản dưới nhãn A và B, và chấm từ transcript chứ không từ lời tự khai.

Với skill chỉ-người-gọi, prompt được gõ sau lệnh của skill (cú pháp theo harness: xem README).

Thư mục này không theo định dạng của `claude plugin eval` (thư mục `evals/` với `case.yaml` hoặc `prompt.md` cùng `graders/`). Muốn chạy bằng công cụ đó trên Claude Code, chuyển từng prompt thành một case theo định dạng của nó.
