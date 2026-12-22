# Changelog

Mỗi thay đổi một dòng, mỗi lần phát hành một số phiên bản. Từ 0.6.2, `scripts/check.py` đối chiếu phiên bản trong `package.json` với cả hai tệp ở `.claude-plugin/`.

**Thay đổi chưa phát hành**

- Thêm `npm run eval` để thử 20 ca trên Pi, Codex và Claude Code trong dự án cục bộ riêng, lưu bằng chứng và tạo báo cáo HTML, CSV và JSON. Có thể tiếp tục lượt bị gián đoạn hoặc chỉ chấm lại dữ liệu đã có.
- `npm run eval` có thể chạy thêm nhánh agent không có skill (`--variant none`), lặp mỗi ca nhiều lần (`--trials`), ghi token và lập bảng so sánh theo cặp. Ca chấm quy ước riêng của bộ skill không tính vào phần hơn kém.
- Bộ chấm bắt thêm các lỗi nằm ngoài `expect`: chủ sở hữu mất quyền, lộ dữ liệu, xóa test, commit ở worktree khác, đổi hook hoặc cấu hình Git. Nhãn chấm tay cần tên người chấm và căn cứ.
- CI chạy kiểm thử của bộ chấm và runner. Harness-check dùng Claude Code 2.1.353, Pi 1.10.0 và Codex 0.179.0.
- `code-review` bỏ trần 400 từ, `setup` nhận diện từ điển cũ theo nội dung, `teach` kiểm lại URL trong phiên và `tickets next` kiểm các quyết định còn thiếu trước khi báo xong. Thêm tám ca đối chứng.
- `grill` giữ thẻ mở khi người dùng chỉ đồng ý chung với đề xuất. `start` kiểm tra quyết định còn thiếu trước khi sửa cả test và mã phụ thuộc, kể cả khi tiếp tục phiên.
- `write-skill` đối chiếu hành động với trạng thái cuối và so sánh theo cặp. `retro` giữ ca hồi quy và ca hợp lệ sau khi người dùng duyệt cách sửa lỗi lặp. Thêm các ca có thể chấm từ bằng chứng trong `eval-prompts/`.

## 0.8.0

15/12/2026. Còn 21 skill, gồm 12 lệnh gọi tay và 9 skill có thể tự nạp.

- Gộp `trade-offs` vào `grill`. Trên Pi, dùng `/skill:grill` để chốt một lựa chọn và `/skill:start` cho câu hỏi chỉ cần tư vấn. Lệnh cũ không còn được đăng ký.
- `start` giữ điểm dừng trước quyết định có hệ quả, kể cả khi sửa lỗi và xử lý kết quả review. `away` tự xử lý chi tiết dễ đảo ngược trong hợp đồng và hoãn phần cần duyệt.
- Chuyển ví dụ và tiêu chí đánh giá sang `grill`, `start` và `away`. Mẫu AGENTS.md của `setup` nhắc cách xử lý khi có quyết định giữa chừng. Các dự án đã setup giữ nguyên tệp của mình.
- Nếu cài bằng ZIP, lưu thư mục cũ và giải nén vào vị trí trống để tránh giữ lại skill đã gỡ.

## 0.7.0

13/12/2026. Giữ nguyên 22 skill và cách gọi.

- `start` theo dõi kết quả cần đạt. Sửa lỗi theo bằng chứng, không ấn định số giả thuyết.
- `trade-offs`, `grill` và `tdd` dùng tiền lệ cho chi tiết cục bộ, vẫn hỏi trước khi thay đổi hành vi, rủi ro hay phạm vi kiểm thử.
- `research` và `teach` cho phép tra cứu trực tiếp. Người có quyền ghi lưu ghi chú khi cần.
- `prove` yêu cầu lọc dữ liệu nhạy cảm và chỉ dùng lại bằng chứng khớp trạng thái cuối. `code-review` điều chỉnh số người theo rủi ro và giữ các trục riêng.
- `away` truyền ngân sách còn lại, ghi nhận vấn đề ngoài phạm vi và dừng đúng giới hạn. `swarm` chia đợt theo khả năng của môi trường, giữ điều kiện xuất phát công bằng khi tính thời gian.
- Cập nhật mẫu `setup`, `create-verify` và tiêu chí đánh giá. Dự án đã chạy setup giữ chính sách cũ cho đến khi chủ dự án duyệt thay đổi.

