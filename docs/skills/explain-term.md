# explain-term

## Nó làm gì

Giải thích một thuật ngữ của domain lạ (machine learning, robotics, model sinh, metric đánh giá) cho người gốc SWE hay SDET, luôn theo bốn phần: nghĩa một câu, phép so sánh với phần mềm và chỗ nó sai, chỗ thuật ngữ xuất hiện trong repo, và nên test gì. Nó tra repo trước, và đọc nguồn gốc qua `research` khi câu hỏi phụ thuộc phiên bản hay con số. Skill không chứa kiến thức về sản phẩm hay hãng cụ thể nào.

## Khi nào dùng

Agent tự dùng khi một thuật ngữ như vậy xuất hiện mà chưa được giải thích, hoặc bạn hỏi nó nghĩa là gì. Khác `teach`: teach giải thích chung; explain-term có khuôn cố định kết thúc bằng góc test.

## Câu hỏi thường gặp

**Muốn nó biết model hay công cụ dự án đang dùng?**
Để ghi chú trong repo của dự án (GLOSSARY.md, `docs/research/`). Skill tra repo trước khi trả lời.

**Có tự ghi glossary không?**
Chỉ khi bạn nói đã hiểu hoặc bảo lưu.

## Thấy nó chạy khi

- Câu trả lời có đủ bốn phần, phần cuối là các check đo được.
- Nó nói rõ phiên bản hay đời model khi liên quan.
- Có đường dẫn tệp trong repo, hoặc nói là không tìm thấy.

## Nằm ở đâu

Dùng `research` và `glossary`. Góc test chung với `physical-ai-test-plan` (`test-angles.md` là bản sao, `scripts/check.py` giữ chúng giống nhau).
