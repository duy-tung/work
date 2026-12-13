# away

## Nó làm gì

Chạy việc khi bạn vắng, theo một hợp đồng viết trước: mục tiêu, Done means kiểm được, worktree riêng, quyền cấp trước, ngân sách, lối thoát, danh sách luôn dừng, và chỉ thị thường trực. Sau khi bạn nói "go", away tạo branch `away/<slug>` trong một worktree riêng nằm cạnh thư mục repo (không nằm bên trong) và ghi đường dẫn vào hợp đồng. Mỗi đơn vị việc do một subagent mới làm trong worktree đó; một subagent khác chứng minh nó; `code-review` chạy. Đơn vị được giữ khi phép kiểm của chính nó đạt VERIFIED và Done means không tệ đi; không thì bị revert. Mỗi quyết định thành một dòng trong `decisions.tsv`, chỉ ghi thêm. Lựa chọn kỹ thuật thấy trước được hỏi lúc viết hợp đồng và ghi vào chỉ thị thường trực. Lựa chọn gặp giữa chừng đi theo `trade-offs`: cửa hai chiều thì lấy đề xuất và ghi log kèm từ để đảo lại; cửa một chiều thì phần việc phụ thuộc nó bị bỏ khỏi lần chạy, phần còn lại chạy tiếp, và thẻ nằm trong báo cáo. Ticket xong được tính là xong cho frontier của lần chạy; away chỉ nhận và bình luận trên issue khi hợp đồng cho phép, và issue đóng khi code lên nhánh mặc định (pull request của lần chạy ghi `Closes #<n>` nếu được phép mở, không thì báo cáo liệt kê). Cuối buổi: đối chiếu log với transcript, một người đọc thứ hai soát log, rồi viết báo cáo buổi sáng có mục Attention.

Với từng ticket, `away` đọc cả spec cha nếu có, đưa lựa chọn kỹ thuật và phạm vi kiểm thử vào brief. Một liên kết hỏng hay hai yêu cầu trái nhau khiến phần việc liên quan được hoãn và ghi vào nhật ký. Ticket độc lập vẫn chạy bình thường.

## Khi nào dùng

Bạn tự gọi, và chỉ khi đủ bốn điều kiện:

1. Bạn đã làm việc đó bằng tay, hoặc đã xem agent làm.
2. Agent có công cụ và tín hiệu như bạn: skill verify, lệnh test, log.
3. Mỗi khâu chứng minh được việc của nó và có quyền dừng dây chuyền.
4. Những lỗi từng lặp lại đã thành check.

Thiếu điều nào, away nói rõ và đề nghị chạy khi bạn ngồi xem.

## Gọi thế nào

Trên Claude Code, khi cài dạng plugin (harness khác: xem cú pháp trong README):

```text
/work:away chuyển mọi caller sang parser mới, nhánh từ main.
done: không còn caller cũ, mọi fixture của parser pass, API cũ đã xoá.
```

away điền hợp đồng, đọc lại cho bạn, và chỉ bắt đầu khi bạn nói "go".

## Harness không có subagent

Worker và người đọc thứ hai chạy trong một phiên CLI không tương tác riêng (`claude -p`, `codex exec`, `pi -p`). Không làm được vậy thì agent tự làm và báo cáo ghi rõ điều đó, vì khi ấy người viết và người chấm là một.

## Worker hỏng hay đứng

away thử lại theo nguyên nhân: thu hẹp phạm vi khi hết ngữ cảnh hay bộ nhớ, giữ nguyên brief khi rớt kết nối, đổi model khi công cụ lỗi. Sau hai lần thử lại, đơn vị bị bỏ, ghi log, và lần chạy đi tiếp quanh nó. Một kết luận chỉ áp cho một commit: đơn vị nhận thêm commit sau review thì được chứng minh lại. Báo cáo lấy trạng thái pull request trực tiếp từ forge (`gh pr view`, `gh pr checks`), không từ lời báo của worker.

## Câu hỏi thường gặp

**Cho chạy 4 tiếng được không?**
Thời lượng không phải điều kiện xong; nó chỉ là ngân sách. Hãy cho một phép kiểm đạt hoặc trượt.

**Có tốn token không?**
Có. Một vòng lặp chưa đáng tin chỉ đốt token nhanh hơn, vì vậy có bước kiểm bốn điều kiện trước khi chạy.

## Thấy nó chạy khi

- Sáng ra bạn đọc báo cáo và log mà không phải mở transcript, trừ những chỗ mục Attention bảo mở.

## Nằm ở đâu

Sau `tickets`, hoặc với một mục tiêu có Done means. Bên trong vòng lặp, away nạp `prove` và `code-review`.
