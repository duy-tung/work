# swarm

## Nó làm gì

Chạy N worker song song theo ba dạng: coverage (chia lát, lát nào cũng phải có kết quả), race (cùng một brief, luật chọn khai trước) và arena (N bản nháp cùng một thứ, chấm theo rubric viết trước, chọn bản gốc rồi ghép phần tốt của các bản thua). Kết quả gộp được kiểm bằng `prove`.

## Khi nào dùng

Bạn tự gọi, khi token rẻ hơn thời gian: quét nhiều kịch bản biên, thử trên nhiều nền tảng, hoặc viết test plan hay harness mà một lần làm dễ chốt sai hình dạng.

## Câu hỏi thường gặp

**Sao không chạy cho mọi PR?**
Token cộng dồn và thời gian gấp đôi; `docs/DECISIONS.md` giữ lựa chọn đó. swarm chỉ chạy khi bạn gọi.

**Arena ra các bản khác hẳn nhau?**
Nghĩa là đề bài mơ hồ. Nó viết lại đề và chạy lại, không lấy trung bình.

## Thấy nó chạy khi

- Có bảng kết quả theo lát hoặc nhánh. Không còn tác vụ chạy ngầm khi báo cáo hoàn tất.
- Worker thiếu SHA hay phương pháp bị chạy lại một lần, lần hai thì ghi là gap.

## Nằm ở đâu

Gọi khi có nhiều cách tiếp cận đáng thử. `prove` kiểm kết quả gộp. `interrogate` phù hợp khi bạn muốn tìm điểm yếu của một phương án đã chọn.
