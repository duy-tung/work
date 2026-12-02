# physical-ai-test-plan

## Nó làm gì

Biến một model card, PR, ticket hay tính năng trong dự án physical AI thành test plan qua sáu lớp: dữ liệu vào, dữ liệu tổng hợp, chất lượng model sau post-train, dịch vụ inference, hồi quy trên output ngẫu nhiên, và robot hay mô phỏng. Mỗi check có cách chạy, ngưỡng đạt, số lần chạy và lúc chạy. Kế hoạch là một tệp để team review.

## Khi nào dùng

Bạn tự gọi khi nhận một việc mới cần test mà chưa quen domain. Nó hỏi qua `grill` những điều chưa quyết được (checkpoint nào, metric nào, có robot thật không), tối đa ba câu mỗi vòng.

## Câu hỏi thường gặp

**Lớp không liên quan?**
Một dòng nói vì sao bỏ qua, để người đọc biết là đã xét.

**Bắt đầu từ check nào?**
Ba check đầu được đánh dấu theo chi phí của lỗi chia cho chi phí chạy.

## Thấy nó chạy khi

- Có ít nhất một check closed-loop khi việc chạm tới hành động robot.
- Mỗi check đánh dấu existing, extend hoặc new.

## Nằm ở đâu

Dùng `research`, `grill`, `glossary`. Sau đó: `interrogate` trên kế hoạch, `eval-regression` khi có golden set.
