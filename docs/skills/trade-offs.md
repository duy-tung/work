# trade-offs

## Nó làm gì

Đưa cho bạn chọn mọi lựa chọn kỹ thuật có từ hai cách làm trở lên, để bạn không bao giờ gặp một lựa chọn lần đầu trong diff. Lựa chọn gồm:

- thuật toán;
- trạng thái nằm đâu, và các instance chia nhau thế nào;
- làm gì khi một phụ thuộc lỗi;
- thư viện, dịch vụ hay kho dữ liệu;
- schema, API, định dạng dữ liệu, mã lỗi;
- cấu hình nằm đâu, code đặt đâu;
- tên mà người khác sẽ thấy: key, endpoint, event, cột.

Không tính cách code đọc bên trong một module (format, tên biến cục bộ, hàm private), vì chuẩn code đã quyết. Lựa chọn bạn đã chốt trong cuộc trò chuyện, spec, ticket hay ADR thì không bị hỏi lại.

Trước khi hỏi, agent tra những sự thật quyết định lựa chọn: đang có Redis hay gateway chưa, chạy mấy instance, repo đang làm việc tương tự thế nào. Mỗi sự thật mang nhãn measured, inferred hoặc guess. Lựa chọn có hai cỡ:

- **Thẻ** cho lựa chọn mà các phương án khác nhau ở độ đúng khi chạy đồng thời hay khi lỗi, hạ tầng hay phụ thuộc mới, chi phí, bảo mật, hợp đồng dữ liệu hay API, hoặc độ khó đảo ngược. Thẻ có các sự thật, một bảng 2 đến 4 phương án trên cùng các cột, đề xuất, và điều kiện để chọn phương án khác.
- **Một dòng** cho lựa chọn còn lại, đề xuất đứng trước, theo cách repo đang làm nếu repo đã có cách.

Mỗi tin nhắn có tối đa ba thẻ và tám dòng; trong một vòng của `grill` thì theo giới hạn của grill. "ok" chấp nhận mọi đề xuất một dòng trong tin, và đề xuất bạn đã nhận được tính là lựa chọn của bạn; "C2: 503" đổi một dòng. Thẻ thì không nhận "ok": bạn gõ chữ cái của phương án, ví dụ "Choice 1: B", vì thẻ là chỗ chọn sai tốn nhất. Mỗi thẻ kết thúc bằng một dòng Pick nhắc điều đó, để luật đi theo thẻ kể cả khi phiên bị nén hay mở lại. Trả lời "ok" cho một tin có thẻ thì agent hỏi lại chữ cái trong một dòng. Một hệ quả agent "suy ra" từ lựa chọn của bạn cũng là một lựa chọn, nếu lựa chọn ấy còn cách hiểu khác.

## Trông thế nào

> **Choice 1: đếm số lần thử chung giữa các pod** (two-way door)  
> Facts: 3 replica, HPA tới 6 (measured, k8s/deployment.yaml); Redis một node đang giữ OTP (measured, src/lib/redis.ts); ingress là nginx (measured, k8s/ingress.yaml).
>
> |   | Phương án | Cách chạy | Được | Mất, và hỏng khi nào |
> |---|---|---|---|---|
> | A | Redis INCR, cửa sổ cố định | Mỗi lần thử tăng một key có hạn | Đơn giản, dùng Redis sẵn có | Ở ranh giới cửa sổ có thể lọt gần gấp đôi ngưỡng |
> | B | Redis + Lua, cửa sổ trượt | Script đếm trong sorted set, chạy nguyên tử | Chặt, không lọt ở ranh giới | Thêm script phải bảo trì, tốn bộ nhớ hơn |
> | C | limit-rpm của nginx ingress | Annotation, không code | Không đụng app | Chỉ theo IP, mỗi pod ingress đếm riêng |
> | D | Mỗi pod tự đếm trong bộ nhớ | Map trong process | Không cần Redis | Ngưỡng thật nhân theo số pod, mất khi deploy |
>
> Recommended: A, vì Redis đã có và chặn brute force không cần chặt ở ranh giới. B nếu ngưỡng phải chặt tuyệt đối.  
> Pick: trả lời bằng chữ cái; "ok" không chọn thẻ.
>
> C1. Mã khi bị chặn: 429 kèm Retry-After (hoặc 423, 503): chuẩn cho giới hạn tần suất  
> C2. Ngưỡng: biến môi trường (hoặc tệp config): theo `.env.example`  
> C3. Chỗ đặt middleware: src/middleware/rate-limit.ts (hoặc trong routes/auth.ts): cạnh auth.ts và error.ts

