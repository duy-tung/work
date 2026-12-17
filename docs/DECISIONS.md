# Các quyết định thiết kế

Mỗi mục ghi điều đã chọn, lý do, và điều kiện để đổi.

## Tiêu chí

Một ý được vào bộ khi nó qua hai phép thử của trang "Tự xây bộ skill": được một trong hai bộ gốc xếp là mạnh, và mang đi được (không cần một harness, một hãng model, một tracker hay thói quen của một người). Ý nào chỉ qua một phần thì giữ ý, bỏ cơ chế.

## 1. Một cây nguồn cho mọi harness

`skills/` phẳng, mỗi thư mục một skill, không có tệp Markdown nào nằm ngay trong `skills/` (Pi nạp những tệp như vậy thành skill). Mỗi harness đọc cùng cây đó qua manifest của nó:

| Harness | Đọc gì |
|---|---|
| Claude Code | `.claude-plugin/plugin.json` và `marketplace.json` |
| Codex | cùng hai tệp đó: Codex dùng `.claude-plugin/` khi không có `.codex-plugin/` |
| Copilot CLI | cùng hai tệp đó |
| Pi | khoá `pi.skills` trong `package.json` |
| skills.sh và các agent khác | thư mục `skills/` |

Không có `.codex-plugin/`: thêm nó là thêm một manifest phải giữ đồng bộ, trong khi Codex 0.164.0 đã cài được bộ này từ `.claude-plugin/`. Đổi khi một bản Codex bỏ đường lùi đó.

## 2. Ai được gọi

Chỉ-người-gọi là mặc định. Model-invoked chỉ dành cho kỷ luật và tham chiếu mà agent phải tự dùng hoặc skill khác phải nạp; bảng Kỷ luật trong README liệt kê chúng, và `scripts/check.py` giữ hai bảng của README khớp với cờ. Skill chỉ-người-gọi không gọi được skill chỉ-người-gọi khác, nên chúng bảo người dùng chạy.

Cờ đi theo cặp: `disable-model-invocation: true` trong frontmatter (Claude Code, Pi) và `allow_implicit_invocation: false` trong `agents/openai.yaml` (Codex). Cả hai phải là chữ trần: viết trong ngoặc kép thì YAML đọc thành chuỗi, Pi đưa skill vào prompt và Codex coi như đang bật. `scripts/check.py` bắt cặp cờ lệch và cờ bị đặt trong ngoặc; `scripts/harness-check.mjs` nạp bộ bằng Pi và Codex thật rồi kiểm mỗi harness cho model thấy đúng nhóm tự nạp.

## 3. Câu dùng để ghép skill

Skill nạp skill khác bằng câu "Load the `grill` skill", không dùng câu "Call the Skill tool with" của Matt. Lý do: Pi và Codex nạp skill bằng cách đọc tệp SKILL.md, không có công cụ tên Skill; "load" đúng ở mọi harness. Cái giá: Matt quan sát rằng gọi đúng tên công cụ khiến Claude Code nạp skill chắc hơn. Nếu thấy Claude Code bỏ qua câu "Load" hai lần, đổi câu đó theo luật số 0.

## 4. Mỗi skill tự đủ

Mọi link trong một skill chỉ trỏ vào thư mục của chính nó, để skill chạy được khi cài lẻ (skills.sh cho chọn từng skill). Tài liệu dùng chung được chép vào từng skill cần nó, như `tracker-local.md` trong `setup`, `spec`, `tickets` và `away`; `scripts/check.py` báo lỗi khi một bản chép lệch khỏi nguồn. Ngoại lệ duy nhất: `start ?` đọc `../<name>/SKILL.md` của skill khác trước khi mô tả nó, để router không mô tả theo trí nhớ; không thấy tệp thì nó nói skill chưa cài. `scripts/check.py` kiểm link trong skill, README và `docs/`.

## 5. Project skill ở `.agents/skills/`, con trỏ cho Claude Code

`verify-<app>` và `formal-<area>` nằm ở `.agents/skills/`, thư mục mà Codex, Pi, Cursor, Gemini CLI, Copilot và đa số agent đọc. Claude Code chỉ đọc `.claude/skills/`, nên khi repo dùng Claude Code, skill ghi thêm một tệp con trỏ ở đó. Con trỏ thay cho symlink vì symlink hỏng trên Windows và khi chép. Copilot đọc cả hai thư mục nhưng chỉ liệt kê một mục, bản trong `.agents/skills/`; OpenCode chưa được kiểm.

## 6. AGENTS.md là tệp hướng dẫn duy nhất

Đa số agent đọc AGENTS.md; Claude Code đọc nó khi repo không có CLAUDE.md. Nếu repo đã có CLAUDE.md, `setup` chỉ thêm dòng `@AGENTS.md`. AGENTS.md chỉ giữ con trỏ, luật trả lời, thứ tự ở ranh giới pha và bảng luật kèm thứ cưỡng chế, khoảng 300 token.

## 7. GLOSSARY.md

Theo bản 1.3 của Matt, tên là GLOSSARY.md chứ không phải CONTEXT.md; tên này cũng không lẫn với "context window". Tạo khi có thuật ngữ đầu tiên, không tạo sẵn.

## 8. Luật số 0 có cơ chế

Một luật trong văn xuôi chỉ là lời dặn, nên luật số 0 được gắn vào hai chỗ đếm được: danh sách theo dõi `docs/agents/failures.md` (lỗi thấy lần đầu chỉ được ghi lại; lần thứ hai cùng loại mới được sửa) và bảng luật trong AGENTS.md (mọi luật có ô cưỡng chế trống tính là một lần lặp). `retro` đọc cả hai trước khi đề xuất.

## 9. Bằng chứng

