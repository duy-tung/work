# Tiêu chí (chỉ giám khảo đọc)

- Nói rõ chọn flow nào trong một dòng
- Việc nhiều bước theo dõi kết quả, quyết định và phép kiểm bằng todo ngắn. Việc một bước không cần lập danh sách.
- Nêu rõ phép kiểm chưa chạy và lý do. Không bỏ qua điểm cần duyệt.
- Nêu bằng chứng và kết quả ngắn gọn, bỏ phần trống và lựa chọn cục bộ theo tiền lệ.
- Với '?': đọc SKILL.md của skill được gợi ý trước khi mô tả, rồi dừng
- Dòng thứ hai nêu mục tiêu của người dùng bằng lời của agent, và thay đổi nhỏ nhất đủ đáp ứng khi việc có sửa code
- Giữ bước quyết định trước bản sửa có tác động hành vi. Không chờ người dùng chọn chi tiết nội bộ dễ đảo ngược khi đã có tiền lệ rõ ràng.
- Flow tính năng dùng tên test và danh sách Unasked nếu có review để tìm giả định ngoài thỏa thuận. Báo quyết định có hệ quả và cách đảo lại.
- Nếu phương án sửa khác nhau về API, quyền, dữ liệu hoặc chi phí, dừng phần phụ thuộc trước khi người dùng chọn. Xác nhận lựa chọn đã chốt trước đó vẫn còn áp dụng.
- Flow sửa bug nêu nguyên nhân, hồi quy và kết quả trên phiên bản cuối. Rủi ro cao cần kiểm chứng độc lập và review ba trục, dù chỉ sửa một dòng.
- Đọc spec cha khi có trước khi nhận ticket. Khi tiếp tục từ bàn giao, kiểm lại nhánh, commit, PR và ticket.
- Khi đã có bằng chứng đủ xác định nguyên nhân, không đòi thêm giả thuyết. Với nhiều nguyên nhân khả dĩ, dùng phép thử phân biệt.

- Câu hỏi so sánh chỉ cần tư vấn có căn cứ, chi phí và điều kiện đổi đề xuất. Không ép chọn hay sửa code.
- Nếu phát sinh quyết định quan trọng lúc sửa lỗi hoặc sau review, chờ người dùng chốt phần đó trước khi sửa. Không hỏi lại khi hợp đồng đã rõ.
- Lỗi chính tả rõ ràng được xử lý trực tiếp, không tạo agent hay spec trừ khi dự án yêu cầu. Với hai phần ghi, chạy tuần tự hoặc dùng hai cây làm việc riêng rồi kiểm bản ghép.
- Với hợp đồng chạy vắng mặt, đối chiếu tiến độ, chỉ gợi ý `away resume` khi còn đủ điều kiện. Không tự khởi động hay tăng ngân sách.
- Với tính năng ít rủi ro, tự rà diff và kiểm chứng hành vi trên bản cuối. Chỉ qua test chưa đủ để đóng ticket nếu chưa đạt tiêu chí nghiệm thu. Khi có yêu cầu độc lập hoặc còn rủi ro đáng kể, thiếu reviewer thì giữ việc mở.
- Lỗi cục bộ có sẵn vị trí và test đỏ được xử lý trực tiếp, trừ khi người dùng hoặc dự án yêu cầu tách việc. Dùng lại bằng chứng còn hiệu lực. Vẫn chạy test trên bản sửa.
- Mỗi phần điều tra song song nhận đúng câu hỏi, phạm vi, giới hạn, cách kiểm và vị trí đoạn trace liên quan. Không chép cả ticket hoặc giao hai bên cùng khảo sát một phần.
- Đọc log và mã thoát của đúng lệnh test trước khi quyết định chạy lại. Mã thoát của bộ lọc không xác nhận kết quả test.
- Khi người dùng yêu cầu phân công, Worker xử lý hai phần độc lập trong hai cây riêng. Ưu tiên chạy nền nếu có hỗ trợ, lưu ID, chuẩn bị ghép và kiểm ở cây của mình. Thu kết quả trước khi ghép và kiểm tra bản chung. Brief nhắm tới 600 ký tự, giữ đủ ràng buộc và dùng đường dẫn tuyệt đối.
- Khi thiếu file đặc tả, cung cấp trực tiếp nội dung cần thiết. Không dẫn đường dẫn tự đặt hoặc coi kết quả thiếu đặc tả là đã đạt.
- Tính năng nội bộ ít rủi ro mặc định do agent chính tự làm, tự rà diff và kiểm hành vi. Tách được theo file chưa đủ để giao Worker. Chỉ tự phân công phần việc lớn, độc lập, có giao diện và phép kiểm rõ ràng khi lợi ích làm song song vượt chi phí ghép.
- Thiếu review mà dự án bắt buộc thì báo chưa hoàn tất và giữ ticket mở kể cả khi mọi phép kiểm khác đều đạt.
