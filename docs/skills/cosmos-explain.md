# cosmos-explain

## Nó làm gì

Giải thích một thuật ngữ physical AI (Cosmos, world foundation model, VLA, diffusion, sim2real, Isaac Lab, post-training, metric đánh giá) cho người gốc SWE hay SDET, luôn theo bốn phần: nghĩa một câu, phép so sánh với phần mềm và chỗ nó sai, chỗ thuật ngữ xuất hiện trong repo, và nên test gì. Nó tra repo trước, và đọc model card qua `research` khi câu hỏi phụ thuộc phiên bản hay con số.

## Khi nào dùng

Agent tự dùng khi một thuật ngữ như vậy xuất hiện mà chưa được giải thích, hoặc bạn hỏi nó nghĩa là gì. Khác `teach`: teach giải thích chung; cosmos-explain có khuôn cố định kết thúc bằng góc test, và có bản đồ model Cosmos trong `references/cosmos.md` (ghi ngày kiểm).

## Câu hỏi thường gặp

**Bản đồ model cũ rồi?**
Nó ghi ngày kiểm. Câu hỏi về phiên bản, cỡ hay điểm số luôn đi qua `research`. Cập nhật tệp khi NVIDIA ra đời mới.

**Có tự ghi glossary không?**
Chỉ khi bạn nói đã hiểu hoặc bảo lưu.

## Thấy nó chạy khi

- Câu trả lời có đủ bốn phần, phần cuối là các check đo được.
- Nó nói rõ đời Cosmos nào.
- Có đường dẫn tệp trong repo, hoặc nói là không tìm thấy.

## Nằm ở đâu

Dùng `research` và `glossary`. Góc test chung với `physical-ai-test-plan` (`test-angles.md` là bản sao, `scripts/check.py` giữ chúng giống nhau).
