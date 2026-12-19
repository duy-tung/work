# prove

## Nó làm gì

Chứng minh một thay đổi chạy đúng trên artifact thật trước khi nói "xong". Thang bằng chứng có năm nấc: tự nói, trỏ tới dòng code, đi từng bước chứng minh đường hỏng không xảy ra, chạy code thật, và tái hiện trên app đang chạy. Hành vi người dùng nhìn thấy cần nấc năm, qua skill `verify-<app>`; kiểm ở nấc thấp hơn thì kết luận là INCONCLUSIVE. Bằng chứng có cả trước và sau. Trạng thái "trước" lấy từ output đã lưu hoặc từ một worktree riêng, không bao giờ bằng cách checkout, stash hay reset cây làm việc của bạn.

## Khi nào dùng

Dùng khi bạn cần bằng chứng, còn nghi ngờ kết quả hoặc thay đổi ảnh hưởng người dùng hay có rủi ro cao. Tái dùng kết quả nếu cùng mục tiêu, đầu vào, môi trường và trạng thái cuối.

## Ai kiểm

Việc ít rủi ro có thể tự kiểm và ghi `self-checked`. Việc rủi ro cao, nghiệm thu lần chạy vắng mặt hoặc được yêu cầu kiểm độc lập cần một người khác thực sự chạy phép kiểm. Reviewer của việc thông thường có thể kiêm việc kiểm chứng nếu tự chạy trước khi xem kết quả của tác giả. Với rủi ro cao hoặc khi dự án yêu cầu, tách người kiểm chứng và người review. Nếu thiếu, ghi INCONCLUSIVE. Chỉ đọc lại báo cáo của tác giả chưa đủ.

## Câu trả lời trông thế nào

Bằng chứng đứng trước kết luận, và ai kiểm đứng trước điều họ kết luận:

```text
Before: <đầu ra đã lọc hoặc ảnh an toàn, kèm trạng thái trước>
After: <đầu ra đã lọc hoặc ảnh an toàn, kèm trạng thái sau>
Not checked: <điều chưa kiểm, và vì sao>
Verdict: independent, rung 5: VERIFIED
```

Chỉ báo VERIFIED khi đã chứng minh trên đúng sản phẩm. Phép kiểm trượt cho kết luận NOT VERIFIED. Khi còn thiếu bằng chứng hoặc thiếu người kiểm độc lập bắt buộc, ghi INCONCLUSIVE. Trước khi lưu hoặc gửi, che token, cookie, thông tin cá nhân và nội dung nhạy cảm, kể cả trong ảnh. Ghi commit và dấu vết thay đổi chưa commit. Kiểm lại phần bị ảnh hưởng nếu trạng thái thay đổi.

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

Cuối flow tính năng, cuối flow sửa bug khi bug hiện ra với người dùng, và khi `away` gặp phần rủi ro cao hoặc nghiệm thu phiên bản tích hợp. Dùng `verify-<app>` do `create-verify` tạo.
