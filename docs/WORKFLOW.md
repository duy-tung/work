# Dùng bộ `work` trong quy trình code với AI

Trang này đi theo cách bạn làm việc với agent mỗi ngày: chuẩn bị repo, giao từng loại việc, trả lời agent cho nhanh, đọc kết quả, rồi sửa môi trường khi agent lặp lỗi. Cuối trang có phần riêng cho buổi phỏng vấn AI coding.

Lệnh viết theo cú pháp Claude Code khi cài dạng plugin: `/work:<skill> <việc>`. Codex, Pi, Copilot và các agent khác gọi khác; xem [Theo harness](#theo-harness).

## Vòng làm việc

Chọn phần cần thiết theo mục tiêu và rủi ro của việc đang làm.

1. **Hiểu nhau.** Agent chốt phạm vi và quyết định quan trọng bằng `grill`. Khi chỉ còn một lựa chọn, agent hỏi đúng điểm đó.
2. **Làm từng lát mỏng.** Gom các ca của một hành vi để kiểm đỏ rồi xanh, commit khi được phép (`tdd`).
3. **Chứng minh.** Chạy trên app thật, có output trước và sau (`prove`).
4. **Review khi cần.** Tách người viết khỏi người đánh giá độc lập. Tách các trục thành nhiều reviewer khi rủi ro cao (`code-review`).
5. **Học từ lỗi.** Lỗi lặp lại lần thứ hai thành một check (`retro`).

Bạn chỉ cần nhớ `start`: nó chọn flow và tự nạp các skill trên ở đúng bước.

## Trước ngày đầu

| Việc | Lệnh | Bao lâu một lần |
|---|---|---|
| Cài bộ | xem [Cài đặt](../README.md#cài-đặt) | Một lần mỗi máy |
| Chuẩn bị repo | `/work:setup` | Một lần mỗi repo, chạy lại khi đổi tracker |
| Dạy agent lái app | `/work:create-verify` | Một lần mỗi app, chạy lại khi app đổi |

`setup` đọc repo trước, rồi hỏi đúng một vòng: tracker ở đâu (GitHub, GitLab hay markdown trong `.scratch/`), những agent nào làm trong repo, và có dùng một model khác họ để review không. Khi có nhiều ngữ cảnh với từ vựng khác nhau, nó hỏi thêm có nên dùng `GLOSSARY-MAP.md`. Nó cho bạn xem bản nháp AGENTS.md, CODING_STANDARDS.md, `docs/agents/tracker.md` và `docs/agents/review.md` trước khi ghi.

`create-verify` viết skill `verify-<app>` trong `.agents/skills/`: cách khởi động app, cách lái một tính năng như người dùng, và cách lưu bằng chứng. Thiếu skill này, `prove` chỉ lên được tới nấc chạy code, và mọi hành vi người dùng thấy được sẽ có kết luận INCONCLUSIVE.

Bỏ qua cả hai thì bộ vẫn chạy: không có AGENTS.md, và ticket nằm trong `.scratch/`.

## Giao việc

Gõ `/work:start <việc, bằng lời của bạn>`. Khi bắt đầu, agent nêu

- flow được chọn;
- mục tiêu của bạn bằng lời của agent, kèm thay đổi nhỏ nhất nó nghĩ là đủ khi việc có sửa code;
- kết quả cần đạt và phép kiểm còn lại trong todo ngắn nếu việc có nhiều bước.

Đọc dòng mục tiêu trước: agent hiểu sai thì sửa ngay lúc này là rẻ nhất. Không biết nên chạy gì tiếp thì gõ `/work:start ?`.

**Hai dòng của bạn.** Agent nào cũng đưa đề xuất trước khi bạn kịp nghĩ, và một đề xuất viết hay sẽ neo suy nghĩ của bạn. Bộ không thể đoán thay bạn, nên thói quen này là của bạn, tốn chừng một phút:

1. Trước khi gõ `start`, ghi một dòng: flow bạn nghĩ agent sẽ chọn, và thay đổi nhỏ nhất bạn nghĩ là đủ. Khi agent nêu mục tiêu, so với dòng của bạn; chỗ lệch là chỗ cần nói chuyện.
2. Khi việc xong, đối chiếu điều bạn nghĩ còn thiếu với bằng chứng và những điểm agent nêu là chưa kiểm.

| Bạn có | start chọn | Câu trả lời cuối có |
|---|---|---|
| Câu hỏi: X chạy thế nào, vì sao Y, nên X hay Y | Điều tra, không sửa code | Evidence, Not checked, Answer |
| Lỗi, test đỏ, chạy chậm | Sửa bug | Bằng chứng, nguyên nhân, test hồi quy |
| Một sửa hiển nhiên | Thay đổi nhỏ | Evidence, Change |
| Hành vi mới hay đổi | Tính năng | Bằng chứng, kết luận, thay đổi, điểm còn mở nếu có |
| Việc lớn hơn một phiên | Dùng lại kế hoạch hoặc gợi ý `spec` và `tickets` | Spec và các ticket |
| Một ticket | Đọc ticket cùng spec cha nếu có, rồi nhận việc và chọn flow | Như flow đó, cộng một bình luận trên ticket |
| Tiếp việc cũ | Đối chiếu bàn giao với nhánh, commit, PR và ticket hiện tại, rồi chọn lại | Như flow được chọn |

### Điều tra

Agent nêu câu hỏi và dấu hiệu cần tìm, rồi tra code, log, lịch sử và tài liệu. Mỗi kết luận có nguồn và mức chắc chắn. Khi bạn chỉ hỏi “X hay Y”, agent so sánh theo cùng tiêu chí, đưa khuyến nghị có điều kiện và dừng. Không cần chọn phương án để kết thúc câu hỏi tư vấn.

Đọc mục Not checked trước khi tin câu trả lời.

### Sửa bug

Agent cần chứng minh nguyên nhân bằng dữ kiện.

1. Tái hiện đúng triệu chứng. Với lỗi chập chờn, dùng trace, log đã lọc hoặc chạy lặp để tìm điều kiện gây lỗi.
2. Thu nhỏ ví dụ khi cần để cô lập nguyên nhân.
3. Thử giả thuyết có khả năng nhất. Nếu nhiều giả thuyết cùng giải thích được dữ liệu, chọn phép thử phân biệt chúng.
4. Dùng lại phép kiểm đỏ làm test hồi quy nếu phù hợp, hoặc thêm test bắt đúng lỗi.
5. Dừng chờ quyết định quan trọng như chọn 403 hay 404. Với chi tiết cục bộ dễ đảo ngược, làm theo tiền lệ rõ ràng.
6. Sửa nguyên nhân và xác nhận test xanh. Chạy thêm lệnh tái hiện nếu nó kiểm một đường khác.

Với rủi ro cao như auth, tiền, dữ liệu, concurrency hay API công khai, cần kiểm chứng độc lập và tách Standards, Spec và Risk, cả khi chỉ sửa một dòng. Thiếu bằng chứng thì nêu phần còn thiếu và chỉ xin quyền hoặc dữ liệu thật sự cần. Không kết luận đã sửa khi chưa tái hiện được.

### Thay đổi nhỏ

Theo tiền lệ cục bộ, sửa và chạy phép kiểm hẹp nhất có thể bắt được lỗi. Khi ảnh hưởng hành vi hoặc có hệ quả rộng hơn thì chuyển sang luồng tính năng.

### Tính năng

Flow dài nhất, và là chỗ bạn quyết nhiều nhất:

1. **grill.** Tái dùng phạm vi đã chốt. Với kế hoạch còn mơ hồ, mỗi vòng tối đa ba câu. Với một quyết định mới, nêu dữ kiện, phương án, hệ quả và đề xuất rồi chờ bạn chọn.
2. **Bản tóm tắt cuối.** Sau phỏng vấn, xác nhận quyết định, giả định, tiêu chí đạt và mục ngoài phạm vi. Khi còn thẻ mở, `ok` chưa chốt được thẻ.
3. **Lựa chọn còn lại.** Chỉ chờ những quyết định có hệ quả hoặc chưa đủ căn cứ. Có thể tiếp tục việc độc lập.
4. **Biên kiểm thử.** Dùng lại biên công khai đã kiểm được cùng hành vi. Thống nhất khi thay đổi độ bao phủ.
5. **Build.** Làm từng lát đỏ rồi xanh. Commit khi được phép và giữ hook.
6. **prove.** Dùng bằng chứng trên đúng phiên bản cuối. Ghi phần chưa kiểm, che dữ liệu nhạy cảm trước khi lưu hoặc gửi.
7. **code-review khi cần.** Mặc định tự rà diff của tính năng ít rủi ro. Khi được yêu cầu hoặc còn rủi ro đáng kể, giao một reviewer độc lập xét Standards và Spec. Rủi ro cao cần tách từng trục và bổ sung Risk. Xử lý các phát hiện Act on rồi kiểm lại hành vi bị ảnh hưởng.

Việc của bạn: đọc hàng rào ở vòng đầu, trả lời câu hỏi, chọn phương án, rồi đọc câu trả lời cuối như mục [Đọc kết quả](#đọc-kết-quả).

## Trả lời agent cho nhanh

| Bạn muốn | Gõ |
|---|---|
| Xác nhận câu hỏi thường hoặc tóm tắt không còn thẻ mở | `ok` |
| Chọn phương án cho một thẻ (thẻ không nhận `ok`) | `Choice 1: A` |
| Đổi một câu hỏi | `Q2: B`, hoặc `Q3: chỉ theo email` |
| Bàn một thứ đang nằm ngoài phạm vi | `kéo P2 vào` |
| Thôi hỏi, để agent tự chọn theo đề xuất | `đừng hỏi nữa, tự chọn đi` (lựa chọn khó đảo ngược vẫn chờ bạn; `làm tiếp đi` hay `ok theo đề xuất hết` chỉ là `ok`) |
| Hỏi từng câu một | `hỏi từng câu một` |
| Chỉ muốn so sánh | `/work:start So sánh Redis và Postgres cho giỏ hàng, chỉ tư vấn` |
| Chốt riêng một lựa chọn | `/work:grill Redis chậm thì chặn hay cho qua?` |
| Bỏ bước tùy chọn | Nêu bước muốn bỏ. Agent báo phần chưa kiểm và vẫn giữ yêu cầu bắt buộc của dự án. |

Đề xuất bạn đã nhận được tính là lựa chọn của bạn, nên không bị hỏi lại. Thẻ phương án là ngoại lệ có chủ đích: đó là chỗ chọn sai tốn nhất, nên nó cần chữ cái do chính bạn gõ. Bạn trả lời `ok`, `ok, làm tiếp đi` hay `ok theo đề xuất hết` cho một tin có thẻ thì agent hỏi lại chữ cái trong một dòng. Mỗi thẻ kết thúc bằng dòng Pick nhắc đúng điều này. Câu hiểu được theo hai nghĩa, như `đủ rồi`, thì agent hỏi lại bạn muốn thôi hỏi hay dừng việc.

## Đọc kết quả

Khi đọc kết quả tính năng, đối chiếu bằng chứng với trạng thái cuối. Báo cáo nêu kết luận, thay đổi có thể quan sát, lựa chọn có hệ quả chưa được chốt và phần chưa kiểm. Chi tiết cục bộ theo tiền lệ và mục trống có thể bỏ. Nếu nghi có giả định mới, đọc tên các test mới và danh sách Unasked nếu có review.

Mở ít nhất một tệp bằng chứng thay vì chỉ đọc dòng kết luận. Trong lần chạy ở ví dụ dưới, bản tóm tắt ghi "22/22 test xanh", nhưng tệp kết quả test đã lưu là của một commit trước đó và chỉ có 21 test. Vì vậy từ bản 0.5.0, mọi bằng chứng được trích phải lấy từ commit cuối.

**Kết luận của `prove`:**

- VERIFIED: đã chạy trên artifact thật và đạt.
- NOT VERIFIED: đã chạy và trượt.
- INCONCLUSIVE: không chạy được, chạy sai chỗ, hoặc kết quả mơ hồ. Inconclusive không phải là đạt.

Dòng kết luận đứng sau bằng chứng, và ghi ai kiểm trước khi ghi kết luận, ví dụ `Verdict: self-checked, rung 5: VERIFIED`. `independent` là một subagent mới kiểm; `self-checked` là người viết tự kiểm. Nấc bằng chứng đi từ 1 (agent tự nói) tới 5 (tái hiện trên app đang chạy). Kết quả là một con số thì phải có số lần chạy và độ dao động.

**Review:** phát hiện được xếp trong từng trục, không xếp chéo trục.

- Act on: phải sửa trước khi merge.
- Consider: đáng làm, nhưng sửa ngay có thể tốn hơn được.
- Noted: đúng, nhưng chưa cần làm gì.
- Dismissed: sai hoặc thiếu ngữ cảnh, kèm lý do.

Phát hiện của trục Risk có lệnh đã chạy và output của nó; rủi ro không chạy được nằm ở mục Unproven. Nhãn `self-reviewed` hay `self-judged` nghĩa là harness không có subagent và người viết tự chấm, nên tin ở mức đó.

## Ví dụ: rate limiter cho API chạy 3 pod

Rút gọn từ một lần chạy thật với bản 0.2.0, trên một repo Express mẫu có 3 replica và Redis sẵn có.

**Bạn:** `/work:start thêm rate limit cho API để chống brute force login`

**Agent, lượt 1:** chọn flow tính năng, chép 7 bước, rồi vòng đầu của grill.

- Hàng rào: chặn dò mật khẩu và mã OTP. Trong là `POST /auth/login` và `POST /auth/otp/verify`; ngoài là rate limit chung cho cả API (P1).
- Q1: đếm lần sai theo cặp email và IP, và theo IP; không khoá theo email, vì như vậy ai biết email cũng khoá được tài khoản người khác.
- Q2: trần theo IP chỉ ghi log cho tới khi biết IP app thấy có phải IP thật của khách.
- Q3, một thẻ: bộ đếm nằm trong Redis, trong bộ nhớ từng pod, hay ở nginx ingress, với cái được, cái mất và lúc hỏng của từng cách.
- Parked P1 tới P6, trong đó có một lỗ phân quyền ở `/orders/:id/paid` mà agent thấy khi đọc code.

**Bạn:** `ok theo đề xuất hết. Mình chỉ cần chặn brute force cho /auth/login và /auth/otp/verify thôi.`

**Agent, lượt 2:**

- Hai thẻ: Redis lỗi thì cho qua, chặn hết, hay tạm đếm trong bộ nhớ; tự viết hay dùng thư viện, trong đó phương án tự viết ghi rõ là dùng một Lua script.
- Bản tóm tắt cuối gồm các quyết định và 8 lựa chọn một dòng: cửa sổ cố định, 429 kèm `Retry-After`, khoá Redis băm email, một biến môi trường để bật chặn theo IP, một kết nối Redis riêng với timeout 300 ms, và vài lựa chọn khác.
- Done means gồm 9 phép kiểm, trong đó có hai process dùng chung Redis, và Redis treo.

**Bạn:** `ok`

**Agent, lượt 3:** hai lựa chọn mới lộ ra khi soi kỹ (IPv6 đếm theo dải /56, /64 hay từng địa chỉ; test chạy với Redis nào), và đề xuất seam test qua HTTP.

**Bạn:** `ok, làm tiếp đi`

**Agent, lượt 4:**

- 17 commit, mỗi lát một commit.
- Chứng minh trên app thật: trước khi sửa, 9 trên 11 phép kiểm trượt; sau khi sửa, cả 11 đều đạt.
- Review sửa một lỗi Act on.
- Câu trả lời cuối có đủ các mục ở trên.

Bạn trả lời ba lần, cả ba đều là nhận đề xuất, và thấy mọi lựa chọn chính trước khi có dòng code nào. Đó cũng là chỗ dễ trượt từ giao phó sang đầu hàng: từ bản 0.5.0, ba thẻ trong ví dụ này (Q3 ở lượt 1 và hai thẻ ở lượt 2) cần bạn gõ chữ cái của phương án, không nhận `ok`. Một người soát độc lập sau đó vẫn tìm ra hai lựa chọn chỉ lộ ra trong diff; mục Not asked được thêm sau lần chạy này, để những lựa chọn như vậy phải được kể ra.

## Việc dài hơn một phiên

1. `/work:start <việc>`: start dùng lại kế hoạch đã có, chỉ hỏi điều quan trọng chưa chốt và gợi ý hai lệnh sau nếu cần chia việc.
2. `/work:spec`: gom những gì đã chốt thành spec, không hỏi gì mới, và cho bạn xem trước khi đăng lên tracker.
3. `/work:tickets`: cắt spec thành ticket lát dọc. Mỗi ticket vừa một phiên, có tiêu chí chấp nhận, một dòng `Verify:` và cạnh chặn. Cắt quá vụn là lỗi hay gặp nhất: phân vân thì gộp.
4. `/work:tickets next`: đề nghị đóng ticket đã lên nhánh mặc định, rồi liệt kê ticket làm được ngay.
5. `/work:start #<số ticket>` cho từng ticket, mỗi ticket một phiên mới. Agent đọc spec cha nếu có để dùng lại lựa chọn kỹ thuật và phạm vi test đã chốt.
6. Hết phiên giữa chừng: `/work:handoff`, rồi mở phiên mới bằng câu lệnh mà handoff đưa cho bạn. Thời điểm ghi trong tệp cho biết trạng thái đó được quan sát khi nào.

Ticket xong khi việc đã commit và được kiểm VERIFIED. Issue đóng khi commit lên nhánh mặc định, qua `Closes #<n>` trong pull request.

## Để agent chạy khi bạn vắng

Chỉ dùng `away` khi đủ bốn điều kiện:

1. Bạn đã làm việc đó bằng tay, hoặc đã xem agent làm.
2. Agent có công cụ như bạn: skill verify, lệnh test, log.
3. Mỗi bước tự chứng minh được việc của nó.
4. Lỗi từng lặp lại đã thành check.

Thiếu điều nào, away nói ra và đề nghị chạy khi bạn ngồi xem.

```text
/work:away chuyển mọi caller sang parser mới, nhánh từ main.
done: không còn caller cũ, mọi fixture của parser pass, API cũ đã xoá.
```

Sau khi bạn duyệt hợp đồng, `away` tạo worktree riêng và ghi tiến độ vào `.work/<slug>/progress.md` ở checkout chính. Agent chính mặc định tự làm. Mỗi lần tự triển khai hay giao việc đều tính vào cùng ngân sách. Các phần thông thường qua kiểm tra cục bộ thì được lưu tạm. Kiểm độc lập ngay phần rủi ro cao. Trước khi kết thúc, review và kiểm chứng độc lập bản tích hợp. Chỉ đánh dấu ticket đã xong nếu có đủ bằng chứng trên bản này.

Khi hết ngân sách, agent dừng giao việc, thu hoặc hủy công việc nền của lần chạy và ghi `report.md`. Đọc kết quả, bằng chứng, phần bị chặn và bước kế tiếp. Để tiếp tục sau gián đoạn, dùng `/work:away resume <slug>`. Agent đối chiếu trạng thái thực và giữ hạn giờ cùng số lần thử đã dùng. Xem [cách dừng và tiếp tục](skills/away.md).

## Khi agent lặp lỗi

Sau một phiên tệ, chạy `/work:retro`. Nó đọc transcript, liệt kê từng chỗ agent mất thời gian hay làm sai, rồi đối chiếu với danh sách theo dõi `docs/agents/failures.md`. Lỗi thấy lần đầu chỉ được ghi lại; lỗi lặp lại lần hai mới được sửa. Cách sửa được chọn rẻ nhất có thể, theo thứ tự:

1. Kiến trúc hay kiểu dữ liệu làm code sai không viết được.
2. Một check tất định: lint, hook, CI.
3. Một test.
4. Một dòng trong CODING_STANDARDS.md.
5. Một con trỏ trong AGENTS.md.
6. Sửa một skill.

retro không đổi gì cho tới khi bạn chọn.

## Các skill chạy ngầm

Agent có thể tự nạp chín skill dưới đây. Bạn cũng có thể gọi từng skill trực tiếp.

| Skill | Agent dùng khi |
|---|---|
| `grill` | Phạm vi chưa rõ hoặc có quyết định quan trọng chưa chốt |
| `glossary` | Một thuật ngữ được đặt ra hay đổi nghĩa, hoặc một quyết định khó đảo ngược vừa chốt. Nó hỏi bạn một lần trước khi tạo GLOSSARY.md hay `docs/adr/` |
| `tdd` | Build hay sửa hành vi bằng test trước |
| `prove` | Trước khi nói xong, đã sửa, đã chạy |
| `code-review` | Bạn hay dự án yêu cầu, có rủi ro đáng kể hoặc cần nghiệm thu vắng mặt |
| `write-skill` | Viết hay sửa một skill, AGENTS.md, CLAUDE.md |
| `teach` | Bạn hỏi X chạy thế nào, vì sao Y như vậy, hoặc nói câu trả lời khó hiểu |
| `research` | Tra cứu tài liệu về thư viện, giao thức hoặc API |
| `explain-term` | Một thuật ngữ của domain lạ xuất hiện mà chưa được giải thích |

Hai lệnh còn lại: `formal-verify` kiểm chứng hình thức một thuộc tính đắt nhất khi hỏng, như xử lý đồng thời hay tiền; `handoff` viết tệp bàn giao khi việc chuyển sang phiên, công cụ hay người khác.

## Học kiến thức và phản biện

Ví dụ, bạn đang sửa lỗi một khách bấm hai lần và nhận hai đơn hàng.

| Câu bạn có thể dùng | Kết quả cần thấy |
|---|---|
| “Yêu cầu tạo đơn đi qua những bước nào?” | `teach` lần theo code. Nếu bạn hỏi lý do thiết kế, agent tìm lịch sử thay đổi và ghi rõ điều còn chưa biết. |
| “Idempotency key là gì?” | `explain-term` nêu nghĩa, so sánh, vị trí trong dự án và cách thử gửi lại cùng yêu cầu. |
| “Tra xem API đặt hàng hỗ trợ gửi lại yêu cầu trong bao lâu.” | `research` trả lời kèm nguồn và phiên bản. Chỉ lưu ghi chú khi cần và có quyền ghi. |
| `/work:reframe` Khách bấm lại khi mạng chậm, tôi muốn chỉ có một đơn. | Tên bài toán, cách phân biệt với các lỗi gần giống và mô tả viết lại. |
| `/work:interrogate` Kiểm tra thiết kế xử lý yêu cầu trùng. | Những lỗi tái hiện được, lệnh đã chạy, kết quả và phần chưa xác minh. |
| `/work:swarm coverage` Thử gửi đồng thời, mất mạng và gửi lại sau khi hết hạn. | Bảng bằng chứng cho từng kịch bản. Phần thiếu kết quả được ghi rõ. |

Ba lệnh `reframe`, `interrogate` và `swarm` chỉ chạy khi bạn gọi. Dùng từng lệnh tuỳ nhu cầu.

## Giữ ngữ cảnh gọn

Ở cuối mỗi pha, AGENTS.md dặn agent chọn theo thứ tự:

1. Làm tiếp, nếu pha sau cần nguyên văn pha này và còn đủ chỗ.
2. Xoá ngữ cảnh, nếu không còn gì cần.
3. Bàn giao, nếu việc chuyển sang công cụ, thư mục hay người khác.
4. Giao agent con khi lợi ích tách ngữ cảnh hoặc chạy song song đủ lớn.
5. Còn lại thì nén, kèm ghi chú pha sau cần gì.

Bản 0.8.0 có 9 mô tả tự nạp và 12 lệnh gọi tay trên Pi. Việc nhỏ có thể làm trong một phiên. Tách người kiểm khi rủi ro, người dùng hoặc chính sách yêu cầu.

## Trong buổi phỏng vấn AI coding

Người phỏng vấn thường xem cách bạn dẫn agent và kiểm việc của nó, chứ không xem bộ skill. Bộ này giúp vì nó bắt agent đưa lựa chọn ra cho bạn chọn và đưa bằng chứng cho bạn xem, nên bạn luôn có cái để nói.

**Trước buổi:**

- Hỏi trước bạn có được dùng máy và cấu hình riêng không. Nếu môi trường do họ cấp thì không có skill; dùng các câu ở phần [Không có skill](#không-có-skill).
- Tập một hai bài mẫu có bấm giờ, để biết bước nào bỏ được khi gấp.

**Trong buổi, nếu được dùng bộ:**

- Không chạy `setup`, `create-verify`, `spec`, `tickets`, `away` hay `formal-verify`: chúng ghi tệp vào repo của người ta, hoặc dành cho việc dài.
- Trước khi gõ `/work:start <đề bài>`, ghi dòng đoán của bạn (xem [Hai dòng của bạn](#giao-việc)). Đọc to dòng mục tiêu agent nêu lại, so với dòng của bạn, và sửa nếu nó hiểu sai.
- Câu hỏi làm rõ đề thì hỏi thẳng người phỏng vấn, rồi trả lời grill. Đề đã rõ thì nói `đừng hỏi nữa, tự chọn đi` sau vòng đầu.
- Mỗi thẻ phương án là một chỗ để nói về trade-off: vì sao bạn chọn phương án này, và khi nào bạn sẽ chọn phương án khác.
- Để agent cho thấy test đỏ trước khi sửa, và cho người phỏng vấn xem output trước và sau của `prove`.
- Còn khoảng 10 phút thì chạy `code-review`, rồi đọc diff và mục Unasked. Nói ra bạn giữ hay bỏ đoạn nào, và vì sao.

**Gợi ý chia giờ cho một bài 60 phút** (tập rồi chỉnh theo bạn):

| Phần | Thời gian |
|---|---|
| Hiểu đề và grill | 5 đến 10 phút |
| Chọn phương án | 5 phút |
| Build theo lát | 25 đến 30 phút |
| Chứng minh | 5 phút |
| Review và nói về phần còn lại | 10 phút |

### Không có skill

Gõ các câu sau cho agent, theo thứ tự. Chúng mang theo năm thói quen chính của bộ:

1. "Nhắc lại mục tiêu bằng lời của bạn, nói cái gì trong và ngoài phạm vi, rồi hỏi tôi tối đa ba câu, mỗi câu kèm đề xuất."
2. "Hỏi trước quyết định có hệ quả. Với chi tiết nội bộ dễ đảo ngược, theo tiền lệ rõ ràng trong repo."
3. "Viết test đỏ trước, cho tôi xem nó đỏ, rồi mới sửa. Mỗi lát xanh một commit."
4. "Chứng minh trên app đang chạy, cho tôi xem output trước và sau."
5. "Liệt kê mọi lựa chọn bạn tự quyết mà chưa hỏi tôi."

Buổi phỏng vấn bằng tiếng Anh:

```text
1. Restate the goal in your own words, say what is in and out of scope, then ask me at most three questions, each with your recommended answer.
2. Ask before consequential choices. Follow established precedent for reversible local details.
3. Write the failing test first and show me it fails, then fix. Commit each green slice.
4. Prove it on the running app: show me the output before and after.
5. List every choice you made without asking me.
```

## Theo harness

| Harness | Gọi | Lưu ý |
|---|---|---|
| Claude Code | `/work:start <việc>` | Đọc thẳng từ thư mục cài: sửa skill có hiệu lực ở phiên sau, hoặc sau `/reload-plugins`. |
| Codex | gõ `$` rồi chọn skill, hoặc `/skills` | Codex mặc định cho subagent mang theo cả cuộc trò chuyện, nên bộ dặn mở subagent với ngữ cảnh mới. Sửa skill xong thì chạy lại `codex plugin add work@work`. |
| Pi | `/skill:start <việc>` | Xem [cách phối hợp trong Pi](#dùng-trong-pi). Thiếu kiểm độc lập bắt buộc thì kết luận INCONCLUSIVE. |
| Copilot CLI | `Use the /start skill: <việc>` | `copilot skill list` cho danh sách skill. |
| Cursor | cách gọi skill của Cursor | Có một báo lỗi chưa kết luận về cờ ẩn với `.agents/skills/`. |
| Gemini CLI, OpenCode, Amp | cú pháp của agent | Các phiên bản thử trước đây bỏ qua cờ ẩn. Giữ câu tự kiểm ở lệnh gọi tay. |

## Dùng trong Pi

Gõ yêu cầu bình thường cho việc rõ ràng. Dùng `/skill:start` để chọn luồng, `/skill:away` cho lần chạy vắng mặt và `/skill:handoff` khi cần bàn giao. Cài bộ skill theo một cách duy nhất để tránh nạp trùng.

Nếu có extension Agent với ba vai, phiên chính giữ mục tiêu, ngân sách và kết luận. Phiên chính mặc định tự làm và tự kiểm. Dùng `researcher` khi còn câu hỏi lớn cần khảo sát riêng, `worker` cho phần việc lớn đáng tách chạy song song và `reviewer` khi cần đánh giá độc lập. Khi cần ghi để kiểm chứng, dùng một worker mới trong bản sao riêng, chỉ cấp phạm vi thử và lưu bằng chứng. Người viết thay đổi không tự kiểm độc lập. [Brief ngắn](skills/start.md#ai-làm-và-kiểm-tra) cần đường dẫn tuyệt đối tới worktree và tài liệu cần dùng vì agent con có ngữ cảnh riêng.

Trước khi rời máy, kiểm tra mode trong `/permissions`, quyền của worktree, thư mục bằng chứng và phép kiểm thực tế. Nếu thiếu quyền, xử lý khi còn giám sát. Khi đã chốt giao diện và phép kiểm, chỉ tách phần việc lớn, độc lập nếu thời gian tiết kiệm được xứng đáng với công bàn giao và ghép. Có thể chuẩn bị kiểm tích hợp trong lúc worker chạy nền ở worktree riêng. Mỗi worktree chỉ có một người ghi. Dùng `bg_run` cho lệnh shell, đặt `timeoutSeconds` trong thời gian còn lại và `triggerOnCompletion: false` cho watcher hoặc server. Theo dõi ID đã giao bằng `/agents` và `/jobs`.

Khi mở lại Pi, dùng `/skill:away resume <slug>` ở checkout chính. [Quy trình away](skills/away.md) đối chiếu Git với trạng thái trên đĩa và giữ ngân sách cũ. Đóng Pi có thể dừng agent và job. Lưu trạng thái không tự khởi động lại tiến trình.

## Theo model: Mythos và Fable 5.2

Bộ này được chạy thử chủ yếu trên Opus 5.5. Ngày 14/11/2026, flow sửa bug được chạy một lần trên Fable 5.2 ở effort `high`, với skill không sửa gì: agent dừng trước khi đổi code, đưa thẻ có dòng Pick, hỏi lại chữ cái khi nhận `ok`, và diff chỉ chạm ba tệp. Vì vậy chưa skill nào phải đổi cho 5.2. Những điều dưới đây lấy từ [hướng dẫn prompt của Anthropic cho Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) và từ lần chạy đó.

- **Effort.** `medium` cho các vòng hỏi đáp (`grill`, chọn thẻ) và việc nhỏ; `high` cho phần build, sửa bug và `away`. Trên `high` thì lợi ích không đều mà tốn hơn nhiều. Lệnh "nghĩ ít thôi" không có tác dụng từ `medium` trở lên: muốn nhanh thì hạ effort.
- **Model nào viết code là chuyện chi phí, và là lựa chọn của bạn.** Bộ này không gắn với model nào. Để tham khảo: [pstack](https://github.com/cursor/plugins/tree/main/pstack) bản 0.15.49 (28/11/2026) mặc định để Opus 5.5 ở `xhigh` viết code, chỉ dùng Fable 5.2 ngoài hội đồng review khi người dùng gọi tên nó hoặc sau hai lần Opus trượt cùng một việc, và không cho vai nào chạy trên `xhigh`.
- **Trả lời agent cho cụ thể.** Hướng dẫn của Anthropic khuyên trả lời "Yes, run the migration on staging" thay cho "go". Chữ cái trên thẻ là đúng việc đó; với lời đồng ý cho một việc khó đảo ngược, hãy gõ rõ việc bạn cho phép.
- **Trong lúc chờ bạn, agent làm tiếp phần không phụ thuộc câu trả lời.** Ở lần chạy thử, nó viết xong test hồi quy trong khi chờ chữ cái. Nó không đổi code trước khi bạn chọn; nếu thấy khác, đó là lỗi cần báo.
- **Kiểm độc lập.** Ở lượt thử cũ, 5.2 tự kiểm và ghi `self-checked`. Từ 0.7.0, khi bắt buộc kiểm độc lập mà không có người kiểm, kết luận là INCONCLUSIVE.
- **Đừng thêm câu "bạn là chủ codebase này" vào CLAUDE.md hay AGENTS.md** khi bạn muốn agent đổi ít và hỏi trước. Theo Anthropic, câu đó làm model tự gộp code và sửa thêm ngoài yêu cầu, và một luật giới hạn phạm vi không triệt được nó.
- **Viết luật có phạm vi và lý do.** 5.2 hiểu "never" là tuyệt đối và theo sát mọi lời dặn thận trọng. Viết "hỏi trước khi xoá tệp" thay cho "không bao giờ xoá tệp", và khi chạy `retro`, xoá những luật đã hết lý do thay vì chỉ thêm luật mới.
- **Agent im lặng lâu là bình thường.** Ở lần chạy thử có đoạn 23 lần gọi công cụ liền nhau không kèm chữ nào. Danh sách việc của `start` là thứ để theo dõi; harness nào hiện được cập nhật trong khối thinking thì bật lên.
- **Agent dừng sớm, kê việc còn lại rồi chờ.** Chưa thấy ở lần chạy thử. Nếu gặp, nhất là ở `low` và `medium`, thêm đoạn "Finishing work" trong hướng dẫn của Anthropic vào tệp chỉ dẫn của bạn, và đo lại: nó tốn thêm khoảng 30% token đầu ra.

## Gỡ rối

| Thấy | Làm |
|---|---|
| Agent hỏi nhiều quá | Nêu rõ phần muốn giao quyền. Việc khó đảo ngược vẫn cần bạn duyệt. |
| Agent tự chọn một giải pháp | Dùng `/work:grill` để xét lại quyết định và xem các lựa chọn chưa chốt. Trục Spec đối chiếu thay đổi với quyết định đã chốt. |
| Câu hỏi lan ra ngoài phạm vi | Nói nó nằm ngoài hàng rào; nó phải về danh sách Parked. |
| Skill không được nạp | Gọi tên skill. Nếu Claude Code bỏ qua câu "Load the `x` skill" hai lần, xem [DECISIONS mục 3](DECISIONS.md#3-câu-dùng-để-ghép-skill). |
| `prove` ra INCONCLUSIVE cho hành vi người dùng thấy | Chạy `create-verify` để có skill lái app. |
| Review mang nhãn `self-reviewed` | Harness không có subagent. Dùng harness có subagent, hoặc cài extension subagent. |
| Agent tự chạy `away` hay `setup` | Harness bỏ qua cờ ẩn; câu tự canh sẽ dừng nó. Xem [DECISIONS mục 24](DECISIONS.md#24-skill-chỉ-người-gọi-tự-canh). |
| Một lỗi cứ lặp lại | Chạy `retro`. |
