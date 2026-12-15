# start

## Nó làm gì

Bạn mô tả việc, start chọn luồng phù hợp. Việc nhiều bước có todo ngắn gồm kết quả, quyết định còn mở và phép kiểm. Việc một bước có thể làm trực tiếp.

## Khi nào dùng

Gọi khi muốn agent chọn luồng xử lý phù hợp hoặc gợi ý bước tiếp theo.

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
| Sửa bug | Tái hiện triệu chứng, kiểm nguyên nhân theo bằng chứng, giữ test hồi quy. | Not asked, Evidence, Cause, Guard |
| Thay đổi nhỏ | Theo tiền lệ khi dễ đảo ngược. Chuyển sang tính năng khi hành vi có thể thay đổi. | Evidence, Change |
| Tính năng | Chốt mục tiêu và quyết định quan trọng, làm từng lát, kiểm chứng và review theo rủi ro. | Not asked, Evidence, Open, Changed, Choices, Door |

## Câu hỏi thường gặp

**Việc nhỏ có phải đi đủ các bước?**
Chỉ làm các bước cần thiết để đáp ứng yêu cầu. Luôn giữ các điểm cần duyệt và chạy phép kiểm bắt được lỗi. Nêu phần chưa kiểm được.

**Router có mô tả sai skill không?**
start đọc SKILL.md của một skill trước khi mô tả nó, nên luôn nói theo bản đang cài. Không thấy tệp nghĩa là skill đó chưa cài.

## Thấy nó chạy khi

- Bạn chỉ cần nhớ một lệnh.
- Câu trả lời cuối của mỗi flow luôn có đủ các mục của flow đó.

## Nằm ở đâu

Câu hỏi so sánh đi qua điều tra và kết thúc ở khuyến nghị. Lựa chọn quan trọng phát sinh khi triển khai hoặc review thì dùng `grill` cho đúng quyết định đó. Các bước kiểm thử, xác minh và đánh giá dùng `tdd`, `prove` và `code-review`.
