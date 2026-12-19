# tdd

## Nó làm gì

Viết test cho từng hành vi và xác nhận nó đỏ đúng lý do trước khi sửa. Tái dùng biên kiểm thử công khai đã chứng minh cùng hành vi. Khi biên mới thay đổi độ bao phủ, thống nhất trước phần cần kiểm. Lấy giá trị kỳ vọng từ nguồn độc lập.

Gom các ca cùng kiểm một quy tắc vào một lượt đỏ và một lượt xanh. Ví dụ, ba dạng đầu vào sai của cùng bộ kiểm tra chạy chung. Tách hành vi khác sang vòng kế tiếp. Tận dụng kết quả và mã thoát đã lưu khi code, đầu vào và môi trường không đổi. Vẫn chạy kiểm độc lập khi được yêu cầu.

Một mock có thể khác hẳn dịch vụ thật dù test vẫn xanh. Để tránh lỗi này (mock drift), đối chiếu mã trả về, dữ liệu và tác dụng phụ với hợp đồng API, một phản hồi thật đã che thông tin nhạy cảm hoặc bài kiểm thử hợp đồng.

## Khi nào dùng

Agent tự dùng khi build hay sửa theo kiểu test trước, khi viết regression test, hoặc khi chọn chỗ đặt test. Flow sửa bug và flow tính năng của `start` đều nạp nó.

## Khi test không đáng viết

Nếu test duy nhất có thể viết cần harness lớn, mock giòn, trạng thái chỉ có ở production, hay hạ tầng end-to-end chậm, tdd dùng phép kiểm chạy được gần nhất (một script, một lệnh CLI, một lần lái app qua `verify-<app>`) và nói lý do. Không có test còn hơn một test tồi.

## Câu hỏi thường gặp

**Refactor nằm ở đâu?**
Sau vòng đỏ-xanh, tự rà diff, refactor nếu cần và chạy lại test bị ảnh hưởng.

**Khi nào cần thống nhất seam mới?**
Nếu biên hiện tại chưa bắt được hành vi cần kiểm, nêu biên mới sẽ bắt được gì và bỏ sót gì trước khi đổi.

## Thấy nó chạy khi

- Mỗi test được thấy đỏ trước khi xanh.
- Test vẫn qua sau một lần refactor giữ nguyên hành vi.

## Nằm ở đâu

Bên trong flow sửa bug và flow tính năng. Phần người dùng nhìn thấy thì `prove` kiểm trên app thật.
