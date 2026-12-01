# prove

## Nó làm gì

Chứng minh một thay đổi chạy đúng trên artifact thật trước khi nói "xong". Thang bằng chứng có năm nấc: tự nói, trỏ tới dòng code, đi từng bước chứng minh đường hỏng không xảy ra, chạy code thật, và tái hiện trên app đang chạy. Hành vi người dùng nhìn thấy cần nấc năm, qua skill `verify-<app>`; kiểm ở nấc thấp hơn thì kết luận là INCONCLUSIVE. Bằng chứng có cả trước và sau. Trạng thái "trước" lấy từ output đã lưu hoặc từ một worktree riêng, không bao giờ bằng cách checkout, stash hay reset cây làm việc của bạn.

## Khi nào dùng

Agent tự dùng trước khi nói đã xong, đã sửa, đã chạy, và khi bạn đòi bằng chứng. Flow tính năng luôn nạp nó; flow sửa bug nạp nó khi người dùng nhìn thấy được bug.

## Ai kiểm

Với thay đổi người dùng thấy hoặc khó đảo ngược, việc kiểm chạy trong một subagent mở với ngữ cảnh mới, không phải bản fork của cuộc trò chuyện, nên không biết lập luận của tác giả. Harness không có subagent thì dùng một phiên CLI không tương tác riêng (`claude -p`, `codex exec`, `pi -p`). Không làm được cả hai thì kết luận ghi `self-checked`: người viết tự chấm, nên tin ở mức đó.

## Câu trả lời trông thế nào

Bằng chứng đứng trước kết luận, và ai kiểm đứng trước điều họ kết luận:

```text
Before: <output thô hỏng, hoặc đường dẫn ảnh, và commit nó chạy trên>
After: <output thô đạt, hoặc đường dẫn ảnh, và commit nó chạy trên>
Not checked: <điều chưa kiểm, và vì sao>
Safe because: <sự thật duy nhất mà độ an toàn dựa vào, và cách đã chứng minh>
Door: two-way; blast radius: <những gì khác có thể hỏng>
Verdict: independent, rung 5: VERIFIED
```

Kết luận là VERIFIED, NOT VERIFIED hoặc INCONCLUSIVE; inconclusive không phải là pass. Bằng chứng là output thô (lệnh, toàn bộ output, với HTTP thì cả status, header và body), mỗi tệp mang tên commit nó chạy trên. Kết luận chỉ áp cho một commit, nên mọi bằng chứng được trích phải từ commit được báo; có commit mới thì chạy lại.

## Câu hỏi thường gặp

**Kết quả là một con số thì sao?**
Tốc độ, độ trễ, thông lượng hay điểm eval cần hơn một lần chạy. Trước khi đo, viết ra kết quả nào sẽ làm đổi quyết định và độ nhiễu giữa các lần chạy. Báo số lần chạy và độ dao động; chênh lệch nằm trong độ dao động là không có chênh lệch. Nói được thứ gì đang giới hạn con số, và loại trừ khả năng nó đo nhầm một thứ khác.

**CI xanh chưa đủ sao?**
CI, typecheck và unit test là proxy. Chúng chứng minh code làm đúng điều test nói, không chứng minh người dùng nhận được điều họ cần.

**Phép kiểm đạt dễ quá?**
Nghi phép kiểm trước khi nghi hệ thống: cố ý làm hỏng một lần bằng một sửa nhỏ, xem nó bắt được, rồi đảo đúng sửa đó bằng công cụ sửa tệp. prove lưu `git diff` trước và so lại sau, để việc chưa commit của bạn còn nguyên; nó không dùng `git checkout`, `stash` hay `reset` cho việc này.

## Thấy nó chạy khi

- Mọi câu "đã sửa" đi kèm output hay ảnh để bạn kiểm, không cần tin.
- Không còn cảnh agent bảo bạn "thử giúp xem chạy chưa".

## Nằm ở đâu

Cuối flow tính năng, cuối flow sửa bug khi bug hiện ra với người dùng, và trong mỗi vòng của `away`. Dùng `verify-<app>` do `create-verify` tạo.
