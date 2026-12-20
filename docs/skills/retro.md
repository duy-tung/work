# retro

## Nó làm gì

Đọc lại transcript của một phiên, không đọc bản tóm tắt, và với mỗi chỗ agent mất thời gian hay làm sai, đề xuất thay đổi rẻ nhất cho môi trường để loại cả lớp lỗi. Nó theo luật số 0: lỗi thấy lần đầu chỉ được ghi vào danh sách theo dõi `docs/agents/failures.md`. Lỗi đã có trong danh sách, và mọi luật trong bảng của AGENTS.md mà ô cưỡng chế còn trống, mới được đề xuất sửa.

Khi xem lại một lời dặn, agent chỉ ra kiểm tra nào đã thay thế nó. Với câu có vẻ thừa nhưng chưa có bằng chứng, agent đề nghị thử bỏ riêng câu ấy trên bản sao theo quy trình của `write-skill`. Bạn chọn thay đổi trước khi agent áp dụng.

## Khi nào dùng

Bạn tự gọi, sau một phiên tệ hoặc dài. Mặc định nó xem phiên hiện tại; muốn xem phiên khác thì chỉ cho nó.

## Thang sửa

Đi từ trên xuống, dừng ở nấc đầu tiên làm được:

1. Kiến trúc hay kiểu khiến code sai không viết ra được.
2. Một check tất định (lint, hook, CI) có thông báo lỗi chỉ cách sửa.
3. Một test ở seam đã thống nhất.
4. Một dòng trong CODING_STANDARDS.md, chỉ cho luật cần phán đoán.
5. Một con trỏ trong AGENTS.md, hoặc cho agent đọc thêm thông tin (log, quyền chỉ đọc vào một dịch vụ).
6. Sửa một skill.

retro liệt kê đề xuất trong một bảng, nặng nhất trước, rồi dừng. Nó không đổi gì cho tới khi bạn chọn. Khi bạn duyệt cách sửa lỗi lặp, agent giữ một ví dụ đã lọc và một ca hợp lệ dễ bị chặn nhầm. Ví dụ, sau timeout cần phân biệt chưa rõ kết quả với đã xác nhận chưa gửi và còn quyền thử lại. Dùng mô phỏng cho thao tác ghi ra ngoài. Kiểm tra phải bắt được lỗi cũ và cho cả hai ca đạt trên bản sửa.

## Câu hỏi thường gặp

**Sao không ghi luôn một dòng vào AGENTS.md cho nhanh?**
Một dòng nhắc nằm trong mọi phiên mà không cưỡng chế được gì. Một check chạy mỗi lần và tự nói cách sửa.

**Check mới bắn liên tục vào code tốt thì sao?**
Đó là ứng viên để xoá, không phải để thêm ngoại lệ.

## Thấy nó chạy khi

- Cột "Enforced by" trong AGENTS.md ngày càng ít ô trống.
- Không lỗi nào xuất hiện lần thứ ba.

## Nằm ở đâu

Sau mỗi phiên đáng nhìn lại. retro nạp `write-skill` cho mọi chữ nó đề xuất.