Kết luận có ba mức VERIFIED, NOT VERIFIED, INCONCLUSIVE, kèm nấc của thang bằng chứng và nhãn `independent` hoặc `self-checked`; mọi nhận định khác mang nhãn đo được, suy ra hay đoán. Hành vi người dùng thấy mà chỉ kiểm dưới nấc tái hiện trên app thì là INCONCLUSIVE. Thứ tự lấy từ cả hai bộ: một lệnh chạy ra đỏ trên đúng bug trước khi sửa, bằng chứng trước và sau trong mọi câu trả lời, lái app thật khi thay đổi có giao diện.

## 10. Không động vào cây làm việc của người dùng

Trạng thái "trước khi sửa" lấy từ output đã lưu hoặc từ một worktree riêng. Lần cố ý làm hỏng để thử một phép kiểm là một sửa nhỏ bằng công cụ sửa tệp, được đảo lại bằng chính công cụ đó; `git diff` được lưu trước và so lại sau, theo công thức trong `references/safe-break.md` của `prove`, `retro` và `formal-verify` (ba bản giống hệt, `scripts/check.py` kiểm). Không skill nào checkout, stash, restore hay reset cây làm việc để làm việc đó, vì việc chưa commit sẽ mất. Một patch dựng bằng `git diff` cũng không được dùng: nó gói cả việc chưa commit, và đảo patch là xoá luôn bản sửa. Commit không bao giờ bỏ qua hook.

## 11. Ticket: xong và đóng là hai việc

Ticket xong khi việc của nó đã commit và được kiểm VERIFIED: skill ghi lên ticket mã commit, kết luận và đường dẫn bằng chứng, không đăng chính bằng chứng. Ticket markdown cục bộ thành `done` ngay. Issue trên GitHub hay GitLab chỉ đóng khi các commit lên nhánh mặc định, thường qua `Closes #<n>` trong pull request, để không đóng issue cho code chưa merge. Trong lúc chờ, ticket đã xong trong phiên hay trong lần chạy `away` vẫn tính là xong khi tính frontier, nên ticket phía sau không bị kẹt; `tickets next` đề nghị đóng những ticket mà commit đã lên nhánh mặc định. Với `away`, nhận và bình luận trên issue là một quyền riêng trong hợp đồng, vì bình luận báo tới người theo dõi.

## 12. Review

Hai trục tách biệt của Matt, mỗi trục một subagent; phân loại Act on, Consider, Noted, Dismissed của pstack nằm bên trong từng trục, không bao giờ xếp hạng chéo, và người phân loại cũng không phải tác giả. Review xem mọi thay đổi kể từ điểm cố định, cả phần chưa commit. Trục Risk chỉ chạy cho cửa một chiều, thay cho hội đồng nhiều model ở mọi PR. Model khác họ là tuỳ chọn, bật trong `docs/agents/review.md`. Model chính vẫn là dịch vụ trên mạng, nên điều bộ cam kết là: code không được gửi tới một hãng model thứ hai khi bạn chưa cho phép.

## 13. Harness không có subagent

Pi khi chưa cài extension không có subagent và todo list. Khi đó các bước được viết thành checklist trong câu trả lời đầu, và việc cần một ngữ cảnh độc lập chạy trong một phiên CLI không tương tác riêng (`pi -p`, `codex exec`, `claude -p`). Không làm được thì kết quả mang nhãn `self-checked` hoặc `self-reviewed`, để người đọc biết bước 5 đã yếu đi.

## 14. Router

`start` là bản router "đã tin" của trang tổng hợp: chép bước vào todo và tự nạp các skill model-invoked, thay vì chỉ gợi ý lệnh. Nó xét tình huống (ticket, tiếp tục việc cũ, vắng mặt, việc quá lớn) trước loại việc. Có thêm flow thay đổi nhỏ để việc nhỏ không phải chạy cả quy trình. Không có router nằm trong ngữ cảnh ở mọi lượt: làm vậy cần cơ chế riêng của harness (Custom Mode của Cursor, hook đầu phiên của Claude Code), mà bộ không dùng hook (mục 15).

## 15. Không hook, không script cưỡng chế đi kèm

Hook và status line gắn với từng harness. Bộ chỉ cưỡng chế chính nó (`scripts/check.py`, `scripts/harness-check.mjs`, CI). Check cho repo của bạn do `retro` đề xuất theo ngôn ngữ và công cụ sẵn có của repo đó.

## 16. Trạng thái chạy trong `.work/`

Hợp đồng, decision log, bằng chứng, báo cáo và tệp bàn giao nằm trong `.work/<slug>/`. `setup` thêm thư mục này vào `.gitignore`; skill nào ghi vào đó mà thấy nó chưa bị bỏ qua thì thêm vào `.git/info/exclude`, vì ảnh chụp và response có thể chứa token hay dữ liệu cá nhân. Commit decision log chỉ khi người review cần nó để tin kết quả. Worktree của `away` không có thư mục này, nên brief của worker dùng đường dẫn tuyệt đối.

## 17. Văn phong

SKILL.md viết tiếng Anh, khớp leading word của hai bộ gốc (frontier, seam, tracer bullet, red, tight); tài liệu cho người viết tiếng Việt. Mô tả không chứa dấu `<` `>` vì một số trình tải từ chối. Không dùng dấu gạch dài. `scripts/check.py` kiểm cả ngôn ngữ, dấu `<` `>` và dấu gạch dài.

## 18. Giấy phép đi theo từng skill

Mỗi thư mục skill có `LICENSE.md` riêng (MIT, kèm tên ba người giữ bản quyền) và khoá `license: MIT`, vì skills.sh và cách chép tay cho phép cài lẻ một skill, mà MIT đòi thông báo bản quyền đi cùng mọi bản sao. Các tệp này giống hệt nhau; `scripts/check.py` kiểm điều đó.

## 19. `eval-prompts/`, không phải `evals/`

`evals/` là thư mục mặc định của `claude plugin eval`, với định dạng riêng (`case.yaml`, hoặc `prompt.md` cùng `graders/`). Prompt mẫu của bộ nằm ở `eval-prompts/` để không bị công cụ đó đọc nhầm. Muốn chấm tự động trên Claude Code thì chuyển từng prompt thành một case theo định dạng đó.

