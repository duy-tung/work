# explain-term

## Nó làm gì

Giải thích nghĩa của một thuật ngữ trong dự án, so sánh với khái niệm quen thuộc, chỉ nơi nó xuất hiện trong repo và gợi ý cách kiểm tra. Agent tra từ điển của đúng ngữ cảnh trước. Nếu câu trả lời phụ thuộc phiên bản, agent dùng `research` để kiểm nguồn gốc.

## Khi nào dùng

Agent tự dùng khi một thuật ngữ như vậy xuất hiện mà chưa được giải thích, hoặc bạn hỏi nó nghĩa là gì. Khác `teach`: teach giải thích chung; explain-term có khuôn cố định kết thúc bằng góc test.

## Câu hỏi thường gặp

**Làm sao để agent hiểu đúng cách nhóm dùng một từ?**
Để ghi chú trong repo của dự án (GLOSSARY.md, `docs/research/`). Skill tra repo trước khi trả lời.

**Có tự ghi glossary không?**
Chỉ khi bạn nói đã hiểu hoặc bảo lưu.

## Thấy nó chạy khi

- Câu trả lời có đủ bốn phần, phần cuối là các check đo được.
- Nó nói rõ phiên bản khi cần.
- Có đường dẫn tệp trong repo, hoặc nói là không tìm thấy.

## Nằm ở đâu

Dùng `research` để kiểm chứng và `glossary` để ghi lại thuật ngữ.
