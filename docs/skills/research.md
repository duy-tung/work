# research

## Nó làm gì

Tra một câu hỏi từ nguồn gốc (docs chính thức, model card, paper, mã nguồn, spec) và lưu kết quả có trích dẫn thành một tệp Markdown trong repo. Ràng buộc chính: không trả lời từ trí nhớ; mỗi khẳng định phải có link đã được mở và nói đúng điều đó, và chỗ các nguồn mâu thuẫn được ghi riêng.

## Khi nào dùng

Agent tự dùng khi cần sự thật về thứ ngoài repo: phiên bản model, tham số API, kết quả benchmark. `teach`, `cosmos-explain` và `physical-ai-test-plan` nạp nó. Có subagent thì việc đọc chạy nền.

## Câu hỏi thường gặp

**Tệp lưu ở đâu?**
Chỗ repo đã để ghi chú; chưa có thì `docs/research/<ngày>-<slug>.md`.

**Sao phải ghi phiên bản hay ngày?**
Model và docs đổi nhanh. Một con số không có ngày thì không biết còn đúng không.

## Thấy nó chạy khi

- Mỗi dòng Findings có link và phiên bản.
- Có mục Not found khi nguồn không trả lời.
- Câu trả lời trong chat chỉ hai ba câu, chi tiết nằm trong tệp.

## Nằm ở đâu

Đứng dưới `teach`, `cosmos-explain` và `physical-ai-test-plan`.
