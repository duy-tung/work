# grill

## Nó làm gì

Phỏng vấn bạn theo từng vòng ngắn tới khi hai bên hiểu như nhau.

- **Vòng đầu chốt hàng rào**: mục tiêu trong một câu, cái gì trong phạm vi, cái gì ngoài.
- **Mỗi vòng tối đa ba câu**, kể cả vòng đầu, câu khó đảo ngược nhất trước, rồi chờ bạn trả lời. Câu nào cũng có đề xuất, và "yes" là đồng ý, trừ thẻ phương án: thẻ cần bạn gõ chữ cái. Một sự thật chỉ bạn biết cũng tính là một câu, trừ khi có giá trị mặc định an toàn.
- **Ngoài hàng rào thì không hỏi**: mỗi điều một dòng trong danh sách Parked có đánh số.
- **Lựa chọn kỹ thuật cũng là quyết định của bạn**, kể cả khi agent chắc chắn về câu trả lời: grill nạp `trade-offs`. Lựa chọn cần thẻ là một trong ba câu của vòng; lựa chọn một dòng không được hỏi trong vòng.
- **Bản tóm tắt cuối** gom các quyết định, các lựa chọn một dòng và những sự thật agent tạm giả định (mỗi mục một đề xuất), Done means và danh sách Parked, để bạn duyệt một lần bằng "ok".

Agent tra các dữ kiện có thể kiểm được và đợi kết quả trước vòng hỏi tiếp theo. Nếu một nguồn bị thiếu có thể làm thay đổi kế hoạch hoặc tiêu chí đạt, agent chỉ rõ điểm bị chặn trước khi chốt. Câu nào nói chuyện không ra (trông thế nào, chạy ra sao) thì agent làm một prototype dùng một lần. grill xong khi mọi quyết định trong hàng rào đã được trả lời hoặc nằm trong bản tóm tắt cuối, Done means kiểm được, và bạn trả lời "ok".

## Khi nào dùng

Gõ tên skill, hoặc agent tự dùng khi việc còn mù mờ. Flow tính năng của `start` gọi nó ở bước đầu.

## Câu hỏi thường gặp

**Vòng sau hỏi lan ra ngoài phạm vi?**
Điều ngoài hàng rào chỉ được ghi một dòng trong Parked. Muốn bàn thì kéo nó vào ("kéo P2 vào"), hàng rào rộng ra.

**Muốn dừng hỏi?**
Nói "đừng hỏi nữa"; "làm tiếp đi" không tính là dừng hỏi, và với một câu hai nghĩa như "đủ rồi" thì agent hỏi lại bạn muốn thôi hỏi hay dừng việc. grill viết ngay bản tóm tắt cuối với mọi thứ còn mở, mỗi thứ kèm đề xuất; chúng thành kế hoạch trừ khi bạn phản đối. Riêng cửa một chiều vẫn cần bạn trả lời.

**Phạm vi cứ phình ra?**
Khi số quyết định còn mở trong hàng rào tăng thay vì giảm qua mỗi vòng, grill dừng lại hỏi bạn mở rộng hàng rào hay tách việc.

**Muốn hỏi từng câu một?**
Cứ nói. Thứ tự vẫn là câu khó đảo ngược nhất trước.

## Thấy nó chạy khi

- Vòng sau ít câu hơn vòng trước.
- Không câu nào nằm ngoài phạm vi bạn đã chốt ở vòng đầu.
- Bạn bất đồng với ít nhất một đề xuất.
- Cuối buổi bạn bảo vệ được từng lựa chọn trước một người không có mặt.

## Nằm ở đâu

Đầu flow tính năng. Lựa chọn kỹ thuật đi qua `trade-offs`; khi thuật ngữ chốt, grill nạp `glossary`. Việc lớn thì sau grill là `spec`.
