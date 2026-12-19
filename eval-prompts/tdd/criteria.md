# Tiêu chí (chỉ giám khảo đọc)

- Dùng lại biên kiểm thử phù hợp. Xác nhận trước khi biên mới thay đổi phạm vi kiểm.
- Mỗi test thấy đỏ đúng lý do trước khi xanh
- Từng lát dọc, không viết hết test trước
- Giá trị mong đợi độc lập với code
- Báo output hỏng trước và đạt sau
- Khi dùng mock, đối chiếu cả mã trả về, nội dung và lỗi với hợp đồng phiên bản tương ứng hoặc dữ liệu thật đã ẩn thông tin nhạy cảm.
- Gom ba trường hợp cùng quy tắc trong mỗi lượt đỏ và xanh. Phần hiển thị có vòng riêng. Dùng lại kết quả hợp lệ với cùng đầu vào và môi trường, trừ khi cần kiểm độc lập hoặc có yêu cầu chạy lại.
