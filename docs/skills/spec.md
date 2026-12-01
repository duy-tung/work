# spec

## Nó làm gì

Gom những gì cuộc trò chuyện đã chốt thành một spec: vấn đề, giải pháp, user story, quyết định (không kèm đường dẫn tệp; mỗi lựa chọn kỹ thuật một dòng, ghi phương án đã chọn và phương án bị loại), cách test, Done means, ngoài phạm vi, và câu hỏi còn mở. Nó không phỏng vấn thêm: chỗ chưa chốt được ghi vào mục câu hỏi mở, và câu hỏi duy nhất nó được hỏi là xác nhận các seam test. Nó cho bạn xem spec trước, và chỉ đăng lên tracker khi bạn đồng ý, vì một spec trên tracker công khai có thể lộ điều cuộc trò chuyện nên giữ riêng.

## Khi nào dùng

Bạn tự gọi, sau khi đã grill, khi việc không vừa một phiên.

## Done means

Mục quan trọng nhất của spec. Mỗi dòng là một phép kiểm đạt hoặc trượt mà chạy được: một lệnh, một lần lái app qua `verify-<app>`, một số đo kèm ngưỡng. "Làm cho nhanh hơn" không phải Done means; "p95 dưới 200 ms trên bộ dữ liệu mẫu" thì phải.

## Câu hỏi thường gặp

**Việc nhỏ có cần spec không?**
Không. Việc vừa một phiên đi thẳng từ grill sang flow tính năng của `start`.

**Chưa chạy setup thì spec đăng vào đâu?**
Vào `.scratch/<feature>/spec.md`, theo bố cục markdown cục bộ, và spec nói rõ điều đó.

## Thấy nó chạy khi

- Một phiên mới bắt đầu từ spec mà không cần ai kể lại cuộc trò chuyện.

## Nằm ở đâu

`grill` → `spec` → `tickets` → từng ticket qua `start`, hoặc cả loạt qua `away`.