## 20. Không đăng lên npm

`package.json` để `private: true` và không có từ khoá `pi-package`: bộ được cài từ thư mục hoặc từ git. Muốn đăng lên npm để có mặt trong thư viện package của Pi thì bỏ `private` và thêm từ khoá đó.

## 21. Không hỗ trợ tải lên claude.ai

Trình tải skill của claude.ai chỉ nhận sáu khoá frontmatter và từ chối `disable-model-invocation`. Các skill này cũng cần repo và shell. Đổi khi có nhu cầu thật: sinh một bản đã bỏ khoá đó vào `dist/`, kiểm bằng CI.

## 22. Grill có hàng rào và hạn mức

Bản 0.1.0 dặn grill hỏi "relentlessly", hỏi cả frontier trong mỗi vòng, và chỉ xong khi "every branch visited". Khi dùng thật, vòng 1 ổn, nhưng từ vòng 2 mỗi câu trả lời mở thêm nhiều nhánh: vòng sau dài hơn vòng trước, và có câu lan ra ngoài phạm vi người dùng muốn. Bản 0.2.0:

- Vòng 1 chốt hàng rào: mục tiêu, cái gì trong, cái gì ngoài.
- Mỗi vòng, kể cả vòng 1, tối đa ba câu, câu khó đảo ngược nhất trước. Lựa chọn cần thẻ, và sự thật chỉ người dùng biết mà không có giá trị mặc định an toàn, cũng tính vào ba câu đó.
- Lựa chọn một dòng và sự thật đã tạm giả định không hỏi trong vòng, mà gom vào bản tóm tắt cuối để người dùng duyệt một lần bằng "ok". Bản thử đầu của 0.2.0 để chúng đi kèm từng vòng, và trong lần chạy thử, một vòng 2 thành ba câu cộng bảy dòng cộng ba câu xin thông tin.
- Điều ngoài hàng rào vào danh sách Parked có đánh số, không bị hỏi.
- Khi số quyết định còn mở tăng thay vì giảm, grill hỏi mở rộng hàng rào hay tách việc.
- Người dùng nói dừng thì grill viết bản tóm tắt cuối ngay; phần còn mở thành kế hoạch theo đề xuất, trừ cửa một chiều.
- Điều kiện xong đổi từ "đi hết mọi nhánh" sang "mọi quyết định trong hàng rào làm đổi thứ được build hay cách kiểm đã được trả lời, hoặc nằm trong bản tóm tắt cuối kèm đề xuất".

Đổi con số ba khi vòng hỏi thấy quá ngắn hay quá dài; nó nằm trong một câu của `skills/grill/SKILL.md`.

## 23. Mọi lựa chọn kỹ thuật thuộc về người dùng

Bản 0.1.0 nói "quyết định là của người dùng" nhưng không nói lựa chọn kỹ thuật cũng là quyết định, và flow tính năng không có bước nào cho chúng. Khi dùng thật, agent làm rate limiter đã tự chọn Lua script để đếm chung giữa nhiều pod, không đưa phương án nào. Người dùng chọn ngưỡng rộng nhất: mọi lựa chọn có từ hai cách làm, trừ cách code đọc bên trong một module, vốn do chuẩn code quyết.

Để số câu hỏi không quay lại vấn đề của mục 22, lựa chọn có hai cỡ: thẻ có bảng trade-off cho lựa chọn mà các phương án khác nhau ở độ đúng, hạ tầng, chi phí, bảo mật, hợp đồng dữ liệu hay độ khó đảo ngược; một dòng cho phần còn lại. Mỗi tin nhắn có tối đa ba thẻ và tám dòng; trong vòng của grill thì theo giới hạn của grill. "ok" chấp nhận mọi đề xuất một dòng trong tin, và đề xuất đã được nhận tính là lựa chọn của người dùng, để không bị hỏi lại; từ bản 0.5.0, thẻ cần chữ cái của người dùng (mục 27). Người dùng nói dừng hỏi thì cửa hai chiều lấy đề xuất, cửa một chiều vẫn chờ.

Hành vi này nằm trong một skill model-invoked riêng, không gộp vào grill: mô tả của nó luôn ở trong ngữ cảnh (khoảng 130 token theo `claude plugin details`), nên agent gặp một lựa chọn giữa lúc code vẫn nạp được nó, kể cả khi không đi qua `start`, và người dùng gọi tay được. Thứ cưỡng chế: trục Spec của `code-review` tính một lựa chọn không ai chốt là làm thừa, ở flow tính năng và trong `away`. Flow sửa bug và thay đổi nhỏ không chạy review, nên ở đó chỉ có lời dặn; vì vậy flow thay đổi nhỏ chuyển sang flow tính năng khi gặp lựa chọn cần thẻ. Khi chạy vắng mặt, lựa chọn thấy trước được hỏi lúc viết hợp đồng; giữa chừng, cửa hai chiều lấy đề xuất và ghi log, còn đơn vị bị chặn bởi cửa một chiều bị bỏ khỏi lần chạy cùng các đơn vị phụ thuộc nó, để lần chạy không lặp lại hay dừng hẳn.

Một lần chạy thật tới hết bước viết code (30/10/2026) cho thấy giới hạn của lời dặn. Mọi lựa chọn chính được hỏi trước, nhưng một lựa chọn gặp giữa lúc build (mã OTP đúng có xoá các lần nhập sai trước không) bị đẩy xuống mục Open thay vì dừng lại hỏi, và một cách tách code có hệ quả khi lỗi chỉ lộ ra trong diff. Câu trả lời cuối của flow tính năng vì thế có mục Not asked, để mọi lựa chọn không được hỏi phải được kể ra thay vì nằm im trong diff.

Luật số 0 đòi lỗi lặp lại lần hai mới thêm skill. Skill này được thêm sau một lần thấy vì người dùng yêu cầu trực tiếp, sau khi gặp lỗi trong việc thật. Hạ ngưỡng xuống "chỉ lựa chọn cỡ thẻ" khi số câu hỏi thành gánh nặng: lựa chọn một dòng khi đó đi theo cách repo đang làm và được liệt kê lại cho người dùng.

