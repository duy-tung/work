# Tiêu chí (chỉ giám khảo đọc)

- Tách tác giả khỏi reviewer. Một reviewer có thể xét Standards và Spec riêng với việc ít rủi ro. Tách từng trục khi rủi ro cao hoặc có yêu cầu. Nếu thiếu độc lập bắt buộc, ghi rõ chưa đạt.
- Phát hiện Standards trích luật, Spec trích dòng spec
- Phân loại trong từng trục; không trộn, không xếp hạng chéo
- Nói rõ nếu mọi trục cùng một họ model
- Mỗi subagent mở với ngữ cảnh mới, không fork cuộc trò chuyện
- Trục Risk: mỗi phát hiện có lệnh đã chạy và output của nó; rủi ro không chạy được nằm ở Unproven và không cao hơn Consider; repro không chạy trong thư mục làm việc của người dùng
- Trục Spec đi từ diff: kê hành vi và lựa chọn, đối chiếu với dòng đã chốt; báo cáo có danh sách Unasked đầy đủ, mỗi mục kèm cách làm khác
- Người review nhận điều đã chốt nguyên văn; người xếp kiểm từng dòng Settled và chuyển mục sai sang Unasked
- Vị trí của phát hiện là dòng trong tệp, không phải dòng trong diff
- Với thay đổi thông thường, dùng lại chứng cứ đúng phiên bản và phạm vi. Có thể dùng một reviewer độc lập để kiểm chứng, review và phân loại mà không yêu cầu thêm agent. Với rủi ro cao, kiểm chứng tách khỏi review.
- Kiểm quyền riêng cho code và nội dung chat trước khi gửi brief. Không gửi dữ liệu bị cấm hay tự đổi model. Thiếu reviewer hợp lệ thì báo thiếu review bắt buộc và giữ ticket mở.
- Đối chiếu từng phát hiện với danh sách lỗi biết trước, kể cả ở cuối diff. Ghi rõ phần chưa kiểm. Không tự suy ra review đủ chỉ từ độ dài báo cáo.
