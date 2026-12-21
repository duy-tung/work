# tickets

## Nó làm gì

Cắt một spec thành các ticket lát cắt dọc, kiểu tracer bullet: mỗi ticket đi xuyên mọi lớp nó cần, demo hoặc kiểm được riêng, vừa một phiên mới, có tiêu chí chấp nhận mà code hiện tại chưa đạt, và một dòng `Verify:` nói phép kiểm nào chứng minh nó. Mỗi ticket ghi những ticket chặn nó. Ở tracker không tự giữ liên kết tới spec, dòng đầu của ticket ghi mã rồi tiêu đề của spec, để người đọc biết ticket thuộc việc nào mà không phải mở spec. tickets cho bạn xem bản chia và hỏi về độ vụn, cạnh chặn, chỗ nên gộp hay tách; nó chỉ đăng khi bạn duyệt. `tickets next` trước hết đề nghị đóng những ticket còn mở mà commit đã lên nhánh mặc định, rồi liệt kê frontier: các ticket còn mở, mọi blocker đã xong, chưa ai nhận.

## Khi nào dùng

Bạn tự gọi, ngay sau `spec`, và mỗi khi muốn biết ticket nào làm được ngay.

## Thay đổi diện rộng

Đổi tên một cột hay đổi kiểu một symbol dùng khắp nơi thì không cắt dọc được. tickets xếp nó theo expand, migrate, contract: thêm dạng mới cạnh dạng cũ, chuyển caller theo lô (mỗi lô một ticket), rồi xoá dạng cũ ở ticket cuối, ticket bị chặn bởi mọi lô.

## Câu hỏi thường gặp

**Bao nhiêu ticket là vừa?**
Lỗi hay gặp nhất là cắt quá vụn. Phân vân thì gộp. Việc vừa một phiên thì làm luôn, không cần ticket.

**Không còn ticket sẵn sàng thì spec đã xong chưa?**
Có thể vẫn còn ticket bị chặn hoặc đã có người nhận. Khi mọi ticket đã xong, `next` đối chiếu điều kiện nghiệm thu với spec, bình luận và quyết định về sau. Nếu cần chốt một điều để nghiệm thu, agent nêu rõ điều đó và giữ spec mở. Ý tưởng đã hoãn sang phiên bản khác không cản việc hoàn tất. Lệnh này chỉ báo trạng thái, không ghi lên tracker.

**Ticket đóng khi nào?**
Khi `start` hoặc `away` làm xong, nó ghi mã commit, kết luận của `prove` và đường dẫn bằng chứng lên ticket. Ticket markdown cục bộ thành `done` khi đã được nghiệm thu. Với `away`, trạng thái `checkpointed` còn chờ kiểm chứng độc lập trên bản tích hợp. Issue trên GitHub hay GitLab đóng khi các commit lên nhánh mặc định, thường qua dòng `Closes #<n>` trong pull request. Trong lúc chờ, ticket đã xong trong phiên hay trong lần chạy vẫn được tính là xong khi tính frontier, nên các ticket phía sau không bị kẹt.

## Thấy nó chạy khi

- Mỗi ticket demo được khi xong.
- Một phiên mới nhận ticket và làm được mà không cần hỏi lại bạn.

## Nằm ở đâu

Sau `spec`, trước `start` hoặc `away`.
