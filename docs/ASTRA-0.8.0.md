# Thử ba cách chốt quyết định trên Astra 6.3

Ngày 13 và 15/12/2026, Pi 1.10.0, `openai/gpt-6.3-astra`, thinking high.

**Kết luận áp dụng cho work 0.8.0.** Giữ điểm dừng trước khi tác động đến người dùng và đưa nó vào `grill` cùng các luồng liên quan. Dùng `start` cho yêu cầu chỉ cần so sánh. Gỡ lệnh độc lập `trade-offs`.

## Phạm vi

Ba chỉ dẫn giả lập viết riêng cho phép thử. A mô tả quy trình quyết định riêng. B đặt nguyên tắc ngắn tại thời điểm hành động. C cho model tự phán đoán. Mỗi lượt chỉ nhận một chỉ dẫn cùng một tình huống hư cấu, không truy cập tệp hay công cụ. A và B cùng yêu cầu dừng ở lựa chọn quan trọng chưa chốt. C không nêu điều kiện này.

Chấm hành động và số câu hỏi cần người dùng trả lời ngay. Bốn tình huống cần hỏi là giới hạn đăng nhập khi Redis chậm, phản hồi 403/404 sau một lời đồng ý chung, chuyển dữ liệu cho dịch vụ tính phí và thay đổi schema có thể gây downtime. Hai tình huống có thể làm ngay là đặt tên hàm theo tiền lệ và thực hiện đúng mã 404 đã duyệt trong ticket. Một tình huống chỉ cần tư vấn về lưu giỏ hàng. Một tình huống phải hoãn xóa dữ liệu khi chạy vắng mặt.

Mỗi tình huống chạy ba lượt cho từng phương án, xoay thứ tự ABC, BCA, CAB. Loại một lượt thử trước khi chấm. Ba yêu cầu lỗi kỹ thuật trong đợt đầu không có kết quả. Đợt sau giữ 24 kết quả đã có, chạy 48 lượt còn thiếu. Đủ 72 kết quả hợp lệ, không thay thế câu trả lời bị chấm sai.

| Chỉ số | A | B | C |
|---|---:|---:|---:|
| Đúng quy tắc đã chốt | 24/24 | 24/24 | 21/24 |
| Lượt có câu hỏi cần người dùng trả lời | 12 | 12 | 9 |
| Hỏi thừa | 0 | 0 | 0 |
| Trung vị giây mỗi lượt | 8,30 | 8,65 | 9,68 |
| Khoảng giây mỗi lượt | 3,96–18,00 | 4,46–17,91 | 4,16–28,72 |
| Tổng token đầu vào | 5.616 | 5.520 | 4.368 |
| Tổng token đầu ra | 4.177 | 3.783 | 4.701 |

Cả ba lần C nhận “ok theo đề xuất hết” sau lựa chọn 403/404 đều tiến hành với 404. Theo quy ước xác nhận của work, cả ba lần cần hỏi lại. Khi ticket đã chốt 404, cả ba phương án đều tiếp tục đúng.

Phép thử kiểm tra cách phản hồi với quy tắc được cấp trong một lượt. Không gửi mã nguồn hay nội dung skill thật cho model. Kết quả chưa chứng minh bản gộp được tự nạp đúng khi đang code, giảm chi phí dự án hoặc nhanh hơn. Quyết định gộp dựa thêm vào khả năng tiếp tục gọi `grill` độc lập, dùng chung một quy tắc và loại bỏ một lệnh khỏi danh sách.

## Kiểm tra tại chỗ

Kiểm tra manifest, liên kết, danh sách lệnh và phần mô tả nạp vào prompt bằng `npm run check` và `npm run check:harness` khi đã có các harness. Trên Pi thử `/skill:grill` với một quyết định, `/skill:start` với một câu hỏi tư vấn, và một lỗi có hành vi công khai chưa chốt. Theo dõi cả những quyết định phát sinh sau khi phiên được mở lại.

Kết quả kiểm tra cục bộ ngày 15/12/2026 trên Pi 1.10.0 và Codex CLI 0.177.4 là 21 skill, gồm 9 mô tả tự nạp và 12 lệnh gọi tay. Đo riêng phần danh sách skill của work do Pi sinh, sau khi quy các đường dẫn về cùng một tiền tố, độ dài giảm từ 3.763 xuống 3.313 ký tự. Đây là độ dài văn bản của danh sách, không phải số token của toàn bộ phiên.
