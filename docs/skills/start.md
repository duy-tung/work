# start

## Nó làm gì

Bạn mô tả việc, start chọn luồng phù hợp. Việc nhiều bước có todo ngắn gồm kết quả, quyết định còn mở và phép kiểm. Việc một bước có thể làm trực tiếp.

## Khi nào dùng

Gọi khi muốn agent chọn luồng xử lý phù hợp hoặc gợi ý bước tiếp theo.

## Chọn flow thế nào

start xét tình huống trước, loại việc sau:

| Tình huống | start làm gì |
|---|---|
| Tiếp tục việc cũ | Đọc bàn giao hoặc tiến độ, đối chiếu với nhánh, commit, worktree, phép kiểm, PR và ticket. Với hợp đồng chạy vắng mặt, kiểm tra ngân sách và gợi ý `away resume <slug>` nếu còn đủ điều kiện. Chỉ lệnh của bạn mới tiếp tục lần chạy. |
| Bạn sắp đi vắng | Bảo bạn chạy `away`. |
| Việc lớn hơn một phiên | Dùng lại kế hoạch hiện có. Nếu còn thiếu thì chốt phần chưa rõ và gợi ý `spec`, `tickets`. |
| Một ticket trên tracker | Đọc ticket và spec cha nếu có trước khi nhận việc. Khi có mâu thuẫn, làm rõ trước khi sửa. Chọn flow phù hợp và cuối cùng ghi lên ticket mã commit, kết luận và đường dẫn bằng chứng (không đăng chính bằng chứng). Ticket markdown cục bộ thành `done` khi đã qua các phép kiểm và review bắt buộc. Issue trên GitHub hay GitLab đóng khi commit lên nhánh mặc định: start hỏi bạn có push và mở pull request kèm `Closes #<n>` không. Trong phiên, ticket đã xong được tính là xong khi tính frontier. |

Rồi tới bốn flow:

| Flow | Lập trường | Câu trả lời cuối có |
|---|---|---|
| Điều tra | Bạn sở hữu câu trả lời, không sửa code. | Evidence, Not checked, Answer |
| Sửa bug | Tái hiện triệu chứng, kiểm nguyên nhân theo bằng chứng, giữ test hồi quy. | Bằng chứng, nguyên nhân và test hồi quy |
| Thay đổi nhỏ | Theo tiền lệ khi dễ đảo ngược. Chuyển sang tính năng khi hành vi có thể thay đổi. | Evidence, Change |
| Tính năng | Chốt mục tiêu và quyết định quan trọng, làm từng lát, kiểm chứng và review theo rủi ro. | Bằng chứng, kết luận, thay đổi và điểm còn mở nếu có |

## Khi còn thẻ lựa chọn

Agent có thể tái hiện lỗi và kiểm tra nguyên nhân trong lúc chờ. Nếu hai cách sửa có hệ quả khác nhau, agent chốt lựa chọn trước khi ghi hành vi mong đợi vào test hoặc sửa mã liên quan. Khi mở lại phiên, agent đối chiếu câu trả lời với đúng thẻ đã gửi. Nếu ticket đã duyệt 404, agent áp dụng 404 mà không hỏi lại.

## Ai làm và kiểm tra

Mặc định agent chính tự triển khai và kiểm tra, kể cả khi tính năng chạm nhiều file. Tôn trọng phân công cụ thể. Chỉ giao điều tra riêng khi còn câu hỏi lớn. Chỉ tách phần triển khai lớn, độc lập và có giao diện cùng phép kiểm rõ ràng khi làm song song tiết kiệm đủ thời gian bàn giao và ghép. Mỗi worktree chỉ có một người ghi. Nếu có thể chuẩn bị tích hợp trong lúc chờ, dùng worker nền. Thu kết quả theo ID, ghép lần lượt rồi kiểm bản chung.

Mỗi brief nhắm tới khoảng 600 ký tự. Nêu kết quả cần đạt, phạm vi, ràng buộc, ngân sách còn lại và phép kiểm. Chỉ rõ đường dẫn tuyệt đối đến worktree, tài liệu và bằng chứng cần thiết. Viết dài hơn nếu cần để giữ đủ quyền, điều cấm và tiêu chí nghiệm thu. Nếu trạng thái, đầu vào và môi trường vẫn khớp, dùng lại kết quả đã kiểm. Vẫn đọc phần cần sửa và chạy các phép kiểm độc lập bắt buộc. Chạy trực tiếp test ngắn. Với log dài, giữ mã thoát và đầu ra gốc trước khi lọc.

Lỗi thông thường cần tái hiện và test hồi quy. Tính năng ít rủi ro vẫn phải kiểm chứng hành vi trên bản cuối. Agent chính tự rà diff. Dùng reviewer độc lập khi còn rủi ro đáng kể hoặc khi người dùng hay dự án yêu cầu. Thiếu review bắt buộc thì giữ việc mở. Nếu có rủi ro cao như auth, thanh toán, migration, concurrency hay API công khai, tách ba trục review và kiểm chứng độc lập, kể cả khi chỉ sửa một dòng. Tôn trọng các yêu cầu xác minh bổ sung của dự án.

## Câu hỏi thường gặp

**Việc nhỏ có phải đi đủ các bước?**
Chỉ làm các bước cần thiết để đáp ứng yêu cầu. Luôn giữ các điểm cần duyệt và chạy phép kiểm bắt được lỗi. Nêu phần chưa kiểm được.

**Router có mô tả sai skill không?**
start đọc SKILL.md của một skill trước khi mô tả nó, nên luôn nói theo bản đang cài. Không thấy tệp nghĩa là skill đó chưa cài.

## Thấy nó chạy khi

- Bạn chỉ cần nhớ một lệnh.
- Báo cáo ghi lựa chọn có hệ quả hoặc điểm chưa kiểm. Chi tiết nội bộ theo tiền lệ và mục trống được bỏ qua.

## Nằm ở đâu

Câu hỏi so sánh đi qua điều tra và kết thúc ở khuyến nghị. Lựa chọn quan trọng phát sinh khi triển khai hoặc review thì dùng `grill` cho đúng quyết định đó. Các bước kiểm thử, xác minh và đánh giá dùng `tdd`, `prove` và `code-review`.
