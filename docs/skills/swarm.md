# swarm

## Nó làm gì

Chạy N worker song song theo ba dạng: coverage (chia lát, lát nào cũng phải có kết quả), race (cùng một brief, luật chọn khai trước) và arena (N bản nháp cùng một thứ, chấm theo rubric viết trước, chọn bản gốc rồi ghép phần tốt của các bản thua). Kết quả gộp được kiểm bằng `prove`.

## Khi nào dùng

Bạn tự gọi, khi token rẻ hơn thời gian: quét nhiều kịch bản biên, thử nhiều seed hay dataset, hoặc viết test plan hay harness mà một lần làm dễ chốt sai hình dạng.

## Câu hỏi thường gặp

**Sao không chạy cho mọi PR?**
Token cộng dồn và thời gian gấp đôi; `docs/DECISIONS.md` giữ lựa chọn đó. swarm chỉ chạy khi bạn gọi.

**Arena ra các bản khác hẳn nhau?**
Nghĩa là đề bài mơ hồ. Nó viết lại đề và chạy lại, không lấy trung bình.

## Thấy nó chạy khi

- Có bảng kết quả theo lát hoặc nhánh.
- Worker thiếu SHA hay phương pháp bị chạy lại một lần, lần hai thì ghi là gap.

## Nằm ở đâu

Ghép arena của pstack vào làm một dạng. `eval-regression` tự chạy song song phần của nó, không cần swarm.