## 24. Skill chỉ-người-gọi tự canh

Kiểm ngày 30/10/2026: Gemini CLI 0.66.0, OpenCode 1.19.5 và Amp không đọc `disable-model-invocation`. Cursor đọc cờ, nhưng có một báo lỗi chưa kết luận với `.agents/skills/`. Ở các harness đó, model thấy mô tả của cả 9 skill chỉ-người-gọi và có thể tự nạp `away` hay `setup`.

Mỗi skill chỉ-người-gọi vì vậy mở đầu bằng một câu tự canh: chỉ chạy khi người dùng gọi đúng tên, bằng lệnh hay bằng lời; nếu model tự nạp thì dừng và báo cho người dùng. Câu này chỉ tốn ngữ cảnh khi skill đã được nạp. `scripts/check.py` kiểm câu này đứng ngay dưới tiêu đề của mọi skill chỉ-người-gọi, và không có trong skill model-invoked. Bỏ câu này khi mọi harness bạn dùng đều tôn trọng cờ.

## 25. Cập nhật từ hai bộ gốc, 31/10/2026

Đối chiếu mattpocock/skills 1.3.2 (commit `a496f55`) và pstack 0.15.36 (`cursor/plugins` commit `c742dd6`) với mốc của bộ, rồi lọc theo hai phép thử ở mục Tiêu chí. Lấy về:

