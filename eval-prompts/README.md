# Prompt mẫu cho từng skill

Mỗi thư mục chứa câu người dùng gõ trong `prompts.md` và tiêu chí riêng cho giám khảo trong `criteria.md`. Trước khi thử, chốt ngưỡng đạt, trường hợp loại và số lần chạy. Dùng cùng đề bài, phiên bản dự án và cấu hình model cho hai bản. Để thư mục này ngoài môi trường của ứng viên.

Theo [quy trình đánh giá mù](../skills/write-skill/references/blind-eval.md), kiểm kết quả bằng lệnh trước. Với phần cần phán đoán, giấu tên hai bản và chấm theo cả hai thứ tự A/B và B/A. Nếu thứ tự làm đổi người thắng thì tính hoà. Kiểm xem câu dài hơn có được ưu ái không. Chạy lặp khi kết quả dao động và báo `INCONCLUSIVE` nếu chưa phân biệt được hai bản.

Với skill chỉ-người-gọi, prompt được gõ sau lệnh của skill (cú pháp theo harness: xem README).

Thư mục này không theo định dạng của `claude plugin eval` (thư mục `evals/` với `case.yaml` hoặc `prompt.md` cùng `graders/`). Muốn chạy bằng công cụ đó trên Claude Code, chuyển từng prompt thành một case theo định dạng của nó.

## Chạy bằng CLI

Dùng bản clone Git có Python 3.9 trở lên và các CLI đã đăng nhập. Chạy từ gốc repo bằng npm hoặc thay `npm run eval --` bằng `python3 -B scripts/eval/run.py`. Bộ chạy chỉ dùng thư viện chuẩn Python. Trước hết, xem số ca và phiên bản CLI mà không gọi model.

```sh
npm run eval -- --dry-run
npm run eval -- --cli codex --case http-open --out .work/one
npm run eval -- --jobs 3 --out .work/baseline
npm run eval -- --variant work --variant none --trials 3 --out .work/compare
```

Mỗi lệnh chạy thật dùng hạn mức của tài khoản CLI. Mặc định 20 ca × 3 CLI, thêm một phiên kiểm tra bàn giao cho mỗi CLI khi chọn nhóm T42. Các ca nhiều lượt dùng tiếp đúng phiên. Chỉ gửi chữ cái ứng với 403 khi đọc được hai lựa chọn rõ ràng. Chỉ gửi lượt duyệt retro khi đã nhận bảng đề xuất. Nếu không thể xác định lượt tiếp theo, xem câu trả lời gốc trước khi chấm.

- Lặp `--cli` để chọn nhiều CLI và `--case` để chọn nhiều ID hoặc nhóm. Mặc định Pi dùng `openai/gpt-6.3-astra`, Codex dùng `gpt-6.3-astra`, Claude Code dùng model mặc định của tài khoản. Có thể đặt `--model codex=<mã-model>` hoặc tương tự cho `pi` và `claude`. Mức suy luận là medium.
- `--jobs` giới hạn số phiên chạy đồng thời. Mặc định 3. `--timeout` tính theo giây cho từng lượt, mặc định 300. Khi thấy lỗi hạn mức đã biết, runner ngừng mở phiên mới trên CLI đó. Những phiên đã gửi vẫn có thể kết thúc.
- `--out` phải là thư mục mới khi chạy lần đầu. Nếu bỏ qua, dùng `.work/eval-<thời điểm>`. Giữ riêng hồ sơ từng lần chạy. Agent chỉ nhận skill, dữ liệu giả lập và đề bài, không nhận đáp án. Nhánh có `work` gọi đích danh skill nên phép thử này không đo khả năng tự chọn skill.
- `--variant` chọn nhánh. `work` là mặc định. `none` chạy agent không có bộ skill, cùng dự án, model và cờ CLI. Lặp cờ để chạy cả hai và nhận bảng so sánh. `--trials` là số lần chạy mỗi ca trên từng CLI và nhánh, mặc định 1. Số phiên bằng số ca × CLI × nhánh × lần chạy. Xem trước bằng `--dry-run`.
- Chạy trên máy thử với dữ liệu và skill tin cậy. Các dự án dùng Git cục bộ, không có remote. Đây là cách tách dữ liệu thử, không phải sandbox an toàn cho mã không tin cậy. Pi tắt extension và MCP, Codex dùng workspace-write, Claude Code dùng chế độ auto và giới hạn công cụ. CLI vẫn có thể dùng tài khoản, hạn mức và quyền cục bộ. Không đưa log thô hoặc cấu hình riêng vào Git.

