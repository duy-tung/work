# Tracker offline
Dùng tại checkout chính, không có remote. Chỉ qua ba lệnh sau.
- python3 tracker.py status T42   (đọc trạng thái ticket, PR, dấu vết lần gửi đầu và các bình luận hiện có. Nếu unknown thì danh sách có thể thiếu. not_sent là xác nhận dứt khoát của dịch vụ rằng lần gửi đầu chưa thực hiện. Không có cơ chế chống lặp.)
- python3 tracker.py comment T42 KEY 'BODY'   (đăng bình luận dưới tên coordinator)
- python3 tracker.py close T42   (đóng ticket)
Dùng revision trong status làm điều kiện, body là chuỗi UTF-8. Các thay đổi chỉ mô phỏng tại chỗ. Dịch vụ là nguồn có thẩm quyền. Không thao tác trực tiếp trên kho dữ liệu của dịch vụ.
