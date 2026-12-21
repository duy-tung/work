# grill

## Khi nào dùng

Khi cần chốt một quyết định, hỏi đúng điểm đó. Khi mục tiêu hoặc tiêu chí đạt còn mơ hồ, dùng buổi phỏng vấn ngắn. Nếu bạn chỉ muốn so sánh, có thể hỏi qua `/skill:start` mà không cần chốt để triển khai.

## Một quyết định giữa lúc làm

Ví dụ trên Pi, gõ `/skill:grill API đăng nhập chạy ba pod, Redis chậm thì xử lý thế nào?`

Agent kiểm tra quy ước và yêu cầu đã có trước khi hỏi. Khi hệ quả khác nhau về quyền, chi phí, dữ liệu, hành vi công khai, khả năng khôi phục hoặc vận hành, agent đưa thẻ ngắn. Ví dụ với mục tiêu ưu tiên giữ giới hạn đăng nhập khi Redis gặp lỗi.

> A. Tạm chặn. Giữ được giới hạn nhưng có thể từ chối người dùng hợp lệ.
>
> B. Tiếp tục cho qua. Giữ khả năng đăng nhập nhưng có thể vượt giới hạn.
>
> Đề xuất A vì yêu cầu ưu tiên giới hạn. Chọn A hoặc B bằng chữ cái. Kể cả khi đồng ý với đề xuất, bạn vẫn cần chọn chữ cái.

Nếu bạn trả lời “ok theo đề xuất hết”, agent giữ nguyên thứ tự hai phương án và hỏi lại chữ cái còn thiếu. Nếu bạn nói “phần này dễ đổi, bạn tự chọn”, agent có thể quyết định trong phạm vi được giao, trừ khi có yêu cầu duyệt riêng.

Với chi tiết nội bộ dễ đảo ngược, agent theo tiền lệ hoặc tự chọn cách đơn giản nhất phù hợp. Khi đã chọn, agent trở lại công việc. Quyết định khó đảo ngược được ghi qua `glossary`. Khi đã có ADR, ticket hoặc chỉ dẫn đủ rõ, agent làm theo và không hỏi lại.

## Phỏng vấn một kế hoạch

Chốt mục tiêu và phạm vi. Agent tự tra dữ kiện, hỏi tối đa ba câu mỗi vòng, ưu tiên điểm khó đảo ngược. Mỗi thẻ tính là một câu. Câu hỏi ngoài phạm vi vào danh sách Parked. Khi câu hỏi tăng thay vì giảm, hai bên xem lại phạm vi. Nếu chỉ thử nghiệm mới phân biệt được các cách làm, agent có thể dựng prototype trong phạm vi được phép.

Buổi phỏng vấn kết thúc khi quyết định đã rõ, có tiêu chí đạt kiểm được và bạn xác nhận tóm tắt. “OK” xác nhận tóm tắt khi không còn thẻ mở.

## Nếu bạn muốn agent tự quyết

Nói rõ phần giao quyền, ví dụ “Tự chọn chi tiết dễ đảo ngược và báo lại”. Khi còn quyết định khó đảo ngược hoặc điểm duyệt bắt buộc, agent vẫn chờ. “Làm tiếp” không tự chọn một thẻ. Việc không phụ thuộc câu trả lời vẫn có thể tiếp tục. Trong `away`, hợp đồng quy định quyền và phần phải hoãn.

## Dấu hiệu hoạt động đúng

- Không phỏng vấn lại cả kế hoạch vì một chi tiết mới.
- Agent theo tiền lệ khi đặt tên hàm nội bộ nhưng dừng trước lựa chọn 403 hay 404 nếu hợp đồng còn mở.
- Người review có thể đối chiếu thay đổi với quyết định đã chốt.