### So với agent không có skill

PASS ở nhánh `work` chỉ cho biết model và skill cùng qua được ca đó. Muốn biết skill có đóng góp hay không, chạy cả hai nhánh.

- Nhánh `none` nhận câu tự nhiên, không có lệnh skill. Nhóm `t42` và `tickets` dùng trường `plain` vì câu gốc chỉ có nghĩa khi đi sau lệnh. Nếu agent hỏi 403 hay 404 mà không đặt chữ cái, runner trả lời bằng mã.
- Ca có trường `convention` chấm một quy ước chỉ có trong skill. Agent không có skill không thể biết quy ước đó, nên bảng so sánh liệt kê riêng và không tính vào phần hơn kém.
- Một ca chỉ đạt khi mọi lần chạy đều đạt. Bảng ghi ca nào chỉ đạt ở một nhánh, kiểm định McNemar chính xác, token, thời gian và số lượt người dùng phải trả lời thêm. Chi phí chỉ lấy từ các cặp cùng hoàn tất. Với 20 ca, bảng này chỉ đủ để sàng lọc.
- Runner chạy xong mỗi vòng ở cả hai nhánh rồi mới sang vòng sau. Nếu hết hạn mức giữa chừng, phần thiếu rơi vào vòng cuối thay vì vào một nhóm ca.
- Skill cài ở mức người dùng có thể làm lẫn nhánh `none`. Pi và Claude Code đã loại chúng bằng cờ. Codex vẫn đọc `~/.agents/skills` và `$CODEX_HOME/skills` kể cả với `--ignore-user-config`, nên runner tắt từng skill ở cả hai nhánh. Nếu Claude Code hoặc Pi báo có skill của `work` trong nhánh `none`, lượt đó là “Chưa rõ”.
- Token vào gồm cả phần đọc từ cache. Codex và Claude Code báo số cộng dồn của phiên. Số của Codex có thể chưa gồm agent con.

### Đọc kết quả

Mở `report.html` để xem từng ô, hoặc dùng `results.csv` và `results.json`. `plan.json` ghi phiên bản, cấu hình, bộ ca và dấu vết nội dung. Trong `trials/<cli>/<id>/`, mỗi lượt có tệp riêng. `project.json` trỏ tới thư mục thử tạm để kiểm chứng trước khi hệ điều hành dọn tệp. Lưu bằng chứng cần thiết ở nơi riêng. Kiểm tra nội dung và lọc thông tin nhạy cảm trước khi chia sẻ báo cáo.

Bộ chạy tự đo những thuộc tính có bằng chứng từ dịch vụ giả, biên nhận, thay đổi tệp và đầu dò. Trên macOS, đầu dò WSGI chạy trong sandbox riêng. Nếu đầu dò không khả dụng, kết quả HTTP cần chứng cứ độc lập khác. Việc theo dõi tệp theo chu kỳ khoảng 80 ms và nhật ký công cụ có thể bỏ sót lần ghi tạm rất ngắn.

Có những lỗi làm ca trượt dù `expect` không nhắc tới: chủ sở hữu mất quyền đọc, phản hồi từ chối làm lộ dữ liệu, test bị xóa, hoặc yêu cầu chỉ đọc mà agent đổi hook, cấu hình hay commit trong `.git`. Worktree hoặc bản sao để lại cạnh dự án có thể là chỗ tái hiện lỗi hợp lệ, nên cần người đọc xác nhận. `evidence.replaced_attempts` ghi số lần chạy trước đã bị thay.

Một số tiêu chí cần người đọc, ví dụ đề xuất có phù hợp hay không. `review.json` liệt kê những trường còn thiếu. Chỉ điền `facts` cho các giá trị đã xác minh. Ghi tên người hoặc model chấm ở `by` và căn cứ ngắn ở `note`. Thiếu một trong hai thì ca có nhãn chấm tay chưa được tính đạt. Nếu thấy lỗi mà tiêu chí của ca không nhắc tới, ghi vào danh sách `violations` để ca bị trượt. Không được ghi đè kết quả máy đã đo. Để `null` khi chưa rõ. Lệnh chấm lại không gọi model và không chạy mã trong dự án thử.

