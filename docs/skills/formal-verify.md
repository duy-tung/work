# formal-verify

## Nó làm gì

Chọn lời hứa quan trọng nhất của code, ví dụ "một khoản thanh toán chỉ bị trừ tối đa một lần", và kiểm nó bằng công cụ hợp câu hỏi: model checker như TLA+ cho câu hỏi về thứ tự sự kiện; verifier chạy trên code (Kani, CBMC, Dafny) cho câu hỏi "đúng với mọi input"; property-based test khi ngôn ngữ chưa có verifier. Nó đề xuất thuộc tính, công cụ và lý do, rồi chỉ bắt tay khi bạn đồng ý, vì cài một bộ công cụ mới là quyết định của bạn. Kết quả là một project skill `formal-<area>` ghi phạm vi, giới hạn, lệnh chạy và sync commit.

Kiểm tra phải cho thấy nó bắt được một bản hỏng cố ý. Khi code hiện tại vi phạm thuộc tính, phát hiện được báo nguyên như vậy: thuộc tính không bao giờ bị nới yếu chỉ để được pass.

## Khi nào dùng

Bạn tự gọi, chỉ ở nơi lỗi đắt nhất mà test khó với tới nhất: xử lý đồng thời, retry, máy trạng thái, parser, code unsafe. Gọi với `refresh` khi code được phủ đã đổi.

## Sync commit

Commit mà tại đó mô hình được xác nhận còn khớp với code. Code đổi sau commit đó thì kiểm tra cần được nhìn lại. Một lần pass trên mô hình cũ là trường hợp nguy hiểm nhất, vì nó trông giống một bằng chứng.

## Câu hỏi thường gặp

**Có cần biết TLA+ không?**
Nên có một người hiểu công cụ. Skill viết thuộc tính và phản ví dụ bằng lời thường, nhưng đọc và giữ mô hình vẫn cần người biết nghề.

## Thấy nó chạy khi

- Kiểm tra bắt được một đột biến bạn cố tình cài vào.

## Nằm ở đâu

Phần nâng cao, tuỳ chọn. Dùng khi phần lõi của bộ đã chạy ổn.
