# handoff

## Nó làm gì

Nén phiên hiện tại thành một tệp bàn giao: mục tiêu, trạng thái kèm con trỏ (branch, commit, ticket), quyết định và lý do (cả những cách đã thử và bỏ), câu hỏi còn mở, bước tiếp theo, và skill nên dùng. Tệp nằm ở `.work/<slug>/handoff.md`, thư mục đã được gitignore, và trỏ tới spec, ticket, commit thay vì chép lại. Khi người đọc tiếp theo ở máy khác hay là người khác, handoff hỏi bạn nên đặt tệp ở đâu: một bình luận trên ticket, một tài liệu chung.

Khi đã có hồ sơ nhiệm vụ, đọc `contract.md` và `progress.md` hoặc nhật ký cũ `decisions.tsv`. Tệp bàn giao trỏ tới bản gốc và ghi phần việc đang chạy, ngân sách còn lại, lý do dừng cùng thay đổi so với Git. Bàn giao không tự cấp quyền hay ngân sách mới.

Đầu tệp ghi ngày giờ và múi giờ. Khi đọc lại, dùng `git status` và `git rev-parse HEAD`, kiểm tra trạng thái PR và ticket liên quan rồi đối chiếu với bản bàn giao. Nêu rõ điều gì đã thay đổi hoặc chưa thể kiểm tra.

Khi rút gọn, giữ nguyên mã việc, SHA đã kiểm, trạng thái, điều kiện và mức chắc chắn của từng kết luận. Ghi rõ môi trường đã kiểm cùng đường dẫn bằng chứng đã lọc. Ví dụ, `T42` ở `abc123` mới đạt unit test trên Linux nên vẫn là `checkpointed`. Nếu yêu cầu gửi bình luận bị timeout, giữ khóa thao tác và biên nhận `planned`. Phiên sau phải đối chiếu kết quả trước khi cân nhắc gửi lại.

## Khi nào dùng

Bạn tự gọi, ở ranh giới pha, khi việc phải đi xa: sang harness khác, sang thư mục hay repo khác, sang người khác, hoặc khi tách một việc phụ mà không muốn làm lệch việc chính.

## Ranh giới pha

Mục Context trong AGENTS.md đặt thứ tự: tiếp tục, rồi clear, rồi handoff, rồi subagent, cuối cùng mới compact. handoff và compact đều thay phiên gốc bằng một bản tóm tắt có mất mát, nên chỉ dùng khi ở lại tốn hơn.

## Câu hỏi thường gặp

**Sao không compact luôn?**
compact giữ bạn ở cùng công cụ và thư mục. handoff tạo một tệp mang đi được. Không có gì phải đi xa thì không cần handoff.

## Thấy nó chạy khi

- Phiên mới không còn khẳng định sai về một quyết định chỉ vì bản tóm tắt đã lược mất lý do của nó.

## Nằm ở đâu

Ở ranh giới pha, cùng với mục Context trong AGENTS.md. `start` đọc tệp này khi bạn tiếp tục việc cũ.
