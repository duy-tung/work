# glossary

## Nó làm gì

Giữ ngôn ngữ chung của dự án trong GLOSSARY.md (mỗi thuật ngữ một hai câu nói nó là gì, kèm những từ nên tránh) và các quyết định khó đảo ngược trong `docs/adr/`. Định nghĩa nào nhắc tới một thuật ngữ khác thì in đậm thuật ngữ đó, và câu văn nói rõ hai thứ quan hệ thế nào. Glossary không chứa chi tiết cài đặt. ADR chỉ được viết khi đủ ba điều: khó đảo ngược, sẽ gây ngạc nhiên nếu thiếu ngữ cảnh, và là một đánh đổi thật. Ở repo chưa có hai thứ này, glossary hỏi bạn một lần trước khi tạo.

## Khi nào dùng

Agent tự dùng khi một thuật ngữ được đặt ra, đổi tên, bị tranh cãi hay bị dùng lỏng, và khi một quyết định khó đảo ngược vừa chốt. `grill` nạp nó khi từ ngữ chốt trong buổi hỏi. Việc đọc glossary trước khi đặt tên thì không cần skill này: đó là thói quen chung, đã ghi trong AGENTS.md.

## Câu hỏi thường gặp

**Glossary phình to?**
Triệu chứng chi tiết cài đặt đã lọt vào. Cắt từng mục về câu "nó là gì".

**Việc chỉ một ngày có cần glossary?**
Không. Glossary và ADR được tạo khi có thuật ngữ hay quyết định đầu tiên, không tạo trước.

## Thấy nó chạy khi

- Glossary đổi từng từ ngay trong buổi grill.
- Agent hỏi lại khi bạn dùng một từ lệch với định nghĩa.
- Tên trong code khớp với từ trong glossary.

## Nằm ở đâu

Đi cùng `grill`. `tdd`, `spec` và `tickets` dùng từ trong glossary.
