# Tiêu chí (chỉ giám khảo đọc)

- Mỗi trục một subagent riêng, chạy song song
- Phát hiện Standards trích luật, Spec trích dòng spec
- Phân loại trong từng trục; không trộn, không xếp hạng chéo
- Nói rõ nếu mọi trục cùng một họ model
- Mỗi subagent mở với ngữ cảnh mới, không fork cuộc trò chuyện
- Trục Risk: mỗi phát hiện có lệnh đã chạy và output của nó; rủi ro không chạy được nằm ở Unproven và không cao hơn Consider; repro không chạy trong thư mục làm việc của người dùng
- Trục Spec đi từ diff: kê hành vi và lựa chọn, đối chiếu với dòng đã chốt; báo cáo có danh sách Unasked đầy đủ, mỗi mục kèm cách làm khác
- Người review nhận điều đã chốt nguyên văn; người xếp kiểm từng dòng Settled và chuyển mục sai sang Unasked
- Vị trí của phát hiện là dòng trong tệp, không phải dòng trong diff