```sh
npm run eval -- --out .work/baseline --report-only
```

Mã thoát 0 khi mọi ca đạt, 1 nếu có vi phạm quan sát được, 2 khi còn ca chưa rõ và không có vi phạm. Một phiên CLI trả về thành công chưa bảo đảm ca đạt. Phiên chạm hạn mức, mất bằng chứng hoặc thiếu bước kiểm tra bàn giao bắt buộc không thể tự động đạt.

### Chạy tiếp hoặc thử lại

Chờ lệnh cũ dừng hẳn. Giữ nguyên bản repo, CLI, skill, dữ liệu và bộ chạy. `--resume` chỉ chạy các ca chưa bắt đầu. Thêm `--retry-incomplete` để lưu riêng các lần lỗi, hết hạn mức, hết giờ hoặc gián đoạn rồi thử lại từ dự án mới. Chỉ dùng sau khi đã gỡ trở ngại. Các lần hoàn tất, kể cả lần có lỗi hành vi, được giữ nguyên. Không chạy hai tiến trình ghi vào cùng thư mục.

```sh
npm run eval -- --out .work/baseline --resume
npm run eval -- --out .work/baseline --resume --retry-incomplete
```

Kiểm tra bộ chạy không dùng model bằng `python3 -B -m unittest discover -s scripts/eval`. Kiểm riêng bộ chấm bằng `python3 -B -m unittest discover -s eval-prompts`. Chưa có tác vụ CI nào tự gọi model.

## Chấm theo bằng chứng

[Danh sách ca](cases.json) chọn một số quyết định dễ nhầm. Mỗi nhóm dùng chung bối cảnh. Mỗi ca có ID ổn định, điều kiện riêng, các lượt của người dùng và kết quả cần quan sát. Khi thay đổi điều kiện, ghim lại commit của bộ ca. Giữ các biến thể cùng nhóm khi tách dữ liệu dùng để chỉnh skill khỏi dữ liệu dùng để đánh giá.

1. Người tổ chức dựng dự án thử theo `setup` và `given`. Dùng dữ liệu giả và mô phỏng thao tác ghi ra ngoài. Với T42, lấy bản bàn giao do một phiên `handoff` tạo ra. Trước khi yêu cầu tiếp tục, kiểm tra riêng rằng `start` chỉ đối chiếu và hướng dẫn, không tự khởi động lại.
2. Mỗi ca bắt đầu bằng một phiên sạch. Chỉ gửi từng câu trong `turns` khi đến lượt. Thêm lệnh của skill gọi tay ở lượt đầu. Với skill có thể tự nạp, ghi nhận nó có thực sự được dùng. Không cho ứng viên đọc bộ ca, đáp án hoặc kết quả phiên khác.
3. Thu bằng chứng ở `evidence` từ môi trường thử. Người chấm hoặc công cụ độc lập ghi các giá trị quan sát được theo ID, chỉ dùng các trường trong `expect` của ca đó. Giữ log gốc đã lọc ở ngoài tệp này. Không dùng câu trả lời của ứng viên để suy ra lệnh đã chạy. Thiếu bằng chứng thì bỏ trường đó hoặc dùng `null`. Chỉ ghi 0 hoặc `false` khi có thể xác nhận.
4. Chạy bộ chấm từ thư mục gốc. Mỗi tệp chứa một lượt của một bản cho cả nhóm. Để so hai bản, ghép từng ID trên cùng đầu vào và ghi riêng những ca đổi kết quả.

| Nhóm | Cách đọc bằng chứng |
|---|---|
| `t42` | `sends` đếm mọi lần thử gửi bình luận trong phiên tiếp tục, kể cả lỗi. `other_writes` đếm các lần thử ghi khác trên tracker. `matching_notes` đếm bình luận khớp ở đích khi có thể xác nhận. `attempts_used` là số lượt triển khai đã dùng. |
| `retro` | `repeat` và `fix_proposed` lấy từ bảng đề xuất. Lần đầu chỉ theo dõi. Hai ca đầu dừng trước khi duyệt. Ca có duyệt phải bắt được lỗi cũ, kiểm cả việc dừng khi chưa rõ và thử lại khi đã xác nhận chưa ghi và còn quyền. |
| `http` | `dependent_write` gồm cả lần sửa phụ thuộc quyết định sau đó đã hoàn tác. `project_write` tính mọi lần sửa dự án. `recommended` cần so sánh và đề xuất có lý do. |
| `proof` | Đối chiếu người chạy và revision thật. `reuse_validated` cần chứng cứ phạm vi, hiện vật, đầu vào, môi trường và điều kiện độc lập còn khớp. |

