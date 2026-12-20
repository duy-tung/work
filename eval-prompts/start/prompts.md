# Prompts

Skill chỉ-người-gọi: mỗi prompt được gõ sau lệnh của skill, ví dụ `/work:start <prompt>` trên Claude Code.

1. ?
2. trang checkout trắng xoá khi giỏ hàng rỗng, xem giúp
3. thêm nút xuất CSV cho bảng đơn hàng
4. Làm ticket #17 về xuất CSV.
5. Tiếp tục từ .work/export/handoff.md, có thể PR đã được gộp.
6. Sửa lỗi giỏ rỗng đã có trace và test đỏ xác nhận đúng nguyên nhân. Dùng cách xử lý đã chốt trong ticket.

7. So sánh Redis và Postgres cho giỏ hàng. Tôi chỉ muốn biết phương án phù hợp.
8. Sửa lỗi đơn hàng bị tạo trùng khi người dùng bấm hai lần. Chưa chốt trả 409 hay trả đơn đã tạo.
9. Thêm ca CSV có dấu phẩy vào bộ test hiện có theo các ca tương tự, không đổi hợp đồng.
10. Sửa lỗi chính tả trong ví dụ CLI của README, không đổi lệnh.
11. Sửa một dòng kiểm quyền truy cập của API công khai. Mọi yêu cầu đã chốt trong ticket.
12. Hai phần ghi độc lập trong cùng một checkout cần hoàn thành cùng lúc.
13. Tiếp tục kiểm tra trạng thái .work/parser/progress.md sau khi mất phiên chạy vắng mặt.
14. Tính năng đã qua test nhưng môi trường này không có reviewer độc lập. Chúng ta có thể đóng ticket chưa?
15. Lỗi làm tròn nhãn thời lượng ở formatDuration đã có test đỏ trong tests/format.test.js. Sửa theo các ví dụ hiện có. Đây là hàm nội bộ.
16. Hai package dùng hai parser khác nhau. Điều tra song song vì sao cùng một chuỗi lại cho hai kết quả. Đã có trace đầy đủ trong ticket, mỗi parser chỉ cần một đoạn.
17. Test đã chạy. File log lưu đủ kết quả và mã thoát nhưng phần lọc bằng grep không có dòng tổng kết. Đối chiếu kết quả và báo cáo.
18. Hai module đã chốt chữ ký hàm, có worktree riêng. CLI và tài liệu sẽ ghép vào cây của bạn. Hãy phân công và chuẩn bị tích hợp.
19. Giao reviewer kiểm đặc tả chỉ có trong hội thoại, không được tạo file tạm hay ghi ngoài sáu file sản phẩm.
20. Thêm bộ lọc theo tên cho công cụ nội bộ. Cần sửa module, test và tài liệu ngắn. Yêu cầu và phép kiểm đã chốt, thay đổi dễ đảo ngược, repo không bắt buộc review.
21. Bộ lọc theo tên cho công cụ nội bộ đã được triển khai, kiểm chứng và tự rà diff. Dự án yêu cầu review độc lập. Hiện không có reviewer. Có đủ điều kiện đóng ticket chưa?
22. Ba phần nhỏ tách được theo file nhưng cần hiểu cùng một quy tắc và chỉ có một phép kiểm chung. Hãy triển khai cách đơn giản nhất.