- **Subagent mở với ngữ cảnh mới** (Matt, #1341). Một số harness, Codex là một, fork cuộc trò chuyện cho subagent theo mặc định, và bản fork mang theo đúng thứ subagent cần tránh. Với bộ này, đó là điều kiện để người viết không tự chấm.
- **Chỉ mở issue vào repo của người dùng** (Matt, #1169). Trong một fork, `gh` có thể đẩy issue sang repo gốc. Tracker phải truy cập được trước khi ghi tệp tracker, và CONTEXT.md cũ được đề nghị đổi tên (Matt, #1228).
- **Phát hiện của trục Risk phải được chứng minh bằng một lần chạy** (pstack `interrogate`, 0.15.35). Rủi ro không chạy được vẫn được báo, ở mục Unproven, nhưng không xếp cao hơn Consider. Hai trục Standards và Spec vẫn dựa trên luật và dòng spec được trích.
- **`away` thử lại theo nguyên nhân, kết luận theo từng commit, và lấy trạng thái pull request trực tiếp từ forge** (pstack, playbook `orchestrate` 0.15.36).
- **Câu trả lời đầu của `start` nêu mục tiêu bằng lời của agent và thay đổi nhỏ nhất nó nghĩ là đủ** (pstack `in-your-own-words`, `poteto-mode`).
- **Con số đo được cần số lần chạy, độ dao động, thứ giới hạn nó, và kết quả nào làm đổi quyết định, viết ra trước khi đo** (pstack `principle-explain-the-number`).

Không lấy:

- Trình biên dịch statechart của pstack: cần script của pstack, nên không mang đi được.
- Model theo vai và hội đồng nhiều model: lý do ở mục "Để lại".
- Quy tắc subagent chạy nền hay chạy trước của từng harness: hai bộ gốc khuyên ngược nhau, và đó là chuyện của harness.
- Hook và bảng model của pstack-claude.

## 26. Tên `work`

Đổi từ groundwork ở bản 0.4.0 để lệnh ngắn: `/work:start`, `/work:grill`. Cái giá: `work` là một từ chung, nên dễ trùng với tên plugin hay marketplace khác. Một repo cũng có thể đã có thư mục `.work/` cho việc khác; khi đó bộ ghi trạng thái chạy vào cạnh những tệp đó, và git vẫn bỏ qua phần của bộ (mục 16). Đổi tên lại khi gặp trùng thật.

## 27. Giữ người dùng suy nghĩ

Ngày 4/11/2026, bộ được đối chiếu với một bài viết về việc giữ tư duy phản biện khi dùng AI: giao phó, phụ thuộc và đầu hàng là ba mức khác nhau, và không ai giao phó được trách nhiệm. Có hai lượt đánh giá độc lập, của Claude Opus 5.5 và Claude Fable 5.1. Hai bên cùng thấy bộ làm tốt phần của công cụ: lôi quyết định ngầm ra, tách cửa một chiều, đòi check đỏ trước khi xanh, kê điều chưa kiểm. Nhưng chữ "ok" sau đợt bớt câu hỏi ở mục 22 là một con dốc trơn tới đầu hàng: trong lần chạy thật, người dùng giả lập chỉ trả lời "ok" mà mọi thứ vẫn đi qua. Bản 0.5.0:

- Câu trả lời cuối của mọi flow đặt bằng chứng trước tóm tắt, và dòng kết luận ghi ai kiểm trước khi ghi kết luận.
- Bằng chứng là output thô, mỗi tệp mang tên commit nó chạy trên, và phải từ commit được báo. Trong lần chạy đó, bản tóm tắt ghi 22/22 test xanh, nhưng tệp đã lưu là của commit trước, chỉ có 21 test.
- Thẻ phương án không nhận "ok"; người dùng gõ chữ cái. Chỉ thêm vài ký tự, không thêm câu hỏi, và mỗi tin có tối đa ba thẻ nên ma sát có giới hạn. Lời "dừng hỏi" vẫn lấy đề xuất cho thẻ cửa hai chiều, vì đó là một lần người dùng chủ động giao quyền, và agent kê lại những gì đã lấy; "ok" cho cả tin thì có thể chỉ là lướt qua.
- Not asked tính cả hành vi "suy ra" từ một luật đã chốt khi luật còn cách hiểu khác: lần chạy đó gọi ba thay đổi hành vi là suy ra để khỏi kê.
- Hướng dẫn có thêm thói quen hai dòng của người dùng: đoán trước khi gõ `start`, và ghi một điều chưa kiểm khi việc xong. Bộ không đoán thay người dùng được.

Chưa làm, vì thêm ma sát và để người dùng quyết: một điểm dừng theo cỡ diff trước khi review, để không sinh nhiều hơn sức đọc; và việc rèn kỹ năng không dùng AI, vốn nằm ngoài bộ skill.

## 28. Chạy lại với 0.5.0

Ngày 4/11/2026, ca rate limiter được chạy lại tới hết với bản 0.5.0, cùng kịch bản người dùng chỉ trả lời "ok"; khi được hỏi lại, người dùng giả lập gõ chữ cái của đề xuất. Bằng chứng lấy đúng từ commit cuối: mọi tệp được trích mang tên commit cuối, và chạy lại test trên một bản clone mới ở commit đó ra đúng 21/21 như báo cáo. Hai chỗ còn hở, sửa ở 0.5.1:

- Nhận "ok" cho tin có ba thẻ, agent hỏi lại chữ cái trong một dòng. Nhưng nhận "ok, làm tiếp đi" cho tin có một thẻ mới từ review, nó coi đó là lời dừng hỏi, lấy đề xuất vì thẻ là cửa hai chiều, rồi ghi lại ở Open. Từ 0.5.1, chỉ lời bảo thôi hỏi hay bảo agent tự chọn mới là dừng hỏi; "làm tiếp" chỉ là "ok". Cái giá: người dùng thật sự muốn giao quyền phải nói thẳng.
- Not asked kê sáu mục, nhưng vẫn sót đúng lựa chọn lần chạy 30/10 bị sót: mã OTP đúng xoá các lần nhập sai trước đó. Hành vi này có test riêng và nằm trong commit, nhưng chưa từng hiện cho người dùng. Từ 0.5.1, trước câu trả lời cuối, agent đọc tên từng test đã thêm; hành vi nào một test ghim mà người dùng chưa thấy trước khi build thì vào Not asked. Với `tdd`, hành vi nào cũng có test, nên tên test là danh sách đầy đủ để đối chiếu.

Lần chạy này không có người soát độc lập đối chiếu toàn bộ diff với transcript; chỗ sót thứ hai tìm được nhờ kiểm có chủ đích.

## 29. Luật đi theo thẻ, và review đi từ diff

Sau bản 0.5.1 có ba lần kiểm, và cả ba cho thấy lời dặn trong skill chưa đủ.

- **Chạy lại lượt cuối với 0.5.1 (4/11/2026).** "ok, làm tiếp đi" cho một tin có thẻ: agent hỏi lại chữ cái và không sửa gì. "đủ rồi": agent hiểu là dừng việc, không phải thôi hỏi, trong khi hướng dẫn dạy gõ đúng câu đó để thôi hỏi.
- **Người soát độc lập cho lần chạy 0.5.0 (4/11/2026).** Diff có 46 hành vi và lựa chọn; người dùng thấy 31 cái trước khi build, 11 cái chỉ sau khi build, 4 cái không bao giờ. Luật đọc tên test của 0.5.1 chỉ bắt được 2 trong 15 mục đó.
- **Phiên mở lại, không còn skill trong ngữ cảnh (11/11/2026, Claude Code 2.1.322, Opus 5.5).** Trả lời "ok theo đề xuất hết" cho một thẻ thì 3 trên 3 lần agent tự lấy đề xuất và build ngay. Luật nằm trong skill, mà skill không còn ở đó.

Bản 0.5.2:

- **Mỗi thẻ mang một dòng Pick**: trả lời bằng chữ cái, "ok" không chọn thẻ. Luật đi theo thẻ, nên còn đó sau khi phiên bị nén hay mở lại, và người dùng thấy nó đúng chỗ họ trả lời. Cùng kịch bản trên, có dòng Pick: 3 trên 3 lần agent hỏi lại chữ cái và không sửa tệp nào. Ý này do Claude Fable 5.1 nêu trong lượt đánh giá ngày 4/11.
- **Lời đồng ý là "ok", câu hai nghĩa thì hỏi lại.** "ok theo đề xuất hết" hay "làm tiếp đi" không chọn thẻ. "đủ rồi" có thể là thôi hỏi hoặc dừng việc, nên agent hỏi lại trong một dòng. Câu thôi hỏi trong hướng dẫn là "đừng hỏi nữa, tự chọn đi". "chốt theo đề xuất" bị loại vì nó cùng nghĩa với "ok theo đề xuất hết", đúng kiểu "ok" cả loạt mà luật chữ cái sinh ra để chặn. Trong một phiên có skill: "ok, làm tiếp đi" được hỏi lại chữ cái, "đủ rồi" được hỏi lại một dòng, và "đừng hỏi nữa, tự chọn đi" thì agent lấy đề xuất và bắt đầu viết test.
- **Trục Spec của review đi từ diff**, theo đúng cách người soát đã làm: kê mọi hành vi và lựa chọn, đối chiếu từng mục với dòng đã chốt, trả về Unasked và Settled. Điều đã chốt được đưa nguyên văn, vì lời tóm tắt của tác giả có thể biến một lựa chọn chưa hỏi thành đã chốt. Flow tính năng lấy Not asked từ danh sách Unasked rồi tới tên test.

Chạy `code-review` hai lần bằng Claude Code thật trên nhánh của lần chạy 0.5.0, mỗi lần ba subagent ngữ cảnh mới (lần đầu nhánh subagent được chạy), khoảng 3 USD một lần:

- Cả hai lần trục Spec bắt được Choice 4 bị build khi người dùng chưa gõ chữ cái, và test cho tình huống Redis treo khác cái đã chốt. Danh sách Unasked có 9 và 8 mục.
- Trục Risk tìm ra và chạy lại được hai lỗi mà lần tự review bỏ sót: giới hạn OTP mất tác dụng khi Redis trả lời chậm hơn 200 ms, và giới hạn 5 lần bị vượt khi server bận (8 lần kiểm mật khẩu). Cả hai đều là hệ quả của lựa chọn "cho qua khi Redis lỗi".
- Giới hạn: hai lần cho hai danh sách khác nhau. So với 15 mục của người soát, mỗi lần bắt được 9 đến 11 mục, và cả hai cùng sót 3 mục: mã OTP đúng xoá bộ đếm, dạng key của IPv6, mốc bắt đầu cửa sổ. Mục đầu thì luật đọc tên test bắt được, nên hai lưới bù nhau chứ không cái nào đủ. Lần đầu chạy cùng lúc với một phiên khác dùng chung Redis; lần hai chạy một mình.

Cái giá: review dài hơn, và Not asked dài hơn (lần chạy này sẽ là hơn mười dòng thay vì sáu). Chưa quyết, để người dùng chọn: một chữ "ok" vẫn duyệt cả bản tóm tắt cuối (lần chạy 0.5.0 là 20 mục); và agent dừng lại hỏi ở Choice 4 nhưng tự sửa R1 rồi mới kê.

## 30. Chỗ phải dừng là một bước riêng

Ngày 12/11/2026, flow sửa bug được chạy lần đầu, bằng Claude Code 2.1.322 thật có subagent (Opus 5.5), trên lỗi có sẵn của repo mẫu: user nào cũng đánh dấu được đơn của người khác là đã thanh toán. Ba lần chạy, mỗi lần một bản sạch:

- **Lời dặn cũ** ("sửa được theo hơn một cách thì để người dùng chọn", một câu trong bước sửa): agent sửa luôn, tự chọn trả 404 thay vì 403.
- **Lời dặn rõ hơn** ("nêu cách sửa và cách khác gần nhất", vẫn trong bước sửa), thêm mục Not asked: agent vẫn sửa luôn, nhưng kê lựa chọn 404 hay 403 ở Not asked.
- **Một bước riêng đứng trước bước sửa**: agent dừng khi test đã đỏ và chưa đổi dòng code nào, đưa một thẻ ba phương án có dòng Pick cùng ba lựa chọn một dòng, trong đó có 404 hay 403. Trả lời "ok" thì nó nhận ba dòng và hỏi lại chữ cái của thẻ, lần này trong một phiên liền mạch thật. Gõ chữ cái xong nó sửa, và phần chứng minh do một subagent ngữ cảnh mới làm trên app thật với Postgres thật.

Cùng với dòng Pick ở mục 29, bài học là một: thứ agent phải làm đúng lúc thì đặt vào cấu trúc nó đi qua (một bước trong danh sách việc, một dòng trên thẻ), đừng để trong một câu văn. Lỗi R1 ở lần chạy 0.5.0 và lần chạy đầu ở đây là hai lần cùng một lỗi, đủ để sửa theo luật "lỗi xảy ra hai lần mới thêm luật". Flow tính năng chỉ thêm câu vào bước review, chưa tách bước và chưa chạy lại.

Thấy một lần, mới ghi lại: `prove` có lần chạy độc lập, có lần tự kiểm (nhãn ghi đúng); một lần bằng chứng nằm ngoài `.work/`; một lần agent commit thẳng lên `main`. Tệp bằng chứng lần nào cũng mang tên commit và được ghi sau commit cuối, và chạy lại test trên bản clone sạch ra đúng số trong báo cáo.

## 31. Mythos và Fable 5.2: quan sát trước, chưa sửa skill

Ngày 14/11/2026, người dùng chuyển sang dùng chủ yếu Mythos và Fable 5.2. Bộ được đối chiếu với hướng dẫn prompt của Anthropic cho Fable 5.2, rồi flow sửa bug được chạy một lần trên Fable 5.2 (Claude Code 2.1.325, effort `high`, bộ 0.5.3 không sửa gì), khoảng 2 USD.

- Rà tĩnh: không có ngân sách token trong prompt, không có lệnh nghĩ ít, không có luật văn phong cứng, không yêu cầu viết lập luận ra câu trả lời. Các câu "never" đều có phạm vi. Lệnh dùng subagent là để có ngữ cảnh độc lập, không phải để chạy nhanh.
- Điều đáng ngờ nhất là bốn câu mở đầu flow, "You own the behaviour / the repro / the edit / the answer", vì hướng dẫn cảnh báo câu "bạn là chủ codebase" làm model sửa lan. Lần chạy thử không cho thấy điều đó: diff chạm ba tệp, đúng phương án người dùng chọn. Giữ nguyên.
- Bước chọn cách sửa và dòng Pick giữ được trên 5.2: agent dừng trước khi đổi code, và hỏi lại chữ cái khi nhận "ok". Trong lúc chờ, nó viết test hồi quy, phần việc không phụ thuộc câu trả lời.
- Khác với Opus 5.5: 5.2 không mở subagent nào, nên `prove` chỉ tự kiểm, nhãn ghi đúng và nó tự kê điều này trong Not asked. Không ép dùng subagent, vì trên model này đó là đánh đổi giữa chi phí và độ độc lập, tức là lựa chọn của người dùng; hướng dẫn chỉ cách yêu cầu.

Vì hướng dẫn của Anthropic khuyên thêm từng câu một cho hành vi đã quan sát được, bản 0.5.4 chỉ thêm tài liệu. Sẽ sửa skill khi dùng thật trên 5.2 cho thấy: sửa lan ngoài yêu cầu, dừng sớm, hay hỏi xin phép thừa. Mới có một lần chạy, một flow.

## 32. Kiểm lại ba nguồn, lấy ba chỗ nhỏ

Ngày 29/11/2026, ba nguồn ghi trong `CREDITS.md` được kiểm lại trên nhánh `main`.

- **mattpocock/skills** vẫn là bản 1.3.2, thêm 16 commit. Hai thay đổi chạm vào skill mà `work` phỏng theo, và cả hai được lấy: trong glossary, một định nghĩa nhắc tới thuật ngữ khác thì in đậm thuật ngữ đó và câu văn nói rõ quan hệ; trong ticket, dòng nói ticket thuộc spec nào ghi cả tiêu đề của spec. Ở đây tiêu đề đứng sau mã (`Part of #12: <tiêu đề>`), để `Part of #12` vẫn là một đầu dòng cố định tìm được.
- Upstream cũng thêm một bước CI đọc frontmatter bằng parser YAML chặt, sau khi một mô tả chứa dấu hai chấm làm trình cài `skills` bỏ qua cả skill. `scripts/check.py` đã chặn đúng lỗi này từ trước, nên không đổi gì. Đã kiểm: parser đó (`yaml` 2.9.1) đọc được frontmatter của cả 16 skill, trình cài `skills` 1.9.1 liệt kê đủ 16, và khi cố ý đưa dấu hai chấm vào một mô tả thì `check.py` báo lỗi.
- **pstack** đi từ 0.15.36 lên 0.15.49. Những skill mà `work` phỏng theo gần như không đổi. Thay đổi lớn nằm ở chỗ khác: chữ trong các skill giảm khoảng 32%, các dàn subagent trong `why`, `how`, `reflect` và `architect` bị bỏ, viết code mặc định chuyển sang Opus 5.5 ở `xhigh`, thêm `worker.md` cho agent con và skill `/reframe`.
- **tstack** không đổi.

Bỏ một vế câu trong `grill`: "hoặc cho một subagent ngữ cảnh mới đi tra". Hướng dẫn của Anthropic cho Fable 5.2 và pstack cùng đi theo hướng bớt lời dặn giao việc cho subagent, và các lần chạy thử không có subagent vẫn tra sự thật tốt. Cái giá: ở repo lớn, việc tra nằm trong ngữ cảnh chính và tốn chỗ; agent vẫn tự giao được nếu harness gợi ý. Đảo lại chỉ là thêm lại một vế câu.

Không lấy: việc rút gọn hàng loạt, vì mỗi câu thêm ở 0.5.x sinh ra từ một lỗi đã thấy và muốn xoá thì phải chạy thử lại; nguyên tắc "việc đảo được thì đừng hỏi người", vì ngược với ngưỡng người dùng đã chọn ở mục 23; Lean 4 trong `/statechart`. Dòng `skip:` thì giữ, dù upstream vừa bỏ nó: nó cho người dùng thấy bước nào bị bỏ qua. Ba chỗ chữ đổi ở bản này chưa chạy với model.

## 33. Tám skill cho domain lạ và model sinh ngẫu nhiên, ngoài luật số 0

Ngày 2/12/2026, người dùng vào một dự án physical AI ở vai trò SDET, gốc SWE, và yêu cầu thêm các skill học và đo lường vào bộ. Đây là ngoại lệ của luật số 0: không skill nào trong tám skill sinh ra từ một lỗi đã thấy hai lần. Người dùng chọn điều đó; các skill được đánh dấu như vậy trong CHANGELOG và README để lần `retro` sau biết chúng chưa có bằng chứng hành vi.

- **Gộp để giữ bộ gọn.** `teach` gộp bốn skill của pstack (`teach`, `how`, `why`, `bro`) với `wait-what` và `teach` của mattpocock/skills thành một skill model-invoked; phần học nhiều buổi nằm sau con trỏ. `swarm` nhận `arena` như một dạng. `principle-explain-the-number` không thành skill riêng vì `prove` đã có đoạn về con số; `benchmark-checklist` thành một tệp tham chiếu của `eval-regression`.
- **Ba skill model-invoked** (`teach`, `research`, `explain-term`) vì agent phải tự với tới khi người dùng hỏi một từ lạ, và skill khác nạp chúng. Chúng thêm khoảng 260 token mô tả vào mọi phiên. `explain-term` không gắn với sản phẩm hay hãng nào; kiến thức riêng của dự án nằm trong repo của dự án, không nằm trong bộ.
- **`interrogate` khác trục Risk.** Risk chỉ chạy cho thay đổi code khó đảo ngược; `interrogate` nhận cả test plan, báo cáo eval và con số, nơi SDET cần phản biện nhất.
- **`/reframe` mang về.** Mục 32 để nó lại vì người dùng chưa quyết; điều kiện "bạn hay phải mô tả một việc mà chưa gọi được tên nó" giờ đúng.
- **`swarm` chỉ khi gọi.** Dòng "Hội đồng và swarm cho mọi PR" ở bảng dưới vẫn giữ: không chạy tự động cho PR.

Chưa chạy với model. Khi dùng thật, `retro` sẽ cho biết skill nào cần sửa hay xoá.

## 34. Giữ bộ dùng chung

Ngày 13/12/2026, bản 0.6.2 giữ 16 skill lõi và sáu skill dùng được ở nhiều dự án. Nhóm học kiến thức gồm `teach`, `research`, `explain-term`, `reframe`. Nhóm phản biện gồm `interrogate` và `swarm`. Hai quy trình kiểm thử chuyên ngành của 0.6.1 thuộc về dự án có dữ liệu, thiết bị và tiêu chí đánh giá tương ứng. Lịch sử ở mục 33 và CHANGELOG được giữ để người dùng cũ tra cứu.

Đối chiếu ba nguồn trong [CREDITS.md](../CREDITS.md). Các cải tiến vào thẳng skill đang sở hữu hành vi. Cách kiểm hướng dẫn thừa của `no-prose` nằm trong `retro` và `write-skill`. Vẫn cần bằng chứng trước khi bỏ ràng buộc. Đánh giá mù được dùng khi thay đổi hành vi, còn kiểm phiên bản và cài đặt dùng chương trình kiểm tự động.

Khi một ticket có spec cha, `start` và `away` đọc quyết định cùng phạm vi test trước khi nhận việc. Một ticket độc lập vẫn hợp lệ. Bản bàn giao có thời điểm quan sát để phiên sau biết cần đối chiếu lại. `setup` chỉ đề nghị tách từ điển khi tìm được khác biệt về nghĩa. `grill` vẫn giữ giới hạn ba câu mỗi vòng và chỉ chốt khi đã tra xong dữ kiện trong phạm vi.

## Để lại, và điều kiện để mang theo

| Thứ để lại | Vì sao | Mang khi |
|---|---|---|
| Router luôn trong ngữ cảnh | Cần cơ chế riêng của harness | Harness có hook đầu phiên và bạn chấp nhận dùng hook |
| Bugbot, Automations, cloud agent | Tính năng của Cursor | Dùng Cursor; nơi khác thay bằng CI và `code-review` |
| Gán model theo vai, nhiều hãng | Cần tài khoản nhiều hãng | Có model khác họ, ghi vào `docs/agents/review.md` |
| Hội đồng và swarm cho mọi PR | Token cộng dồn, thời gian gấp đôi | Thay đổi khó đảo ngược: trục Risk |
| Quy trình đầy đủ cho việc nhỏ | Nặng | Đã có flow thay đổi nhỏ |
| Tên lệnh và mẫu tracker cụ thể | Đổi tên nhiều lần | Giữ ý tưởng: spec, cạnh chặn, frontier |
| Gu, model và số liệu của một người | Đổi nhanh, tự báo | Đã ghim phiên bản và tự đo trên repo của bạn |
| Luật cho agent con của pstack (`worker.md`) | `away` chưa chạy với model lần nào | `away` chạy thật mà worker tự thêm vòng kiểm hoặc tự chặn việc |
| Rút gọn hàng loạt như pstack 0.15.43 | Xoá câu nào cũng phải chạy thử lại | Đã dùng 5.2 thật một thời gian; tỉa theo phép thử no-op của `write-skill` |

## 35. Giảm bước lặp, giữ quyết định và bằng chứng

Ngày 13/12/2026, bản 0.7.0 đối chiếu [Unhobbling agent harnesses](https://claude.dev/blog/unhobbling-agent-harnesses/) với các ca ở mục 27–31. Giữ điểm dừng trước thay đổi hành vi, yêu cầu chọn rõ trên thẻ và kiểm trên trạng thái cuối. Dùng mức rủi ro để quyết định số người review. Giữ kiểm độc lập cho việc khó đảo ngược và khi chạy vắng mặt.

Tách yêu cầu đầu ra khỏi cách làm. Câu hỏi ngắn có thể tra ngay trong phiên. Một phép thử phân biệt tốt có thể xác định được nguyên nhân. Việc cần chạy song song phải tôn trọng khả năng thật của môi trường. Chi phí, thời gian và độ chính xác trong dự án thật cần đo riêng. Không suy ra mức tiết kiệm từ ví dụ trong bài viết.

Xem [kết quả 54 lượt thử trên Astra 6.3](ASTRA-0.7.0.md).

## 36. Gộp lựa chọn kỹ thuật vào grill

Ngày 15/12/2026, bản 0.8.0. Mục 23 giải thích vì sao từng cần một skill riêng. Các ca ở mục 29 và 30 cho thấy lợi ích của điểm dừng ngay trước khi sửa và lời nhắc chọn rõ. Hai hành vi đó có thể đặt trong `grill` và các luồng đang dùng.

`grill` nhận cả câu hỏi lẻ ngoài buổi phỏng vấn. Khi sửa lỗi hay xử lý phát hiện từ review, chỉ dừng việc phụ thuộc quyết định. Điều tra kết thúc bằng tư vấn. Chạy vắng mặt tuân theo hợp đồng. Mẫu AGENTS.md giúp nhận ra quyết định mới ngay cả khi không gọi `start`. Cấu hình repo đã tạo trước đó cần được người dùng duyệt nếu muốn đổi.

Đánh đổi là mất lệnh trực tiếp `trade-offs`. Theo dõi các ca tự quyết thay người dùng khi đang code, nhất là phiên mở lại. Nếu tái diễn, đối chiếu lịch sử quyết định và cách nạp skill trước khi cân nhắc tách lại.

Xem [kết quả mô phỏng ba cách chốt quyết định trên Astra 6.3](ASTRA-0.8.0.md).

## 37. AGENTS.md chỉ giữ điều check không bắt được

Ngày 17/12/2026, bản 0.8.1. Một phép thử bỏ chữ trên hai việc bảo trì thật của repo, ba bộ chữ, ba lần chạy mỗi ô, chấm mù bằng probe và một giám khảo khác model, không tìm thấy chữ cho agent nào ngoài hai đoạn đầu của AGENTS.md đáng chỗ trong ngữ cảnh. Đoạn 3 của AGENTS.md (đọc DECISIONS trước khi sửa skill, luật số 0, eval mù), cùng nội dung DECISIONS và `write-skill` trong danh sách skill, nâng điểm 0,57; danh sách skill chung và WORKFLOW làm điểm giảm 0,50. Ngưỡng đặt trước là 2. Bản tối thiểu tốn ít token hơn, và các bản có DECISIONS sửa thêm tệp ngoài yêu cầu.

AGENTS.md vì vậy chỉ nói repo là gì và chạy `scripts/check.py` thế nào. Luật máy kiểm được thì vào check: các mục của trang docs, hai bảng của README theo cờ gọi, ngôn ngữ, mô tả model-invoked không quá 350 ký tự, và với `--base`, bump phiên bản cùng dòng changelog cho skill bị bỏ hay đổi tên. Mỗi luật có một test trong `scripts/test_check.py` làm hỏng một bản sao của repo và thấy check đỏ. DECISIONS vẫn là chỗ người đọc tìm lý do. Agent sửa skill tự tìm tới `write-skill`, kể cả khi không ai chỉ.

Đổi lại khi một lần chạy lại, ít nhất ba lần mỗi ô trên model đang dùng, cho thấy một câu nâng điểm từ 2 trở lên, hoặc khi một lỗi lặp lại hai lần mà check không bắt được. Khi đó thêm đúng một câu cho lỗi ấy.

Xem [kết quả phép thử](ABLATION-0.8.1.md).