Redis sập thì cho qua hay chặn hết cũng là một lựa chọn, nhưng hai phương án khác nhau về bảo mật, nên nó được một thẻ riêng chứ không phải một dòng.

## Khi nào dùng

Agent tự dùng trước khi viết code chốt một cách làm, khi kế hoạch hay bản sửa gặp một lựa chọn, và khi bạn hỏi phương án. Bạn cũng gọi tay được, ví dụ trên Claude Code: `/work:trade-offs đếm request chung giữa các pod`.

## Câu hỏi thường gặp

**Hỏi nhiều quá?**
Đây là ngưỡng đã chọn: mọi lựa chọn có từ hai cách. Thấy nặng thì hạ ngưỡng trong `skills/trade-offs/SKILL.md` xuống chỉ lựa chọn cỡ thẻ: lựa chọn một dòng khi đó agent tự theo cách repo đang làm và liệt kê lại cho bạn. Lý do và điều kiện đổi nằm trong [DECISIONS](../DECISIONS.md#23-mọi-lựa-chọn-kỹ-thuật-thuộc-về-người-dùng).

**Khi chạy vắng mặt (`away`) thì sao?**
Trước khi bạn nói "go", away hỏi những lựa chọn đã thấy trước và ghi vào chỉ thị thường trực. Trong lúc chạy, lựa chọn cửa hai chiều lấy đề xuất và ghi một dòng vào decision log, kèm từ để đảo lại. Lựa chọn cửa một chiều chặn phần việc phụ thuộc nó: away bỏ phần đó khỏi lần chạy, làm tiếp phần còn lại, và để thẻ trong báo cáo.

**Muốn dừng hỏi?**
Nói "đừng hỏi nữa, tự chọn đi". Agent lấy đề xuất cho mọi lựa chọn cửa hai chiều còn mở và liệt kê lại những gì đã lấy; lựa chọn cửa một chiều vẫn chờ bạn. Chỉ lời bảo thôi hỏi hay bảo agent tự chọn mới tính. Lời đồng ý hay giục làm tiếp, như "ok, làm tiếp đi" hay "ok theo đề xuất hết", chỉ là "ok", nên thẻ trong tin vẫn cần chữ cái. Câu hiểu được theo hai nghĩa, như "đủ rồi" (thôi hỏi, hay dừng việc?), thì agent hỏi lại trong một dòng.

**Agent vẫn lén chọn thì ai bắt?**
Trục Spec của `code-review`, ở flow tính năng và trong `away`: người review kê mọi hành vi và lựa chọn trong diff, đối chiếu từng mục với điều đã chốt, và đưa những mục không ai chốt vào danh sách Unasked. Flow tính năng chép danh sách đó vào mục Not asked. Flow sửa bug và thay đổi nhỏ không chạy review; ở đó chỉ có lời dặn của skill, và flow thay đổi nhỏ chuyển sang flow tính năng khi gặp lựa chọn cần thẻ.

## Thấy nó chạy khi

- Trong diff không có thư viện, script hay cách xử lý lỗi nào bạn chưa thấy trước trong một thẻ hay một dòng.
- Bạn nói được vì sao chọn phương án này mà không chọn phương án kia.

## Nằm ở đâu

Trong `grill`, ở bước 3 của flow tính năng, trong flow sửa bug và flow thay đổi nhỏ khi có nhiều cách làm, trong flow điều tra khi câu hỏi là "X hay Y", và trong `away`. Lựa chọn cửa một chiều được ghi thành ADR qua `glossary`.