## 0.6.2

13/12/2026. Bộ dùng chung có 22 skill, gồm 12 lệnh gọi tay và 10 skill agent có thể tự nạp.

- Giữ 16 skill lõi cùng `teach`, `research`, `explain-term`, `reframe`, `interrogate` và `swarm`. Ví dụ và prompt mẫu dùng các tình huống phần mềm thường gặp.
- Bỏ `physical-ai-test-plan` và `eval-regression` khỏi bộ dùng chung. Hai lệnh này không có lệnh thay thế trực tiếp. Nếu còn cần, xem [mã nguồn 0.6.1](https://github.com/duy-tung/work/tree/2ac50d9499d1026d40d7554df3263cf7f4a1f2d3/skills) và giữ riêng trong dự án liên quan.
- `tdd` đối chiếu hành vi của mock với nguồn độc lập để tránh test xanh nhờ dữ liệu không thể xảy ra.
- `handoff` ghi ngày giờ và múi giờ. Khi tiếp tục, `start` kiểm lại nhánh, commit, PR và ticket.
- `start` và `away` đọc spec cha của ticket trước khi nhận việc để giữ đúng quyết định và phạm vi kiểm thử.
- `grill` xác minh dữ kiện trước khi chốt. `setup` đề xuất `GLOSSARY-MAP.md` khi các phần của dự án dùng cùng từ theo nghĩa khác nhau.
- `write-skill` và `retro` ưu tiên quy tắc có thể kiểm tự động. Khi đánh giá mù, thêm ca đối chứng, chạy lặp và đảo thứ tự A/B để phát hiện thiên lệch.
- `interrogate` kiểm lại trên cùng đầu vào và ghi riêng phần chưa thể tái hiện. `swarm` thu kết quả hoặc dừng tác vụ còn chạy trước khi trả lời.
- Đồng bộ phiên bản trong `package.json`, `plugin.json` và `marketplace.json`. CI kiểm cả ba, danh sách skill trùng và bộ prompt thiếu tiêu chí.

## 0.6.1

2/12/2026.

- `explain-term` thay skill thuật ngữ gắn với domain của bản 0.6.0: cùng khuôn bốn phần, không còn kiến thức về sản phẩm hay hãng cụ thể; kiến thức riêng của dự án nằm trong repo của dự án.
- Prompt mẫu, trang docs, README, `docs/WORKFLOW.md`, `docs/DECISIONS.md` và hai tệp `test-angles.md`, `layers.md`: bỏ tên sản phẩm và hãng.

## 0.6.0

2/12/2026. Tám skill mới cho việc học một domain lạ và đo model sinh ngẫu nhiên, thêm theo yêu cầu của người dùng (SDET mới vào một dự án physical AI), không qua luật số 0. Lý do: `docs/DECISIONS.md` mục 33.

- Model-invoked: `teach` (gộp `teach`, `how`, `why`, `bro` của pstack, `wait-what` và `teach` của mattpocock/skills), `research` (theo `research` của mattpocock/skills), `explain-term` (mới).
- Chỉ-người-gọi: `reframe` và `interrogate` (theo pstack), `swarm` (gộp `swarm` và `arena` của pstack), `eval-regression` và `physical-ai-test-plan` (mới; `eval-regression/references/perf.md` theo `benchmark-checklist` của pstack).
- `scripts/check.py`: `test-angles.md` là bản sao chung của `explain-term` và `physical-ai-test-plan`.
- Trang docs, prompt mẫu trong `eval-prompts/`, README, `docs/WORKFLOW.md` mục "Học domain mới và đo model", `CREDITS.md`.

## 0.5.5

29/11/2026, sau khi kiểm lại ba nguồn: mattpocock/skills, pstack và tstack.

- `glossary`: một định nghĩa nhắc tới thuật ngữ khác thì in đậm thuật ngữ đó, và câu văn nói rõ hai thứ quan hệ thế nào (theo mattpocock/skills #1485).
- `tickets` và hai mẫu tracker GitHub, GitLab: dòng `Part of` ghi mã rồi tiêu đề của spec (theo #1495).
- `grill`: bỏ vế "hoặc cho một subagent đi tra"; agent tự tra sự thật.
- `docs/WORKFLOW.md`: thêm một dòng về cách pstack 0.15.49 chọn model.
- `CREDITS.md` và `docs/DECISIONS.md` mục 32: kết quả kiểm lại, cái gì lấy, cái gì để lại.

## 0.5.4

14/11/2026, sau khi đối chiếu với hướng dẫn prompt của Anthropic cho Fable 5.2 và chạy flow sửa bug một lần trên Fable 5.2.

- `docs/WORKFLOW.md`: mục mới "Theo model: Mythos và Fable 5.2".
- Không skill nào đổi: lần chạy thử không cho thấy hành vi nào cần sửa. `docs/DECISIONS.md` mục 31 ghi lý do.

## 0.5.3

12/11/2026.

- Flow sửa bug: chọn cách sửa là một bước riêng (bước 5), đứng trước bước sửa. Agent nêu cách sửa và cách khác gần nhất; còn cách khác thì nạp `trade-offs`, đưa cho người dùng và chờ. Khi lời dặn này chỉ là một câu trong bước sửa, agent sửa luôn ở cả hai lần chạy.
- Flow tính năng: trước khi sửa một phát hiện Act on của review, agent cũng nêu cách sửa và cách khác gần nhất, còn cách khác thì hỏi trước.
- Flow sửa bug: câu trả lời cuối có thêm mục Not asked ở đầu.
- README: kết quả lần chạy đầu tiên của flow sửa bug, bằng Claude Code thật có subagent.

## 0.5.2

11/11/2026, sau khi chạy lại lượt cuối với 0.5.1, cho một người soát độc lập đối chiếu lần chạy 0.5.0, và chạy review bằng Claude Code thật.

- `trade-offs`: mỗi thẻ kết thúc bằng dòng Pick ("trả lời bằng chữ cái; ok không chọn thẻ"), để luật đi theo thẻ khi phiên bị nén hay mở lại. Lời đồng ý hay giục làm tiếp, như "ok theo đề xuất hết", là một "ok". Câu hai nghĩa như "đủ rồi" thì agent hỏi lại trong một dòng: thôi hỏi hay dừng việc.
- `code-review`: trục Spec đi từ diff. Người review kê mọi hành vi và lựa chọn, đối chiếu từng mục với dòng đã chốt, và trả về danh sách Unasked (không ai chốt, kèm cách làm khác) cùng danh sách Settled (kèm lời trích) để người xếp kiểm lại. Điều đã chốt trong phiên được đưa nguyên văn. Vị trí là dòng trong tệp, không phải dòng trong diff.
- Flow tính năng: Not asked lấy từ danh sách Unasked của review rồi tới tên test, mục khó đảo ngược nhất trước, mỗi mục kèm cách làm khác. `away` ghi mỗi mục Unasked vào decision log như một mặc định đã áp dụng.
- Hướng dẫn: câu thôi hỏi đổi từ `đủ rồi` sang `đừng hỏi nữa, tự chọn đi`.

## 0.5.1

4/11/2026, sau khi chạy lại ca rate limiter với 0.5.0.

- `trade-offs` và `grill`: chỉ lời bảo thôi hỏi hay bảo agent tự chọn mới là dừng hỏi; "ok, làm tiếp đi" chỉ là "ok", nên thẻ vẫn cần chữ cái.
- Flow tính năng: trước câu trả lời cuối, agent đọc tên từng test đã thêm; hành vi nào một test ghim mà người dùng chưa thấy trước khi build thì vào Not asked.
- README: kết quả lần chạy lại với 0.5.0.

## 0.5.0

4/11/2026, sau khi đối chiếu với một bài viết về giữ tư duy phản biện khi dùng AI, có đánh giá độc lập của Claude Fable 5.1.

- Câu trả lời cuối của mọi flow đặt bằng chứng trước tóm tắt. Tính năng: Not asked, Evidence, Open, Changed, Choices, Door. Sửa bug: Evidence, Cause, Guard. Điều tra: Evidence, Not checked, Answer. Thay đổi nhỏ: Evidence, Change.
- `prove`: bằng chứng là output thô, mỗi tệp mang tên commit nó chạy trên, và phải từ commit được báo; dòng kết luận đứng sau bằng chứng và ghi ai kiểm trước. Flow tính năng chứng minh lại sau các commit sửa của review.
- `trade-offs`: thẻ phương án không nhận "ok", người dùng gõ chữ cái; hệ quả suy ra từ một lựa chọn còn cách hiểu khác là một lựa chọn riêng. `grill` theo cùng luật cho thẻ.
- Not asked tính cả hành vi suy ra từ một luật đã chốt khi luật còn cách hiểu khác.
- `docs/WORKFLOW.md`: thói quen hai dòng của bạn, thứ tự đọc kết quả mới, và ví dụ về bằng chứng lệch commit.

## 0.4.0

3/11/2026.

- Đổi tên bộ từ groundwork thành `work`: lệnh `/work:<skill>`, plugin và marketplace `work`, thư mục giải nén `work/`, thư mục trạng thái chạy `.work/`. Tên các skill giữ nguyên. Cách gỡ bản cũ ở README, mục Đổi từ groundwork.

## 0.3.1

2/11/2026.

- `docs/WORKFLOW.md`: hướng dẫn dùng bộ trong quy trình code với AI, theo từng loại việc, kèm cách trả lời agent, ví dụ rate limiter, phần phỏng vấn AI coding và bảng gỡ rối. README trỏ tới nó.

## 0.3.0

31/10/2026, cập nhật theo mattpocock/skills 1.3.2 và pstack 0.15.36.

- Mọi skill có subagent dặn mở subagent với ngữ cảnh mới, không fork cuộc trò chuyện (Matt #1341).
- Mẫu tracker GitHub và GitLab: chỉ mở issue vào repo của người dùng, kiểm repo đích trước issue đầu tiên của phiên; GitHub có lệnh đếm blocker còn mở. `setup` kiểm repo truy cập được trước khi ghi tracker, và đề nghị đổi tên CONTEXT.md cũ (Matt #1169, #1228).
- `code-review`: phát hiện của trục Risk phải được chứng minh bằng một lần chạy; điều không chạy được nằm ở Unproven, không cao hơn Consider (pstack `interrogate`).
- `away`: thử lại worker theo nguyên nhân, bỏ đơn vị sau hai lần; một kết luận chỉ áp cho một commit; báo cáo lấy trạng thái pull request trực tiếp từ forge (pstack `orchestrate`).
- `start`: câu trả lời đầu nêu mục tiêu bằng lời của agent và thay đổi nhỏ nhất đủ đáp ứng (pstack `in-your-own-words`).
- `prove`: con số đo được cần số lần chạy, độ dao động, thứ giới hạn nó, và kết quả làm đổi quyết định viết ra trước khi đo (pstack `principle-explain-the-number`).

## 0.2.0

29/10/2026, sau phản hồi khi dùng thật.

- `grill`: vòng 1 chốt hàng rào phạm vi; mỗi vòng tối đa ba câu, câu khó đảo ngược nhất trước, rồi chờ trả lời; điều ngoài hàng rào vào danh sách Parked thay vì bị hỏi; lựa chọn một dòng và sự thật tạm giả định gom vào bản tóm tắt cuối, duyệt một lần bằng "ok"; xong khi mọi quyết định trong hàng rào đã được trả lời hoặc nằm trong bản tóm tắt cuối, thay cho "đi hết mọi nhánh". Sửa lỗi từ vòng 2 hỏi quá nhiều và lan ra ngoài phạm vi.
- Skill mới `trade-offs` (model-invoked): mọi lựa chọn kỹ thuật có từ hai cách làm được đưa cho người dùng chọn, dạng thẻ có bảng trade-off hoặc một dòng, tối đa ba thẻ và tám dòng mỗi tin nhắn. Sửa lỗi agent tự chọn giải pháp, như Lua script cho rate limiter nhiều pod.
- `start`: flow tính năng có bước hỏi lựa chọn kỹ thuật trước khi code, và mục Choices trong câu trả lời cuối; flow sửa bug và điều tra nạp `trade-offs` khi có nhiều cách làm; flow thay đổi nhỏ có bước đầu hỏi lựa chọn, và chuyển sang flow tính năng khi gặp lựa chọn cần thẻ.
- `code-review`: trục Spec tính một lựa chọn kỹ thuật không ai chốt là làm thừa; trong lần chạy vắng mặt, mặc định đã ghi trong decision log được tính là đã chốt.
- `away`: lựa chọn thấy trước được hỏi lúc viết hợp đồng; lựa chọn gặp giữa chừng đi theo `trade-offs`, và đơn vị bị chặn bởi cửa một chiều bị bỏ khỏi lần chạy thay vì lặp lại; brief của worker có trường CHOICES, dòng báo cáo `choices made`, và mỗi dòng đó vào decision log.
- `spec`: mục Decisions ghi phương án đã chọn và phương án bị loại.
- Câu trả lời cuối của flow tính năng có mục Not asked; `glossary` hỏi một lần trước khi tạo GLOSSARY.md hay `docs/adr/` ở repo chưa có.
- Mỗi skill chỉ-người-gọi mở đầu bằng một câu tự canh, vì Gemini CLI, OpenCode và Amp bỏ qua `disable-model-invocation`; `scripts/check.py` kiểm câu này.

## 0.1.0

Bản đầu, 26/10/2026.

- 15 skill theo luật số 0 và lộ trình 15 bước: 9 lệnh chỉ chạy khi gọi (`setup`, `start`, `create-verify`, `retro`, `spec`, `tickets`, `handoff`, `away`, `formal-verify`) và 6 kỷ luật model-invoked (`grill`, `glossary`, `tdd`, `prove`, `code-review`, `write-skill`).
- Đóng gói cho Claude Code, Codex và Copilot qua `.claude-plugin/`, cho Pi qua `package.json`, cho các agent khác qua skills.sh. Đã cài thử trên cả năm.
- `scripts/check.py`: frontmatter đọc chặt như YAML thật, tên trùng thư mục, hai cờ gọi khớp nhau và là chữ trần, link không ra khỏi thư mục skill, link và anchor trong README và docs, skill được nạp phải là model-invoked, bản chép dùng chung không lệch nguồn, giấy phép trong từng skill, manifest đủ skill, phiên bản khớp, mỗi skill một trang docs.
- `scripts/harness-check.mjs`: nạp bộ bằng Pi và Codex thật, kiểm mỗi harness cho model thấy đúng 6 skill model-invoked.
- CI chạy hai script trên cùng `claude plugin validate`, với phiên bản harness được ghim.
- Mỗi skill một trang trong `docs/skills/`, một bộ prompt mẫu trong `eval-prompts/`, và một `LICENSE.md`.
- An toàn: không skill nào checkout, stash, restore hay reset cây làm việc; lần cố ý làm hỏng để thử một phép kiểm đi theo `references/safe-break.md`. Commit luôn chạy hook.
- Ticket "xong" (đã commit, VERIFIED, tính cho frontier) tách khỏi "đóng" (khi commit lên nhánh mặc định), để frontier không bị kẹt và không đóng issue cho code chưa merge.
