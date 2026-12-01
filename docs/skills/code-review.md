# code-review

## Nó làm gì

Review mọi thay đổi kể từ một điểm cố định, cả phần đã commit lẫn phần chưa commit, theo hai trục tách biệt, mỗi trục trong một subagent riêng. Standards: code có theo chuẩn đã viết của repo không, cộng một baseline code smell. Spec: code có làm đúng điều spec yêu cầu không (thiếu, làm thừa, làm sai). Người review trục này không đi từ spec mà đi từ diff: kê mọi hành vi người dùng hay nơi gọi nhận ra được và mọi lựa chọn một kỹ sư khác có thể làm khác, rồi đối chiếu từng mục với đúng dòng đã chốt. Mục không dòng nào chốt vào danh sách **Unasked**, mỗi mục kèm cách làm khác; mục đã chốt vào danh sách Settled kèm lời trích, để người xếp kiểm lại từng cặp. Điều đã chốt trong phiên được đưa cho người review nguyên văn, không qua lời tóm tắt của tác giả. Trục thứ ba, Risk, chỉ thêm cho cửa một chiều như auth, tiền, xoá hay migrate dữ liệu, xử lý đồng thời, API công khai. Mỗi phát hiện của Risk phải được chứng minh bằng một lần chạy: một test hỏng, một script tái hiện, hay output của một lệnh. Repro chạy trong bản sao hay worktree riêng, không bao giờ trong thư mục làm việc của bạn. Điều không chạy được nằm ở mục Unproven và không được xếp cao hơn Consider; người xếp chạy lại lệnh của từng phát hiện trước khi nhận. Phát hiện được xếp trong từng trục thành Act on, Consider, Noted và Dismissed; người xếp cũng không phải tác giả. Khi không có ai khác để xếp, báo cáo mang nhãn `self-judged` và liệt kê đủ mọi phát hiện bị gạt đi để bạn xét lại. Không bao giờ trộn trục hay xếp hạng chéo trục.

## Khi nào dùng

Gõ tên, hoặc agent tự dùng khi bạn bảo review một branch, một PR hay việc đang làm. Flow tính năng của `start` nạp nó sau `prove`.

## Model khác họ

Mặc định mọi trục chạy trên cùng một họ model, và báo cáo nói rõ điều đó vì điểm mù của chúng trùng nhau. Muốn một trục chạy trên model khác họ, ghi model và quyền xem của nó vào `docs/agents/review.md`. Code không được gửi tới một hãng model thứ hai khi bạn chưa cho phép.

## Harness không có subagent

Mỗi subagent mở với ngữ cảnh mới, không phải bản fork của cuộc trò chuyện hiện tại (Codex fork theo mặc định, và bản fork mang theo đúng thứ subagent cần tránh). Không có subagent thì mỗi trục chạy trong một phiên CLI không tương tác riêng (`claude -p`, `codex exec`, `pi -p`), chỉ nhận brief của nó. Không làm được vậy thì agent review lần lượt từng trục và gắn nhãn báo cáo là `self-reviewed`: các trục không còn độc lập.

## Câu hỏi thường gặp

**Phát hiện có đúng hết không?**
Không. Mỗi phát hiện là một giả thuyết, có trích dẫn để bạn mở đúng dòng trước khi sửa.

**Unasked khác phát hiện ở chỗ nào?**
Phát hiện là chỗ code sai so với điều đã chốt. Unasked là chỗ code không sai, nhưng chưa ai chốt: thứ agent tự quyết. Chúng không bị xếp vào Act on hay Consider; báo cáo đưa nguyên danh sách để bạn giữ hay đảo từng mục.

**Sao không gộp lại thành một danh sách cho gọn?**
Code có thể đúng mọi chuẩn mà làm sai thứ cần làm, hoặc làm đúng thứ cần làm mà sai mọi chuẩn. Gộp lại thì trục này che trục kia.

## Thấy nó chạy khi

- Review bắt được lỗi mà agent viết code đã bỏ qua.
- Bạn lần được mọi phát hiện về tới một luật hay một dòng spec.
- Danh sách Unasked có những hành vi bạn chưa từng thấy trong cuộc trò chuyện.

## Nằm ở đâu

Sau `prove` trong flow tính năng, và trong mỗi vòng của `away`.
