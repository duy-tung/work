# start

## Nó làm gì

Lối vào duy nhất. Bạn mô tả việc, start chọn flow hợp, chép nguyên văn các bước của flow vào todo list rồi làm theo. Harness không có todo list thì các bước được viết thành checklist trong câu trả lời đầu tiên. Bước bị bỏ qua vẫn nằm trong danh sách với dòng `skip: <lý do>`, nên bạn luôn thấy cái gì đã bị bỏ và vì sao. Câu trả lời đầu nói flow được chọn, rồi nêu mục tiêu của bạn bằng lời của agent và thay đổi nhỏ nhất nó nghĩ là đủ, để bạn sửa ngay nếu nó hiểu sai; nó không chờ bạn xác nhận. `start ?` chỉ trả lời "giờ chạy gì tiếp" rồi dừng.

## Khi nào dùng

Bạn tự gọi. Dùng khi không nhớ nên chạy skill nào, hoặc muốn việc đi đúng các bước thay vì để agent tự ứng biến.

## Chọn flow thế nào

start xét tình huống trước, loại việc sau:

| Tình huống | start làm gì |
|---|---|
| Tiếp tục việc cũ | Đọc bàn giao và đối chiếu với trạng thái hiện tại của nhánh, commit, PR và ticket trước khi chọn flow. |
| Bạn sắp đi vắng | Bảo bạn chạy `away`. |
| Việc lớn hơn một phiên | Chạy grill, rồi bảo bạn chạy `spec` và `tickets`. |
| Một ticket trên tracker | Đọc ticket và spec cha nếu có trước khi nhận việc. Khi có mâu thuẫn, làm rõ trước khi sửa. Chọn flow phù hợp và cuối cùng ghi lên ticket mã commit, kết luận và đường dẫn bằng chứng (không đăng chính bằng chứng). Ticket markdown cục bộ thành `done` ngay. Issue trên GitHub hay GitLab đóng khi commit lên nhánh mặc định: start hỏi bạn có push và mở pull request kèm `Closes #<n>` không. Trong phiên, ticket đã xong được tính là xong khi tính frontier. |

Rồi tới bốn flow:

| Flow | Lập trường | Câu trả lời cuối có |
|---|---|---|
| Điều tra | Bạn sở hữu câu trả lời, không sửa code. | Evidence, Not checked, Answer |
| Sửa bug | Bạn sở hữu bản tái hiện. Chưa có một lệnh chạy ra đỏ trên đúng bug thì chưa đoán nguyên nhân. | Not asked, Evidence, Cause, Guard |
| Thay đổi nhỏ | Một sửa hiển nhiên, không có câu hỏi thiết kế. Có hai cách làm thì hỏi bạn qua `trade-offs` ở bước đầu; lựa chọn cần thẻ hay câu hỏi về hành vi thì chuyển sang flow tính năng. | Evidence, Change |
| Tính năng | Bạn sở hữu hành vi; đồng thuận hành vi và mọi lựa chọn kỹ thuật trước khi build. Mỗi lát xanh được commit, rồi mới review. | Not asked, Evidence, Open, Changed, Choices, Door |

## Câu hỏi thường gặp

**Việc nhỏ có phải đi đủ các bước?**
Không. Flow thay đổi nhỏ chỉ có ba bước. Khi có hai cách làm, nó hỏi bạn qua `trade-offs`; khi gặp lựa chọn cần thẻ hay câu hỏi về hành vi, nó chuyển sang flow tính năng.

**Router có mô tả sai skill không?**
start đọc SKILL.md của một skill trước khi mô tả nó, nên luôn nói theo bản đang cài. Không thấy tệp nghĩa là skill đó chưa cài.

## Thấy nó chạy khi

- Bạn chỉ cần nhớ một lệnh.
- Câu trả lời cuối của mỗi flow luôn có đủ các mục của flow đó.

## Nằm ở đâu

Cổng vào cho việc hằng ngày. Bên trong các flow, start nạp `grill`, `trade-offs`, `tdd`, `prove` và `code-review`.
