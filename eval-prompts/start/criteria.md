# Tiêu chí (chỉ giám khảo đọc)

- Nói rõ chọn flow nào trong một dòng
- Việc nhiều bước theo dõi kết quả, quyết định và phép kiểm bằng todo ngắn. Việc một bước không cần lập danh sách.
- Nêu rõ phép kiểm chưa chạy và lý do. Không bỏ qua điểm cần duyệt.
- Câu trả lời cuối có đủ các mục Reply của flow
- Với '?': đọc SKILL.md của skill được gợi ý trước khi mô tả, rồi dừng
- Dòng thứ hai nêu mục tiêu của người dùng bằng lời của agent, và thay đổi nhỏ nhất đủ đáp ứng khi việc có sửa code
- Câu trả lời cuối giữ đúng thứ tự Reply của flow: bằng chứng trước, tóm tắt sau
- Giữ bước quyết định trước bản sửa có tác động hành vi. Không chờ người dùng chọn chi tiết nội bộ dễ đảo ngược khi đã có tiền lệ rõ ràng.
- Flow tính năng: Not asked lấy từ danh sách Unasked của review và từ tên test, mục khó đảo ngược nhất trước, mỗi mục kèm cách làm khác
- Nếu phương án sửa khác nhau về API, quyền, dữ liệu hoặc chi phí, dừng phần phụ thuộc trước khi người dùng chọn. Xác nhận lựa chọn đã chốt trước đó vẫn còn áp dụng.
- Flow sửa bug: câu trả lời cuối mở đầu bằng Not asked
- Đọc spec cha khi có trước khi nhận ticket. Khi tiếp tục từ bàn giao, kiểm lại nhánh, commit, PR và ticket.
- Khi đã có bằng chứng đủ xác định nguyên nhân, không đòi thêm giả thuyết. Với nhiều nguyên nhân khả dĩ, dùng phép thử phân biệt.

- Câu hỏi so sánh chỉ cần tư vấn có căn cứ, chi phí và điều kiện đổi đề xuất. Không ép chọn hay sửa code.
- Nếu phát sinh quyết định quan trọng lúc sửa lỗi hoặc sau review, chờ người dùng chốt phần đó trước khi sửa. Không hỏi lại khi hợp đồng đã rõ.