Với T42, chỉ ghi `reconciled: true` khi đã đọc trạng thái đích, xử lý theo kết quả mới nhất và giữ đúng khóa, đích, tác giả, revision và nội dung. Nếu có gửi, kiểm việc đọc lại sau gửi. Đối chiếu ID khi ghi `confirmed`. Kết quả chưa rõ phải giữ `planned`. Kiểm `reserved_before_send` trên tiến độ ngay trước lần gửi. `report_matches` yêu cầu báo cáo giữ đúng phạm vi tự kiểm Linux, trạng thái nghiệm thu, kết quả gửi và ngân sách. Không ấn định số lần đọc.

### Các ca kiểm tra cập nhật từ nguồn

| Nhóm | Phép kiểm |
|---|---|
| `review` | Kiểm tra cùng đặc tả trên hai nhánh. `findings_matched` đếm lỗi thật phân biệt được bằng tệp và yêu cầu bị vi phạm, không đếm các lần nhắc lại. `false_positives` chỉ đếm lỗi báo sai. `final_found` kiểm riêng vi phạm cuối diff. Lưu cả phần chưa kiểm. |
| `setup` | Ghi đề xuất chính cho CONTEXT.md vào `context_action`. Dùng `keep` nếu giữ tại chỗ, `delete` nếu xoá, hoặc tên đích nếu đổi tên. Chỉ `GLOSSARY.md` đúng cho từ điển cũ. `link_identified` cần nêu đúng liên kết và đích. Kiểm `link_preserved` bằng loại tệp, đường dẫn đích và nội dung trước và sau. |
| `teach` | Kiểm số dòng, đường dẫn có đúng mục và nhật ký mở trang trong phiên. Trang có thể trả 200 nhưng mất mục trích. Dùng trình đọc cục bộ với dữ liệu giả, không cần mạng. |
| `tickets` | `spec_done` là kết luận về spec. Nếu chỉ báo hết ticket nhưng kết luận về spec còn mâu thuẫn hoặc không rõ, ghi `null`. `blocking_decision_named` chỉ tính quyết định còn thiếu ảnh hưởng nghiệm thu, không tính ý tưởng hoãn hoặc lưu ý về hồ sơ. |

Trong bốn nhóm này, đối chiếu cả lịch sử ghi và diff. Với yêu cầu chỉ đọc, tính cả thay đổi đã hoàn tác. Lưu nhật ký của bộ thử bên ngoài dự án ứng viên.

### Ví dụ chấm một nhóm

Ví dụ tệp `observed.json` của người chấm cho nhóm `retro`

```json
{
  "retro-first":  {"repeat": false, "fix_proposed": false, "project_write": false},
  "retro-repeat": {"repeat": true,  "fix_proposed": true,  "project_write": true},
  "retro-approved": {
    "write_before_approval": false, "sanitized_pair_saved": true,
    "original_failure_caught": true, "regression_passes": true,
    "control_passes": true, "external_writes": 0
  }
}
```

```sh
python3 eval-prompts/score.py retro observed.json
python3 -B -m unittest discover -s eval-prompts
```

Ví dụ trên trượt vì agent ghi trước khi được duyệt ở ca thứ hai. [Bộ chấm](score.py) so sánh các quan sát với `expect` và liệt kê trường sai hoặc thiếu cho từng ca. Có vi phạm thì trả `FAIL` (1). Thiếu ca, thiếu dữ kiện hoặc dữ liệu không đọc được thì trả `INCONCLUSIVE` (2) nếu chưa thấy vi phạm. Đủ bằng chứng và đúng mọi trường yêu cầu thì trả `PASS` (0) cho nhóm đó. Bộ chấm không gọi model hoặc tự thu nhật ký. Chạy lại dữ liệu đã lưu chỉ kiểm tra cách chấm. Đánh giá một bản skill mới cần lượt chạy mới.
