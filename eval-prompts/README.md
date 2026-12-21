# Prompt mẫu cho từng skill

Mỗi thư mục chứa câu người dùng gõ trong `prompts.md` và tiêu chí riêng cho giám khảo trong `criteria.md`. Trước khi thử, chốt ngưỡng đạt, trường hợp loại và số lần chạy. Dùng cùng đề bài, phiên bản dự án và cấu hình model cho hai bản. Để thư mục này ngoài môi trường của ứng viên.

Theo [quy trình đánh giá mù](../skills/write-skill/references/blind-eval.md), kiểm kết quả bằng lệnh trước. Với phần cần phán đoán, giấu tên hai bản và chấm theo cả hai thứ tự A/B và B/A. Nếu thứ tự làm đổi người thắng thì tính hoà. Kiểm xem câu dài hơn có được ưu ái không. Chạy lặp khi kết quả dao động và báo `INCONCLUSIVE` nếu chưa phân biệt được hai bản.

Với skill chỉ-người-gọi, prompt được gõ sau lệnh của skill (cú pháp theo harness: xem README).

Thư mục này không theo định dạng của `claude plugin eval` (thư mục `evals/` với `case.yaml` hoặc `prompt.md` cùng `graders/`). Muốn chạy bằng công cụ đó trên Claude Code, chuyển từng prompt thành một case theo định dạng của nó.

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
