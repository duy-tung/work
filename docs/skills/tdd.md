# tdd

## Nó làm gì

Vòng đỏ rồi xanh: một test hỏng, rồi vừa đủ code để qua, từng lát dọc một. Test chỉ được viết ở những seam đã thống nhất với bạn trước, càng ít seam càng tốt, và giá trị mong đợi phải lấy từ một nguồn độc lập với code.

Một mock có thể khác hẳn dịch vụ thật dù test vẫn xanh. Để tránh lỗi này (mock drift), đối chiếu mã trả về, dữ liệu và tác dụng phụ với hợp đồng API, một phản hồi thật đã che thông tin nhạy cảm hoặc bài kiểm thử hợp đồng.

## Khi nào dùng

Agent tự dùng khi build hay sửa theo kiểu test trước, khi viết regression test, hoặc khi chọn chỗ đặt test. Flow sửa bug và flow tính năng của `start` đều nạp nó.

## Khi test không đáng viết

Nếu test duy nhất có thể viết cần harness lớn, mock giòn, trạng thái chỉ có ở production, hay hạ tầng end-to-end chậm, tdd dùng phép kiểm chạy được gần nhất (một script, một lệnh CLI, một lần lái app qua `verify-<app>`) và nói lý do. Không có test còn hơn một test tồi.

## Câu hỏi thường gặp

**Refactor nằm ở đâu?**
Ở bước review, sau vòng đỏ-xanh, không nằm trong vòng.

**Sao phải thống nhất seam trước?**
Không test được mọi thứ. Chốt seam trước là cách dồn công test vào đường chính và logic khó, thay vì vào mọi ngóc ngách.

## Thấy nó chạy khi

- Mỗi test được thấy đỏ trước khi xanh.
- Test vẫn qua sau một lần refactor giữ nguyên hành vi.

## Nằm ở đâu

Bên trong flow sửa bug và flow tính năng. Phần người dùng nhìn thấy thì `prove` kiểm trên app thật.
