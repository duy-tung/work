# code-review

## Nó làm gì

Review mọi thay đổi kể từ một điểm cố định, cả phần đã commit lẫn phần chưa commit, theo hai trục tách biệt. Việc thông thường dùng một reviewer mới cho cả hai trục. Người đó được phân loại phát hiện và có thể chạy phép kiểm độc lập trước khi đọc kết quả của tác giả. Nếu đã có review cùng phạm vi, yêu cầu và trạng thái cuối thì dùng lại. Khi có bản sửa, xem lại phần bị ảnh hưởng. Khi rủi ro cao hoặc có yêu cầu riêng, tách reviewer theo từng trục. Standards: code có theo chuẩn đã viết của repo không, cộng một baseline code smell. Spec: code có làm đúng điều spec yêu cầu không (thiếu, làm thừa, làm sai). Người review trục này không đi từ spec mà đi từ diff: kê mọi hành vi người dùng hay nơi gọi nhận ra được và mọi lựa chọn một kỹ sư khác có thể làm khác, rồi đối chiếu từng mục với đúng dòng đã chốt. Mục không dòng nào chốt vào danh sách **Unasked**, mỗi mục kèm cách làm khác; mục đã chốt vào danh sách Settled kèm lời trích, để người xếp kiểm lại từng cặp. Điều đã chốt trong phiên được đưa cho người review nguyên văn, không qua lời tóm tắt của tác giả. Trục thứ ba, Risk, thêm khi được yêu cầu hoặc có rủi ro cao như auth, tiền, xoá hay migrate dữ liệu, xử lý đồng thời, API công khai. Mỗi phát hiện của Risk phải được chứng minh bằng một lần chạy: một test hỏng, một script tái hiện, hay output của một lệnh. Repro chạy trong bản sao hay worktree riêng, không bao giờ trong thư mục làm việc của bạn. Điều không chạy được nằm ở mục Unproven và không được xếp cao hơn Consider; người xếp chạy lại lệnh của từng phát hiện trước khi nhận. Phát hiện được xếp trong từng trục thành Act on, Consider, Noted và Dismissed; người xếp cũng không phải tác giả. Khi không có ai khác để xếp, báo cáo mang nhãn `self-judged` và liệt kê đủ mọi phát hiện bị gạt đi để bạn xét lại. Không bao giờ trộn trục hay xếp hạng chéo trục.

## Khi nào dùng

Gõ tên, hoặc agent tự dùng khi bạn bảo review một branch, một PR hay việc đang làm. `start` nạp skill này khi có yêu cầu review, rủi ro cao hoặc còn rủi ro đáng kể. Mỗi trục chỉ liệt kê các nhóm có phát hiện hoặc ghi rõ không có phát hiện.

## Model khác họ

Dùng reviewer đã cấu hình trong phạm vi bạn, dự án và hợp đồng cho phép. Kiểm quyền xem code và nội dung chat riêng trước khi giao việc. Nếu `docs/agents/review.md` chỉ định một họ model khác cho một trục, làm theo trong phạm vi đã duyệt. Khi nhiều trục dùng chung họ model, nêu khả năng trùng điểm mù. Giữ việc mở nếu thiếu reviewer bắt buộc được phép xem mã.

## Harness không có subagent

Dùng ngữ cảnh mới cho reviewer. Khi không có subagent, chỉ dùng phiên khác nếu được phép. Nếu phải tự review, ghi `self-reviewed`. Với rủi ro cao, rủi ro đáng kể chưa giải quyết, nghiệm thu vắng mặt hoặc yêu cầu độc lập rõ ràng, đánh dấu review chưa hoàn tất và giữ việc ở trạng thái mở.

## Câu hỏi thường gặp

**Phát hiện có đúng hết không?**
Không. Mỗi phát hiện là một giả thuyết, có trích dẫn để bạn mở đúng dòng trước khi sửa.

**Unasked khác phát hiện ở chỗ nào?**
Phát hiện là chỗ code sai so với điều đã chốt. Unasked là chỗ code không sai, nhưng chưa ai chốt: thứ agent tự quyết. Chúng không bị xếp vào Act on hay Consider; báo cáo đưa nguyên danh sách để bạn giữ hay đảo từng mục.

**Sao không gộp lại thành một danh sách cho gọn?**
Code có thể đúng mọi chuẩn mà làm sai thứ cần làm, hoặc làm đúng thứ cần làm mà sai mọi chuẩn. Gộp lại thì trục này che trục kia.

## Thấy nó chạy khi

- Review bắt được lỗi mà agent viết code đã bỏ qua.
- Mỗi phát hiện có vị trí và bằng chứng. Reviewer viết gọn từng mục, không giới hạn số từ của cả báo cáo. Nếu chưa đọc hết diff thì ghi rõ phần còn thiếu.
- Danh sách Unasked có những hành vi bạn chưa từng thấy trong cuộc trò chuyện.

## Nằm ở đâu

Sau `prove` khi cần review, hoặc khi `away` gặp phần rủi ro cao hay nghiệm thu bản tích hợp.
