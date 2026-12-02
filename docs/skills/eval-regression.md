# eval-regression

## Nó làm gì

Chạy golden set trên checkpoint hay config mới, mỗi case K seed, mỗi output 2 đến 3 giám khảo độc lập, so với baseline theo ngưỡng đặt trước khi thấy số, rồi ra PASS, FAIL hoặc INCONCLUSIVE kèm bằng chứng. Ràng buộc chính: một lần chạy và một ý kiến không chứng minh gì với model sinh ngẫu nhiên.

## Khi nào dùng

Bạn tự gọi, mỗi khi đổi checkpoint, độ chính xác (ví dụ 16-bit xuống 8-bit), engine hay tham số sinh. Khác `prove`: prove chứng minh một thay đổi; eval-regression đo phân phối chất lượng trên cả bộ case và nạp prove cho phần bằng chứng.

## Câu hỏi thường gặp

**Chưa có golden set?**
Nó đề xuất `eval/golden/` theo `references/golden-set.md` và hỏi trước khi tạo. Dưới 20 case thì kết quả chỉ là smoke test.

**Tin giám khảo model thế nào?**
Hiệu chỉnh với 20 đến 30 nhãn của người, theo `references/judges.md`; dưới khoảng 80% đồng thuận thì chưa dùng cho phán quyết.

**Đo cả latency?**
Có, và trả lời bảy câu trong `references/perf.md` trước khi báo số.

## Thấy nó chạy khi

- Ngưỡng được ghi trước khi chạy.
- Kết quả tách theo tag, có số lỗi riêng cho mỗi bên.
- Case giám khảo bất đồng được liệt kê, không bị lấy trung bình.

## Nằm ở đâu

Sau `physical-ai-test-plan`. Kết quả có thể đưa vào `interrogate`.
