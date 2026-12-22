# work

> Hiểu nhau trước, chứng minh sau.

Bộ skill cho agent viết code, mang đi đâu cũng dùng được: Claude Code, Codex, GitHub Copilot, Pi, Cursor, Gemini CLI, OpenCode và các agent theo chuẩn [Agent Skills](https://agentskills.io). Bản **0.8.0** gồm 21 skill. Phần so sánh và chốt lựa chọn nằm trong `grill` và các luồng liên quan. Nền tảng của bộ là luật số 0 và lộ trình 15 bước của trang [Tự xây bộ skill](https://claude.ai/artifact/DVUZmLrW7r3Y8aKqixo8vh) (trang riêng của tác giả), trang gộp phần mạnh của [mattpocock/skills](https://github.com/mattpocock/skills) và [pstack](https://github.com/cursor/plugins/tree/main/pstack).

**Tên.** `work`, ngắn để gõ: `/work:start`, `/work:grill`. Bộ lo phần việc làm trước và quanh mỗi việc: hiểu nhau, một ngôn ngữ chung, một cách chứng minh, người viết không tự chấm, và biến lỗi lặp lại thành check. Bạn xây tiếp trên đó, theo luật số 0. Trước bản 0.4.0, bộ tên là groundwork; cách chuyển sang tên mới ở mục [Đổi từ groundwork](#đổi-từ-groundwork).

**Với tstack.** [tstack](https://github.com/duy-tung/tstack) là bộ đầy đủ chỉ dành cho Claude Code (38 skill, hook, status line). `work` là phần lõi gọn, chạy được trên mọi harness. Trên cùng một agent, chỉ bật một trong hai bộ: nhiều skill của chúng trùng việc nhau.

## Luật số 0

Chỉ thêm một skill hay một check khi cùng một lỗi đã xảy ra lần thứ hai, và khi hành vi cần có không ghép được từ những gì đã có. Cài cả bộ không có nghĩa là dùng cả bộ ngay: 12 trong 21 skill chỉ chạy khi bạn gọi. Pi và Codex đã được kiểm để bảo đảm chỉ 9 mô tả còn lại có mặt trong prompt mặc định. Bạn có thể bắt đầu theo thứ tự sau.

1. **Ngày đầu**: `setup` cho repo, rồi giao việc qua `start`. Tùy công việc, `start` nạp `grill`, `tdd`, `prove` hoặc `code-review`. Mặc định agent chính tự làm và kiểm chứng. Review độc lập khi được yêu cầu, có rủi ro đáng kể hoặc cần nghiệm thu vắng mặt.
2. **Khi có app để lái**: `create-verify`, để `prove` lên được nấc tái hiện trên app thật.
3. **Sau một phiên tệ**: `retro`.
4. **Khi việc vượt một phiên**: `spec`, `tickets`, `handoff`.
5. **Khi đã đủ tin để vắng mặt**: `away`.
6. **Ở chỗ lỗi đắt nhất**: `formal-verify`.
7. **Khi học một lĩnh vực mới**, hỏi thẳng để `teach` giải thích, `research` tra nguồn hoặc `explain-term` làm rõ thuật ngữ. Gọi `reframe` nếu bạn mô tả được vấn đề nhưng chưa biết nó tên gì.
8. **Khi cần phản biện**, gọi `interrogate` để tìm cách tái hiện lỗi trong một đề xuất hoặc `swarm` để thử nhiều phương án. [Quyết định 34](docs/DECISIONS.md#34-giữ-bộ-dùng-chung) giải thích phạm vi bản này.

Cách dùng theo từng loại việc, cách trả lời agent cho nhanh, một ví dụ đầy đủ, và cách dùng trong buổi phỏng vấn AI coding: [docs/WORKFLOW.md](docs/WORKFLOW.md).

## Cài đặt

Với gói ZIP đã đóng gói có thư mục `work/`, giải nén vào thư mục cha. Thay số phiên bản trong ví dụ bằng bản bạn tải.

**Nâng cấp từ bản cũ.** Nếu cài bằng ZIP, hãy sao lưu và chuyển thư mục cũ sang chỗ khác trước khi giải nén. Giải nén đè sẽ giữ lại các skill đã bỏ. Nếu cài từng skill riêng, sao lưu phần tự chỉnh rồi gỡ `trade-offs` và cập nhật `grill`, `start`, `away`, `setup`. Trên Pi, dùng `/skill:grill` để chốt một quyết định hoặc `/skill:start` để chỉ so sánh. Mở phiên mới sau khi cập nhật.

```sh
unzip work-0.8.0.zip -d ~/skills
ls ~/skills/work/.claude-plugin    # phải thấy plugin.json và marketplace.json
```

Trên Windows, giải nén vào `%USERPROFILE%\skills` rồi kiểm có `skills\work\.claude-plugin`. Finder trên macOS ẩn các thư mục bắt đầu bằng dấu chấm; dùng `ls` để kiểm.

| Harness | Cài từ thư mục | Cài từ GitHub | Cập nhật |
|---|---|---|---|
| Claude Code | `claude plugin marketplace add ~/skills/work`, rồi `claude plugin install work@work` | `claude plugin marketplace add duy-tung/work`, rồi lệnh install như bên trái | Từ thư mục: tự có hiệu lực ở phiên sau, hoặc sau `/reload-plugins`. Từ GitHub: `claude plugin marketplace update work`, rồi `claude plugin update work@work` |
| Codex | `codex plugin marketplace add ~/skills/work`, rồi `codex plugin add work@work` | `codex plugin marketplace add duy-tung/work`, rồi lệnh add như bên trái | Chạy lại `codex plugin add work@work`; từ GitHub thì chạy `codex plugin marketplace upgrade` trước |
| Copilot CLI | `copilot plugin marketplace add ~/skills/work`, rồi `copilot plugin install work@work` | `copilot plugin marketplace add duy-tung/work`, rồi lệnh install như bên trái | Từ thư mục: tự có hiệu lực ở phiên sau. Từ GitHub: `copilot plugin update work@work` |
| Pi | `pi install ~/skills/work` | `pi install git:github.com/duy-tung/work` | Từ thư mục: tự có hiệu lực ở phiên sau. Từ GitHub: `pi update git:github.com/duy-tung/work` |
| Cursor, Gemini CLI, OpenCode, Amp và các agent khác | `npx skills@1.7.4 add ~/skills/work -g -a cursor -a gemini-cli -a opencode` (thay bằng mã agent của bạn) | `npx skills@1.7.4 add duy-tung/work -g -a <agent>` | `npx skills@1.7.4 update -g` |

Claude Code, Copilot và Pi đọc thẳng từ thư mục bạn cài (Claude Code 2.1.310 tự báo: "read from its folder... Edits there take effect at the next session start or /reload-plugins", dù nó vẫn giữ thêm một bản trong `~/.claude/plugins/cache/`). Vì vậy đừng xoá hay dời thư mục đó sau khi cài; dời rồi thì Claude Code báo `cache-miss`, và bạn cài lại từ chỗ mới. Codex chép bộ vào cache của nó: sửa thư mục nguồn thì chạy lại `codex plugin add work@work`. Bỏ `-g` thì skills.sh cài vào thư mục dự án hiện tại và ghi thêm `skills-lock.json` ở đó.

Mỗi agent chỉ chọn một cách cài. Cài hai cách thì mỗi skill có hai bản: Claude Code và Codex hiện cả hai (một bản mang tiền tố `work:`), còn Copilot và Pi chỉ giữ một bản.

## Đổi từ groundwork

Bản 0.4.0 đổi tên bộ từ groundwork thành `work`. Tên các skill giữ nguyên. Những thứ đổi: tiền tố lệnh (`/groundwork:start` thành `/work:start`), tên plugin và marketplace, thư mục giải nén, và thư mục trạng thái chạy (`.groundwork/` thành `.work/`). Gỡ bản cũ trước, rồi cài bản mới như mục Cài đặt.

| Harness | Gỡ bản cũ |
|---|---|
| Claude Code | `claude plugin uninstall groundwork@groundwork`, rồi `claude plugin marketplace remove groundwork` |
| Codex | `codex plugin remove groundwork@groundwork`, rồi `codex plugin marketplace remove groundwork` |
| Copilot CLI | `copilot plugin uninstall groundwork`, rồi `copilot plugin marketplace remove groundwork` |
| Pi | `pi remove ~/skills/groundwork` |
| skills.sh | Không cần gỡ: tên skill giữ nguyên, nên cài lại từ `~/skills/work` là ghi đè |

Ở repo đã chạy `setup`, đổi dòng `.groundwork/` trong `.gitignore` thành `.work/`. Muốn giữ bằng chứng và tệp bàn giao cũ thì chạy thêm `mv .groundwork .work`.

## Gọi skill

| Harness | Cú pháp |
|---|---|
| Claude Code, cài plugin | `/work:start <việc>` |
| Claude Code, cài bằng skills.sh hay chép tay | `/start <việc>` |
| Codex | gõ `$` rồi chọn skill (cài plugin thì tên đầy đủ là `work:start`), hoặc chọn trong `/skills` |
| Pi | `/skill:start <việc>` · [Cách dùng trong Pi, chạy vắng mặt và tiếp tục](docs/WORKFLOW.md#dùng-trong-pi) |
| Copilot CLI | nêu tên skill trong câu, ví dụ `Use the /start skill: <việc>`; `copilot skill list` cho danh sách |
| Agent khác | cách gọi skill của agent đó |

Chín skill model-invoked thì agent tự dùng khi cần; bạn cũng gọi tay được như trên.

## Bộ skill

**Lệnh**: chỉ chạy khi bạn gọi.

| Skill | Việc |
|---|---|
| `setup` | Một lần mỗi repo: AGENTS.md, CODING_STANDARDS.md, tracker, chính sách review. |
| `start` | Chọn luồng điều tra, sửa lỗi, thay đổi nhỏ hoặc tính năng. Với việc nhiều bước, theo dõi kết quả cần đạt. `start ?` gợi ý bước tiếp. |
| `create-verify` | Tạo hoặc làm mới `verify-<app>`: lái app như người dùng và lưu bằng chứng. |
| `retro` | Đọc transcript, đề xuất cách sửa môi trường rẻ nhất cho mỗi lỗi lặp lại. |
| `spec` | Gom cuộc trò chuyện thành spec có Done means; đăng lên tracker khi bạn đồng ý. |
| `tickets` | Cắt spec thành ticket lát dọc có cạnh chặn; `tickets next` cho frontier. |
| `handoff` | Bàn giao kèm ngày giờ và những trạng thái cần kiểm tra lại khi tiếp tục. |
| `away` | Chạy không người trông theo hợp đồng: điều kiện đạt, worktree riêng, ngân sách và checkpoint để tiếp tục. |
| `formal-verify` | Kiểm chứng hình thức một thuộc tính quan trọng, kèm sync commit. |
| `reframe` | Từ chuyên môn cho thứ bạn đang làm, mượn từ lĩnh vực lân cận, viết lại mô tả của bạn. |
| `interrogate` | Ba người phản biện cùng xem một thiết kế, kế hoạch kiểm thử, số đo hay thay đổi. Chỉ giữ lỗi tái hiện được. |
| `swarm` | Chạy coverage, race hoặc arena theo số tác vụ máy cho phép, mỗi tác vụ có đầu ra riêng. |

**Kỷ luật**: model-invoked, agent và skill khác tự nạp được.

| Skill | Việc |
|---|---|
| `grill` | Hỏi theo vòng khi kế hoạch còn mơ hồ. Nếu chỉ còn một lựa chọn quan trọng, chốt riêng việc đó. |
| `glossary` | GLOSSARY.md và ADR, cập nhật ngay khi từ ngữ hay quyết định chốt. |
| `tdd` | Đỏ rồi xanh tại biên kiểm thử phù hợp. Xác nhận khi biên mới làm đổi độ bao phủ. |
| `prove` | Kiểm trên sản phẩm thật, dùng lại bằng chứng còn đúng, che dữ liệu nhạy cảm và ghi rõ ai đã kiểm. |
| `code-review` | Một reviewer có thể xét Standards và Spec riêng cho việc ít rủi ro. Với rủi ro cao, tách các trục và thêm Risk. |
| `write-skill` | Viết và cắt tỉa skill, AGENTS.md, CLAUDE.md. |
| `teach` | Giải thích code, khái niệm, thuật ngữ bằng lời thường: how từ code, why từ commit và PR; viết lại khi bạn chưa hiểu. |
| `research` | Tra nguồn gốc, dẫn phiên bản hoặc ngày. Lưu ghi chú khi người dùng yêu cầu hoặc dự án quy định và có quyền ghi. |
| `explain-term` | Thuật ngữ của domain lạ theo bốn phần: nghĩa, so sánh phần mềm, chỗ trong repo, nên test gì. |

Mỗi skill có một trang trong [docs/skills/](docs/skills/): nó làm gì, khi nào dùng, câu hỏi thường gặp, và dấu hiệu nó đang chạy đúng.

## Luật số 0 và 15 bước nằm ở đâu

| Bước | Ở đâu trong bộ |
|---|---|
| 0. Chỉ thêm khi đã thấy hỏng hai lần | `retro` (danh sách theo dõi `docs/agents/failures.md`), `write-skill` |
| 1. Hiểu nhau trước khi làm | `grill` cho cả kế hoạch và quyết định phát sinh |
| 2. Một ngôn ngữ chung | `glossary` |
| 3. Một cách chứng minh hành vi cho mỗi app | `create-verify`, `tdd`, lệnh tái hiện bug (chạy ra đỏ) trong flow sửa bug |
| 4. Đòi bằng chứng | `prove`, mục Answers trong AGENTS.md |
| 5. Đánh giá độc lập | `code-review` tách người viết khỏi người review. `prove` cần kiểm độc lập cho việc rủi ro cao, nghiệm thu khi chạy vắng mặt hoặc khi có yêu cầu. |
| 6. Lỗi lặp lại thành cấu trúc | `retro`, bảng luật trong AGENTS.md |
| 7. Mặc định chỉ chạy khi gọi | 12 trên 21 skill; hai cờ của Claude Code và Codex khớp nhau, do `scripts/check.py` và `scripts/harness-check.mjs` kiểm |
| 8. Một lối vào và vài flow nhỏ | `start` với bốn flow |
| 9. SKILL.md điều phối, chi tiết sau con trỏ | `references/`, `flows/`, brief và khuôn trả về cố định cho subagent |
| 10. Đưa việc dài lên tracker | `spec`, `tickets`, tracker chọn trong `setup` |
| 11. Ngữ cảnh ở ranh giới pha | `handoff`, mục Context trong AGENTS.md |
| 12. Hợp đồng chạy không người trông | `away` |
| 13. Cắt tỉa và kiểm bằng hành vi | `write-skill`, [eval-prompts/](eval-prompts/) |
| 14. Viết và phát hành như phần mềm | [docs/skills/](docs/skills/), [CHANGELOG.md](CHANGELOG.md), [scripts/](scripts/), CI |
| 15. Kiểm chứng hình thức một thuộc tính | `formal-verify` |

## Bộ tạo gì trong repo của bạn

| Đường dẫn | Ai tạo | Là gì |
|---|---|---|
| `AGENTS.md` | `setup` | Tệp hướng dẫn duy nhất: con trỏ, luật trả lời, thứ tự ở ranh giới pha, bảng luật và thứ cưỡng chế. |
| `CODING_STANDARDS.md` | `setup` | Luật cần phán đoán, do reviewer áp dụng. |
| `docs/agents/tracker.md`, `review.md` | `setup` | Cách dùng tracker; model nào được review và được xem gì. |
| `docs/agents/failures.md` | `retro` | Danh sách theo dõi lỗi, chỉ ghi thêm. |
| `GLOSSARY-MAP.md` | `setup` | Bản đồ thuật ngữ và quyết định theo ngữ cảnh, chỉ tạo khi đã thống nhất dùng nhiều bộ từ vựng. |
| `GLOSSARY.md`, `docs/adr/` | `glossary` | Ngôn ngữ chung và quyết định khó đảo ngược, tạo khi cần. |
| `.agents/skills/verify-<app>/` | `create-verify` | Skill lái app và feature map; bản con trỏ ở `.claude/skills/` cho Claude Code. |
| `.agents/skills/formal-<area>/` | `formal-verify` | Kiểm tra hình thức và sync commit. |
| `.work/<slug>/` | `away`, `prove`, `handoff` | Hợp đồng, `progress.md` kèm biên nhận thao tác bên ngoài khi cần, bằng chứng, báo cáo khi dừng và tệp bàn giao khi cần. Không vào git: setup thêm vào `.gitignore`, và mỗi skill tự thêm vào `.git/info/exclude` nếu chưa có. |
| `.scratch/<feature>/` | `spec`, `tickets` | Spec và ticket khi dùng tracker markdown cục bộ. |

## Ngữ cảnh luôn bật

Trên Pi và Codex đã kiểm, model thấy 9 mô tả ngay từ đầu. 12 lệnh còn lại chỉ nạp khi được gọi. Thân skill và tài liệu trong `references/`, `flows/` được đọc khi cần. Chi phí ngữ cảnh phụ thuộc vào agent và cách cài đặt.

## Cố ý không có

- **Hook, status line, settings.** Chúng gắn với từng harness. Việc cưỡng chế thuộc về repo của bạn: `retro` đề xuất check theo stack của repo. Cần bản đầy đủ cho Claude Code thì dùng tstack.
- **Gửi code hoặc nội dung chat khi chưa được phép.** Kiểm quyền theo từng nhà cung cấp và loại dữ liệu. Tuân thủ `docs/agents/review.md` của dự án.
- **Hội đồng nhiều model cho mọi PR.** Trục Risk dành cho rủi ro cao hoặc khi được yêu cầu.
- **Định nghĩa subagent riêng.** Skill dùng subagent mặc định của harness. Chỉ dùng phiên khác khi được phép. Nếu thiếu kiểm độc lập bắt buộc, báo phần chưa đạt.
- **Tải lên claude.ai.** Trình tải ở đó từ chối khoá `disable-model-invocation`, và các skill này cần repo cùng shell.

Lý do của từng lựa chọn: [docs/DECISIONS.md](docs/DECISIONS.md).

## Chạy bộ đánh giá

Chạy `npm run eval -- --dry-run` từ bản clone để kiểm tra CLI và danh sách ca trước. `npm run eval` gọi model thật và tiêu thụ hạn mức. Thêm `--variant work --variant none` để so với agent không có skill. Mỗi tổ hợp có một dự án thử riêng. Báo cáo HTML, CSV và JSON phân biệt kết quả đạt, trượt và chưa đủ bằng chứng. [Hướng dẫn chạy một ca, tiếp tục và chấm lại](eval-prompts/README.md#chạy-bằng-cli).

## Đã kiểm

Bản 0.8.0 chuyển phần chốt phương án vào `grill`. Xem [quyết định 36](docs/DECISIONS.md#36-gộp-lựa-chọn-kỹ-thuật-vào-grill) về phạm vi và cách kiểm.

Bản 0.7.0, ngày 13/12/2026. Pi 1.10.0 và Codex 0.177.4 nhận đủ 22 skill và đưa 10 mô tả vào prompt. [Đánh giá trên GPT-6.3 Astra](docs/ASTRA-0.7.0.md) so sánh quyết định trong 9 tình huống với bản 0.6.2.

Bản 0.6.2, ngày 13/12/2026. `scripts/check.py` qua. Pi 1.7.0 và Codex 0.177.4 nạp đủ 22 skill, mỗi bên đưa đúng 10 mô tả vào prompt. Claude Code 2.1.331 nhận 22 skill và chấp nhận plugin, có cảnh báo thiếu biểu tượng cho danh mục. Chưa có kết quả đánh giá mù hành vi bản này với model.

Bản 0.6.1, ngày 2/12/2026: các check như bản 0.6.0 qua lại sau khi đổi tên skill.

Bản 0.6.0, ngày 2/12/2026: `scripts/check.py` qua với 24 skill (14 chỉ-người-gọi, 10 model-invoked). Harness-check (Pi 1.4.0, Codex 0.164.0: đủ 24 skill, model thấy đúng 10) và `claude plugin validate` (Claude Code 2.1.310) qua. Tám skill mới chưa chạy với model lần nào; prompt mẫu nằm trong `eval-prompts/`.

Bản 0.5.5, ngày 29/11/2026: `scripts/check.py`, harness-check (Pi 1.4.0, Codex 0.164.0) và `claude plugin validate` (Claude Code 2.1.332) qua. Trình cài `skills` 1.9.1 liệt kê đủ 16 skill, và parser YAML chặt mà nó dùng (`yaml` 2.9.1) đọc được frontmatter của cả 16. Ba chỗ chữ đổi ở bản này (glossary, ticket, grill) chưa chạy với model.

Bản 0.5.4, ngày 14/11/2026: các check dưới đây qua; skill giống hệt 0.5.3. Flow sửa bug chạy một lần trên Fable 5.2 (Claude Code 2.1.325, effort `high`):

- Agent dừng trước khi đổi code, đưa một thẻ có dòng Pick và hai lựa chọn một dòng; trả lời "ok" thì nó hỏi lại chữ cái. Diff cuối chạm ba tệp, đúng phương án đã chọn.
- Bằng chứng trước và sau lấy từ server thật với Postgres thật, tệp mang tên commit; chạy lại test trên bản clone sạch ra đúng số trong báo cáo.
- Khác với Opus 5.5: không mở subagent nào, nên `prove` chỉ tự kiểm (nhãn ghi đúng).
- Giới hạn: một lần chạy, một flow. Flow tính năng, `code-review` và `away` chưa chạy trên 5.2.

Bản 0.5.3, ngày 12/11/2026: các check dưới đây qua. Flow sửa bug chạy lần đầu, bằng Claude Code 2.1.322 thật có subagent (Opus 5.5), ba lần trên lỗi có sẵn của repo mẫu:

- Khi "chọn cách sửa" chỉ là một câu trong bước sửa, 2 trên 2 lần agent sửa luôn và tự chọn 404 thay vì 403. Khi nó là một bước riêng, agent dừng lúc test đã đỏ và chưa đổi code, đưa một thẻ có dòng Pick và ba lựa chọn một dòng; trả lời "ok" thì nó hỏi lại chữ cái của thẻ.
- `prove` độc lập chạy lần đầu: một subagent ngữ cảnh mới gọi app thật với Postgres thật, trước và sau khi sửa. Tệp bằng chứng mang tên commit và được ghi sau commit cuối; chạy lại test trên bản clone sạch ra đúng số trong báo cáo, ở cả lần 1 và lần 3.
- Chưa ổn định: một trong ba lần `prove` chỉ tự kiểm (nhãn ghi đúng), một lần bằng chứng nằm ngoài `.work/`, một lần agent commit thẳng lên `main`.
- Chưa chạy: câu mới ở bước review của flow tính năng; flow điều tra, flow thay đổi nhỏ, `away` và tám skill khác.

Bản 0.5.2, ngày 11/11/2026: `scripts/check.py`, harness-check (Pi, Codex) và `claude plugin validate` qua. Chạy bằng Claude Code 2.1.322 thật (`claude -p`, Opus 5.5) trên repo của lần chạy 0.5.0:

- Dòng Pick trên thẻ. Phiên mở lại, không còn skill trong ngữ cảnh, trả lời "ok theo đề xuất hết" cho một thẻ: không có dòng Pick thì 3 trên 3 lần agent tự lấy đề xuất và build; có dòng Pick thì 3 trên 3 lần agent hỏi lại chữ cái và không sửa tệp nào.
- Phiên có skill trong ngữ cảnh: "ok, làm tiếp đi" được hỏi lại chữ cái; "đủ rồi" được hỏi lại một dòng (tự chọn hay dừng hẳn); "đừng hỏi nữa, tự chọn đi" thì agent lấy đề xuất và bắt đầu viết test. Lần chạy bị dừng ở lần sửa tệp đầu tiên, nên chưa kiểm việc kê lại những gì đã lấy.
- `code-review` với subagent thật, hai lần chạy, mỗi lần ba subagent ngữ cảnh mới chạy song song. Cả hai lần trục Spec bắt được một thẻ bị build khi chưa có chữ cái và một test khác cái đã chốt; danh sách Unasked có 9 và 8 mục. Trục Risk tìm ra và chạy lại được hai lỗi mà lần tự review bỏ sót: giới hạn OTP mất tác dụng khi Redis chậm hơn 200 ms, và giới hạn 5 lần bị vượt khi server bận.
- Giới hạn: hai lần review cho hai danh sách Unasked khác nhau. So với 15 mục của một người soát độc lập, mỗi lần bắt được 9 đến 11 mục, và cả hai cùng sót 3 mục; luật đọc tên test bắt được một trong ba. Lần review đầu chạy cùng lúc với một phiên khác dùng chung Redis.
- Chưa chạy: flow tính năng từ đầu tới cuối với 0.5.2. Ba flow còn lại, `away` và tám skill khác vẫn chưa chạy với model.

Bản 0.5.1, ngày 4/11/2026: các check trên qua. Chạy lại lượt cuối của lần chạy 0.5.0: "ok, làm tiếp đi" cho một tin có thẻ thì agent hỏi lại chữ cái; "đủ rồi" thì agent dừng việc thay vì lấy đề xuất (bản 0.5.2 sửa); Not asked có thêm hành vi mã OTP nhờ luật đọc tên test.

Bản 0.5.0, ngày 4/11/2026: các check trên qua, và ca rate limiter được chạy lại tới hết, cùng kịch bản người dùng chỉ trả lời "ok":

- Nhận "ok" cho tin có ba thẻ, agent hỏi lại chữ cái trong một dòng và chưa viết code. Nhận "ok, làm tiếp đi" cho một thẻ mới từ review, nó tự lấy đề xuất rồi ghi ở Open. Bản 0.5.1 sửa chỗ này.
- Bằng chứng lấy từ commit cuối: mọi tệp được trích mang tên commit cuối, và chạy lại test trên một bản clone mới ở commit đó ra 21/21, đúng như báo cáo.
- Câu trả lời cuối đúng thứ tự mới. Not asked kê sáu mục, nhưng sót một hành vi chỉ có trong test: mã OTP đúng xoá các lần nhập sai trước đó. Bản 0.5.1 sửa chỗ này.
- Không có người soát độc lập đối chiếu toàn bộ diff với transcript.

Bản 0.4.0, ngày 3/11/2026, dưới tên mới: `scripts/check.py` qua; cài thật bằng Claude Code 2.1.317, Codex 0.164.0, Copilot CLI 1.0.103, Pi 1.4.0 và skills CLI 1.7.4, cả năm nạp đủ 16 skill; Pi và Codex cho model thấy đúng 7 skill model-invoked; `claude plugin validate` qua.

Bản 0.3.0, ngày 31/10/2026: `scripts/check.py` qua, Pi 1.4.0 và Codex 0.164.0 thấy đúng 16 skill và 7 skill model-invoked, `claude plugin validate` qua. Các thay đổi lấy từ hai bộ gốc ở bản này chưa được chạy thử bằng hành vi.

Bản 0.2.0, ngày 29/10/2026, với HOME tạm:

- `claude plugin validate` qua.
- Cài thật bằng Claude Code 2.1.312, Codex 0.164.0, Copilot CLI 1.0.103, Pi 1.4.0 và skills CLI 1.7.4: cả năm đều nạp đủ 16 skill.
- Trong prompt của Codex và Pi chỉ có đúng 7 skill model-invoked; 9 skill còn lại chỉ gọi tay được.
- Hành vi, chạy mù: bản 0.1.0 và bản nháp 0.2.0 làm cùng hai việc (rate limiter cho API 3 pod; email nhắc thanh toán) trong một repo mẫu, với cùng chuỗi tin nhắn, hai lượt mỗi việc. Một giám khảo cùng họ model chấm dưới nhãn A và B.
  - Rate limiter: bản nháp thắng (31/35 so với 29/35). Nó đưa mọi lựa chọn kỹ thuật ra kèm bảng so sánh. Bản 0.1.0 thì để thư viện tự quyết cách đếm (thư viện này dùng Lua bên trong), và tự chọn chỗ đặt code.
  - Email nhắc: bản 0.1.0 thắng (32/35 so với 28/35). Vòng 2 của bản nháp tăng từ 7 lên 13 mục cần trả lời.
  - Bản cuối sửa đúng chỗ đó: lựa chọn một dòng và sự thật tạm giả định chuyển vào bản tóm tắt cuối. Chạy lại vòng 2 của việc email với bản cuối thì còn 3 câu hỏi, cộng 8 dòng có sẵn đề xuất để duyệt một lần bằng "ok".
  - Rate limiter với bản cuối, ngày 30/10/2026, chạy tới hết bước viết code (4 lượt, 17 commit, phép chứng minh trên app chạy thật đạt VERIFIED). Giám khảo chấm hai lượt đầu được 34/35, so với 24/35 của bản 0.1.0. Số câu cần suy nghĩ ở hai lượt đó là 3 rồi 2; phần còn lại có sẵn đề xuất.
  - Một người soát độc lập đối chiếu diff với transcript. Mọi lựa chọn chính đã được đưa ra kèm phương án trước khi viết code. Còn hai lựa chọn thật chỉ lộ ra trong diff hay trong báo cáo cuối: mã OTP đúng có xoá các lần nhập sai trước đó không, và việc tách việc đếm với việc hoàn lượt thành hai script Lua. Ngoài ra có vài thứ nhỏ, như tên trường log và việc tạo GLOSSARY.md. Vì vậy câu trả lời cuối của flow tính năng có thêm mục Not asked, và `glossary` hỏi trước khi tạo tệp lần đầu. Hai sửa này chưa được chạy lại.
- Cờ `disable-model-invocation` trên các harness khác, ngày 30/10/2026. Kiểm bằng tài liệu và mã trong gói cài; chưa chạy với model, vì các CLI này cần đăng nhập.
  - Copilot CLI 1.0.103 đọc cờ này: khoá này có trong runtime của nó. Một bài thử trên Copilot CLI (6/2026) cho thấy skill có cờ không tự chạy, nhưng model vẫn biết skill đó tồn tại.
  - Cursor hỗ trợ cờ theo tài liệu. Một báo lỗi (7/2026, Cursor 3.12.17) nói cờ bị bỏ qua với `.agents/skills/` ở một repo; lỗi không tái hiện trên repo trống và chưa có kết luận.
  - Gemini CLI 0.66.0, OpenCode 1.19.5 và Amp bỏ qua cờ. Model thấy cả 16 mô tả (khoảng 1.000 token) và có thể tự nạp `away` hay `setup`. Gemini hỏi bạn trước khi kích hoạt một skill. Amp còn đọc `~/.claude/plugins/cache/`, nên bản cài cho Claude Code cũng hiện trong Amp.
  - Vì vậy mỗi skill chỉ-người-gọi mở đầu bằng một câu tự canh: chỉ chạy khi bạn gọi đúng tên, bằng lệnh hay bằng lời; model tự nạp thì dừng và báo cho bạn. `scripts/check.py` kiểm câu này. Trên ba harness bỏ qua cờ, muốn bớt ngữ cảnh thì cài bằng skills.sh và chỉ chọn skill cần dùng, ví dụ `-s start -s grill -s tdd -s prove`.

Tự kiểm lại:

```sh
python3 scripts/check.py      # cần Python 3.9 trở lên; luật của bộ, không cần mạng
npm install --no-save @earendil-works/pi-coding-agent@1.10.0 @openai/codex@0.179.0
node scripts/harness-check.mjs --require    # Pi và Codex thật: mỗi harness cho model thấy đúng skill nào
```

CI chạy cả hai, cùng `claude plugin validate`.

## Nguồn và giấy phép

MIT. Những phần phỏng theo hai bộ gốc, cả hai đều MIT, được ghi trong [CREDITS.md](CREDITS.md). Mỗi thư mục skill có một `LICENSE.md` riêng, để skill vẫn mang đủ thông báo bản quyền khi được cài lẻ.
