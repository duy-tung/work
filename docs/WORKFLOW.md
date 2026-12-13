# Dùng bộ `work` trong quy trình code với AI

Trang này đi theo cách bạn làm việc với agent mỗi ngày: chuẩn bị repo, giao từng loại việc, trả lời agent cho nhanh, đọc kết quả, rồi sửa môi trường khi agent lặp lỗi. Cuối trang có phần riêng cho buổi phỏng vấn AI coding.

Lệnh viết theo cú pháp Claude Code khi cài dạng plugin: `/work:<skill> <việc>`. Codex, Pi, Copilot và các agent khác gọi khác; xem [Theo harness](#theo-harness).

## Vòng làm việc

Mọi việc đi qua cùng một vòng, chỉ khác độ dài:

1. **Hiểu nhau.** Agent nêu lại mục tiêu bằng lời của nó, chốt phạm vi, rồi hỏi những quyết định thuộc về bạn, kể cả lựa chọn kỹ thuật (`grill`, `trade-offs`).
2. **Làm từng lát mỏng.** Mỗi lát một test đỏ rồi xanh, một commit (`tdd`).
3. **Chứng minh.** Chạy trên app thật, có output trước và sau (`prove`).
4. **Người khác review.** Một subagent mở với ngữ cảnh mới, không phải người viết (`code-review`).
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

Gõ `/work:start <việc, bằng lời của bạn>`. Câu trả lời đầu có ba thứ:

- flow được chọn;
- mục tiêu của bạn bằng lời của agent, kèm thay đổi nhỏ nhất nó nghĩ là đủ khi việc có sửa code;
- các bước của flow, chép thành todo.

Đọc dòng mục tiêu trước: agent hiểu sai thì sửa ngay lúc này là rẻ nhất. Không biết nên chạy gì tiếp thì gõ `/work:start ?`.

**Hai dòng của bạn.** Agent nào cũng đưa đề xuất trước khi bạn kịp nghĩ, và một đề xuất viết hay sẽ neo suy nghĩ của bạn. Bộ không thể đoán thay bạn, nên thói quen này là của bạn, tốn chừng một phút:

1. Trước khi gõ `start`, ghi một dòng: flow bạn nghĩ agent sẽ chọn, và thay đổi nhỏ nhất bạn nghĩ là đủ. Khi agent nêu mục tiêu, so với dòng của bạn; chỗ lệch là chỗ cần nói chuyện.
2. Khi việc xong, ghi một điều bạn nghĩ nó chưa kiểm, rồi so với Not checked và Not asked. Điều đó không có trong hai mục ấy thì là thứ cần kiểm tiếp.

| Bạn có | start chọn | Câu trả lời cuối có |
|---|---|---|
| Câu hỏi: X chạy thế nào, vì sao Y, nên X hay Y | Điều tra, không sửa code | Evidence, Not checked, Answer |
| Lỗi, test đỏ, chạy chậm | Sửa bug | Not asked, Evidence, Cause, Guard |
| Một sửa hiển nhiên | Thay đổi nhỏ | Evidence, Change |
| Hành vi mới hay đổi | Tính năng | Not asked, Evidence, Open, Changed, Choices, Door |
| Việc lớn hơn một phiên | grill, rồi bảo bạn chạy `spec` và `tickets` | Spec và các ticket |
| Một ticket | Đọc ticket cùng spec cha nếu có, rồi nhận việc và chọn flow | Như flow đó, cộng một bình luận trên ticket |
| Tiếp việc cũ | Đối chiếu bàn giao với nhánh, commit, PR và ticket hiện tại, rồi chọn lại | Như flow được chọn |

### Điều tra

Agent nêu lại câu hỏi và điều quan sát được sẽ trả lời nó, rồi tra code, log, lịch sử git và docs. Mỗi phát hiện có trích dẫn (`file:line`, commit, output) và một nhãn: measured, inferred hoặc guess. Câu hỏi dạng "X hay Y" được trả lời bằng thẻ phương án của `trade-offs`. Khi việc cần sửa code, agent dừng và đề nghị flow sửa bug hay tính năng.

Đọc mục Not checked trước khi tin câu trả lời.

### Sửa bug

Chưa có một lệnh chạy ra đỏ đúng triệu chứng thì agent chưa đoán nguyên nhân. Thứ tự là:

1. Dựng một lệnh tái hiện chạy ra đỏ, nhanh và lần nào cũng như nhau.
2. Thu nhỏ nó tới khi bỏ thứ gì cũng hết đỏ.
3. Liệt kê 3 đến 5 giả thuyết kiểm được, rồi thử từng cái.
4. Biến lệnh tái hiện thành test hồi quy và xem nó đỏ.
5. Nêu cách sửa và cách khác gần nhất. Còn cách khác thì agent dừng ở đây, đưa phương án cho bạn chọn, và chưa đổi dòng code nào.
6. Sửa tận gốc, chạy lại.

Không dựng được lệnh tái hiện, agent dừng và xin bạn quyền truy cập, một artifact đã bắt được, hoặc quyền thêm log.

### Thay đổi nhỏ

Ba bước: hỏi bạn chọn nếu có hơn một cách làm, sửa, rồi chạy phép kiểm hẹp nhất bắt được nó hỏng. Gặp lựa chọn cần thẻ, hay một câu hỏi về hành vi, flow chuyển sang tính năng.

### Tính năng

Flow dài nhất, và là chỗ bạn quyết nhiều nhất:

1. **grill.** Vòng đầu nêu hàng rào: mục tiêu, cái gì trong, cái gì ngoài. Mỗi vòng tối đa ba câu, câu khó đảo ngược nhất trước, câu nào cũng có đề xuất. Thứ ngoài hàng rào chỉ là một dòng trong danh sách Parked, không bị hỏi. Lựa chọn kỹ thuật lớn đến dưới dạng thẻ: một bảng 2 đến 4 phương án. Lựa chọn nhỏ được để dành cho bản tóm tắt cuối.
2. **Bản tóm tắt cuối.** Gồm các quyết định đã chốt, các lựa chọn một dòng và các giả định (mỗi mục một đề xuất), Done means kiểm được, và danh sách Parked. Bạn duyệt một lần bằng `ok`.
3. **Lựa chọn còn lại.** Lựa chọn lộ ra khi agent soi kỹ hơn được hỏi trước khi code.
4. **Seam test.** Agent đề xuất chỗ đặt test, mỗi seam một dòng nói nó bắt được gì và bỏ sót gì.
5. **Build.** Từng lát đỏ rồi xanh, mỗi lát một commit, hook luôn chạy. Gặp lựa chọn chưa ai chốt, agent dừng lại hỏi.
6. **prove.** Chạy trên app thật theo Done means, có trước và sau.
7. **code-review.** Từ commit đầu, theo hai trục Standards và Spec, thêm trục Risk cho cửa một chiều. Phát hiện Act on được sửa trong commit mới; trước mỗi lần sửa agent nêu cách sửa và cách khác gần nhất, còn cách khác thì hỏi bạn trước, như ở flow sửa bug, rồi chứng minh lại nếu hành vi đổi.

Việc của bạn: đọc hàng rào ở vòng đầu, trả lời câu hỏi, chọn phương án, rồi đọc câu trả lời cuối như mục [Đọc kết quả](#đọc-kết-quả).

## Trả lời agent cho nhanh

| Bạn muốn | Gõ |
|---|---|
| Nhận mọi đề xuất một dòng và câu hỏi thường trong tin | `ok` |
| Chọn phương án cho một thẻ (thẻ không nhận `ok`) | `Choice 1: A` |
| Đổi một câu hỏi | `Q2: B`, hoặc `Q3: chỉ theo email` |
| Đổi một lựa chọn một dòng | `C3: 503` |
| Bàn một thứ đang nằm ngoài phạm vi | `kéo P2 vào` |
| Thôi hỏi, để agent tự chọn theo đề xuất | `đừng hỏi nữa, tự chọn đi` (lựa chọn khó đảo ngược vẫn chờ bạn; `làm tiếp đi` hay `ok theo đề xuất hết` chỉ là `ok`) |
| Hỏi từng câu một | `hỏi từng câu một` |
| Xem phương án cho một vấn đề bất kỳ | `/work:trade-offs <vấn đề>` |
| Bỏ một bước lần này | `bỏ review lần này` (bước vẫn nằm trong todo với dòng `skip: <lý do>`) |

Đề xuất bạn đã nhận được tính là lựa chọn của bạn, nên không bị hỏi lại. Thẻ phương án là ngoại lệ có chủ đích: đó là chỗ chọn sai tốn nhất, nên nó cần chữ cái do chính bạn gõ. Bạn trả lời `ok`, `ok, làm tiếp đi` hay `ok theo đề xuất hết` cho một tin có thẻ thì agent hỏi lại chữ cái trong một dòng. Mỗi thẻ kết thúc bằng dòng Pick nhắc đúng điều này. Câu hiểu được theo hai nghĩa, như `đủ rồi`, thì agent hỏi lại bạn muốn thôi hỏi hay dừng việc.

## Đọc kết quả

Mọi câu trả lời cuối đặt bằng chứng trước phần tóm tắt, để bạn gặp output thô trước khi gặp một câu viết hay. Câu trả lời cuối của flow tính năng, theo thứ tự:

- **Not asked**: lựa chọn agent tự quyết trong lúc build, kể cả hành vi nó "suy ra" từ một luật đã chốt mà luật ấy còn cách hiểu khác. Agent lấy chúng từ danh sách Unasked của review, nơi người review kê mọi hành vi và lựa chọn trong diff rồi đối chiếu với điều đã chốt, và từ tên từng test nó đã thêm. Mỗi mục kèm cách làm khác, mục khó đảo ngược nhất đứng trước. Mục này nên là "none"; có gì ở đây thì xét nó trước khi merge. Bạn cũng nên tự lướt tên các test mới: đó là danh sách hành vi thật, và ngắn hơn diff.
- **Evidence**: output thô hoặc đường dẫn bằng chứng, lấy từ commit cuối; điều chưa kiểm; rồi mới đến kết luận.
- **Open**: việc còn chờ bạn quyết.
- **Changed**: người dùng sẽ thấy gì, rồi người bảo trì kế tiếp nhận gì.
- **Choices**: mỗi lựa chọn kỹ thuật và phương án đã chọn.
- **Door**: cửa một chiều hay hai chiều, và những gì khác có thể hỏng.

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

1. `/work:start <việc>`: start nhận ra việc quá lớn, chạy grill, rồi bảo bạn chạy hai lệnh sau.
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

away viết hợp đồng (mục tiêu, Done means, worktree riêng, quyền cấp trước, ngân sách, lối thoát, danh sách luôn dừng, chỉ thị thường trực) và hỏi những lựa chọn kỹ thuật đã thấy trước. Nó đọc lại hợp đồng cho bạn, và chỉ bắt đầu khi bạn nói `go`.

Sáng hôm sau, đọc `report.md` theo thứ tự:

1. Mục Attention.
2. Các mặc định agent đã lấy, mỗi cái kèm từ để đảo lại.
3. Các đơn vị bị chặn bởi một lựa chọn cửa một chiều.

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

Mười skill này agent tự dùng khi cần; bạn cũng gọi tay được.

| Skill | Agent dùng khi |
|---|---|
| `grill` | Việc còn mù mờ, hoặc bạn bảo hỏi cho rõ |
| `trade-offs` | Sắp viết code chốt một cách làm, hoặc bạn hỏi phương án |
| `glossary` | Một thuật ngữ được đặt ra hay đổi nghĩa, hoặc một quyết định khó đảo ngược vừa chốt. Nó hỏi bạn một lần trước khi tạo GLOSSARY.md hay `docs/adr/` |
| `tdd` | Build hay sửa hành vi bằng test trước |
| `prove` | Trước khi nói xong, đã sửa, đã chạy |
| `code-review` | Bạn bảo review, và sau khi build một tính năng |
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
| “Tra xem API đặt hàng hỗ trợ gửi lại yêu cầu trong bao lâu.” | `research` lưu câu trả lời có nguồn và phiên bản. Điều nào chưa tìm được sẽ ghi riêng. |
| `/work:reframe` Khách bấm lại khi mạng chậm, tôi muốn chỉ có một đơn. | Tên bài toán, cách phân biệt với các lỗi gần giống và mô tả viết lại. |
| `/work:interrogate` Kiểm tra thiết kế xử lý yêu cầu trùng. | Những lỗi tái hiện được, lệnh đã chạy, kết quả và phần chưa xác minh. |
| `/work:swarm coverage` Thử gửi đồng thời, mất mạng và gửi lại sau khi hết hạn. | Bảng bằng chứng cho từng kịch bản. Phần thiếu kết quả được ghi rõ. |

Ba lệnh `reframe`, `interrogate` và `swarm` chỉ chạy khi bạn gọi. Dùng từng lệnh tuỳ nhu cầu.

## Giữ ngữ cảnh gọn

Ở cuối mỗi pha, AGENTS.md dặn agent chọn theo thứ tự:

1. Làm tiếp, nếu pha sau cần nguyên văn pha này và còn đủ chỗ.
2. Xoá ngữ cảnh, nếu không còn gì cần.
3. Bàn giao, nếu việc chuyển sang công cụ, thư mục hay người khác.
4. Gửi một subagent, nếu việc sau chạy độc lập được.
5. Còn lại thì nén, kèm ghi chú pha sau cần gì.

Bản 0.6.2 có 10 mô tả skill có thể tự nạp. AGENTS.md của repo cũng chiếm một phần ngữ cảnh. Thân skill chỉ nạp khi dùng. Phần tốn nhiều nhất là các subagent của `prove` và `code-review`; với việc thật nhỏ, flow thay đổi nhỏ bỏ được cả hai.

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
- Còn khoảng 10 phút thì chạy `code-review`, rồi đọc diff và mục Not asked. Nói ra bạn giữ hay bỏ đoạn nào, và vì sao.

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
2. "Trước khi code, liệt kê mọi lựa chọn kỹ thuật có từ hai cách làm. Lựa chọn lớn thì kẻ bảng 2 đến 4 phương án với cái được, cái mất và lúc nó hỏng; lựa chọn nhỏ thì một dòng. Chờ tôi chọn."
3. "Viết test đỏ trước, cho tôi xem nó đỏ, rồi mới sửa. Mỗi lát xanh một commit."
4. "Chứng minh trên app đang chạy, cho tôi xem output trước và sau."
5. "Liệt kê mọi lựa chọn bạn tự quyết mà chưa hỏi tôi."

Buổi phỏng vấn bằng tiếng Anh:

```text
1. Restate the goal in your own words, say what is in and out of scope, then ask me at most three questions, each with your recommended answer.
2. Before writing code, list every technical choice that has two or more viable ways. For big ones, give a table of 2 to 4 options with what each wins, what it costs and when it breaks; small ones get one line. Wait for my pick.
3. Write the failing test first and show me it fails, then fix. Commit each green slice.
4. Prove it on the running app: show me the output before and after.
5. List every choice you made without asking me.
```

## Theo harness

| Harness | Gọi | Lưu ý |
|---|---|---|
| Claude Code | `/work:start <việc>` | Đọc thẳng từ thư mục cài: sửa skill có hiệu lực ở phiên sau, hoặc sau `/reload-plugins`. |
| Codex | gõ `$` rồi chọn skill, hoặc `/skills` | Codex mặc định cho subagent mang theo cả cuộc trò chuyện, nên bộ dặn mở subagent với ngữ cảnh mới. Sửa skill xong thì chạy lại `codex plugin add work@work`. |
| Pi | `/skill:start <việc>` | Chưa cài extension thì không có subagent: review và chứng minh mang nhãn `self-reviewed`, `self-checked`. |
| Copilot CLI | `Use the /start skill: <việc>` | `copilot skill list` cho danh sách skill. |
| Cursor | cách gọi skill của Cursor | Có một báo lỗi chưa kết luận về cờ ẩn với `.agents/skills/`. |
| Gemini CLI, OpenCode, Amp | cách gọi skill của agent đó | Bỏ qua cờ ẩn, nên cả 16 mô tả vào ngữ cảnh. Câu tự canh giữ `away` và `setup` không tự chạy. Muốn gọn thì cài bằng skills.sh và chỉ chọn skill cần. |

## Theo model: Mythos và Fable 5.2

Bộ này được chạy thử chủ yếu trên Opus 5.5. Ngày 14/11/2026, flow sửa bug được chạy một lần trên Fable 5.2 ở effort `high`, với skill không sửa gì: agent dừng trước khi đổi code, đưa thẻ có dòng Pick, hỏi lại chữ cái khi nhận `ok`, và diff chỉ chạm ba tệp. Vì vậy chưa skill nào phải đổi cho 5.2. Những điều dưới đây lấy từ [hướng dẫn prompt của Anthropic cho Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) và từ lần chạy đó.

- **Effort.** `medium` cho các vòng hỏi đáp (`grill`, chọn thẻ) và việc nhỏ; `high` cho phần build, sửa bug và `away`. Trên `high` thì lợi ích không đều mà tốn hơn nhiều. Lệnh "nghĩ ít thôi" không có tác dụng từ `medium` trở lên: muốn nhanh thì hạ effort.
- **Model nào viết code là chuyện chi phí, và là lựa chọn của bạn.** Bộ này không gắn với model nào. Để tham khảo: [pstack](https://github.com/cursor/plugins/tree/main/pstack) bản 0.15.49 (28/11/2026) mặc định để Opus 5.5 ở `xhigh` viết code, chỉ dùng Fable 5.2 ngoài hội đồng review khi người dùng gọi tên nó hoặc sau hai lần Opus trượt cùng một việc, và không cho vai nào chạy trên `xhigh`.
- **Trả lời agent cho cụ thể.** Hướng dẫn của Anthropic khuyên trả lời "Yes, run the migration on staging" thay cho "go". Chữ cái trên thẻ là đúng việc đó; với lời đồng ý cho một việc khó đảo ngược, hãy gõ rõ việc bạn cho phép.
- **Trong lúc chờ bạn, agent làm tiếp phần không phụ thuộc câu trả lời.** Ở lần chạy thử, nó viết xong test hồi quy trong khi chờ chữ cái. Nó không đổi code trước khi bạn chọn; nếu thấy khác, đó là lỗi cần báo.
- **`prove` có thể chỉ tự kiểm.** Ở lần chạy thử, 5.2 không mở subagent nào và ghi đúng nhãn `self-checked`. Subagent trên model này đắt, nên đây là lựa chọn của bạn: với thay đổi quan trọng, gõ "prove lại bằng một subagent ngữ cảnh mới". Nếu harness cho chọn model của subagent, đặt model rẻ hơn hoặc effort `low` cho người review.
- **Đừng thêm câu "bạn là chủ codebase này" vào CLAUDE.md hay AGENTS.md** khi bạn muốn agent đổi ít và hỏi trước. Theo Anthropic, câu đó làm model tự gộp code và sửa thêm ngoài yêu cầu, và một luật giới hạn phạm vi không triệt được nó.
- **Viết luật có phạm vi và lý do.** 5.2 hiểu "never" là tuyệt đối và theo sát mọi lời dặn thận trọng. Viết "hỏi trước khi xoá tệp" thay cho "không bao giờ xoá tệp", và khi chạy `retro`, xoá những luật đã hết lý do thay vì chỉ thêm luật mới.
- **Agent im lặng lâu là bình thường.** Ở lần chạy thử có đoạn 23 lần gọi công cụ liền nhau không kèm chữ nào. Danh sách việc của `start` là thứ để theo dõi; harness nào hiện được cập nhật trong khối thinking thì bật lên.
- **Agent dừng sớm, kê việc còn lại rồi chờ.** Chưa thấy ở lần chạy thử. Nếu gặp, nhất là ở `low` và `medium`, thêm đoạn "Finishing work" trong hướng dẫn của Anthropic vào tệp chỉ dẫn của bạn, và đo lại: nó tốn thêm khoảng 30% token đầu ra.

## Gỡ rối

| Thấy | Làm |
|---|---|
| Agent hỏi nhiều quá | Trả lời `ok` cho mọi dòng đề xuất (thẻ vẫn cần chữ cái), hoặc `đừng hỏi nữa, tự chọn đi`: cửa hai chiều lấy đề xuất, cửa một chiều vẫn chờ bạn. Vẫn nặng thì hạ ngưỡng của `trade-offs` xuống chỉ lựa chọn cỡ thẻ; lý do ở [DECISIONS mục 23](DECISIONS.md#23-mọi-lựa-chọn-kỹ-thuật-thuộc-về-người-dùng). |
| Agent tự chọn một giải pháp | Gõ `/work:trade-offs <lựa chọn đó>` để có thẻ phương án, rồi xem mục Not asked. Trục Spec của review cũng bắt lựa chọn không ai chốt, trong danh sách Unasked. |
| Câu hỏi lan ra ngoài phạm vi | Nói nó nằm ngoài hàng rào; nó phải về danh sách Parked. |
| Skill không được nạp | Gọi tên skill. Nếu Claude Code bỏ qua câu "Load the `x` skill" hai lần, xem [DECISIONS mục 3](DECISIONS.md#3-câu-dùng-để-ghép-skill). |
| `prove` ra INCONCLUSIVE cho hành vi người dùng thấy | Chạy `create-verify` để có skill lái app. |
| Review mang nhãn `self-reviewed` | Harness không có subagent. Dùng harness có subagent, hoặc cài extension subagent. |
| Agent tự chạy `away` hay `setup` | Harness bỏ qua cờ ẩn; câu tự canh sẽ dừng nó. Xem [DECISIONS mục 24](DECISIONS.md#24-skill-chỉ-người-gọi-tự-canh). |
| Một lỗi cứ lặp lại | Chạy `retro`. |
