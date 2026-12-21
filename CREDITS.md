# Nguồn

`work` (trước bản 0.4.0 tên là groundwork) được viết lại từ lộ trình của trang "Tự xây bộ skill" (22/10/2026), trang gộp hai mục "Có phải best practice?" và "Tự xây bản của bạn" của hai trang "Bên trong pstack" và "Bên trong mattpocock/skills". Văn bản trong các skill là phần viết lại, không phải lời của hai tác giả; những chỗ phỏng theo sát được ghi dưới đây.

## mattpocock/skills

Matt Pocock, MIT. Bản 1.3.1, commit `5beb35b` (19/10/2026); cập nhật theo 1.3.2, commit `a496f55` (29/10/2026). Kiểm lại ngày 11/11/2026 ở commit `4ae2317` (31/10/2026): vẫn là bản 1.3.2, và hai commit mới chỉ nằm trong `skills/in-progress/` (`chief-of-staff`, `software-factory`), không đổi skill nào `work` phỏng theo. Kiểm lại ngày 29/11/2026 ở commit `bbadaa6` (27/11/2026): vẫn là bản 1.3.2; lấy hai thay đổi chưa phát hành, ghi trong bảng. Bước kiểm frontmatter bằng parser YAML chặt (#1455) thì `scripts/check.py` đã có từ trước.

| work | Phỏng theo |
|---|---|
| `grill` | `grilling`: cây quyết định, frontier, vòng hỏi, đề xuất cho mỗi câu, sự thật và quyết định |
| `grill/references/prototype.md` | `prototype` |
| `glossary` và hai tệp định dạng | `domain-modeling`, `GLOSSARY-FORMAT.md`, `ADR-FORMAT.md`; 25/11/2026: in đậm thuật ngữ khác trong định nghĩa (#1485) |
| `tdd` và `references/tests.md` | `tdd`, `tests.md`, `mocking.md` |
| `code-review`, `references/smells.md` | `code-review`: điểm cố định, hai trục song song, baseline code smell theo Fowler |
| `retro` | `retro`: các nhóm cải thiện, check tất định trước chuẩn viết tay, phép thử no-op |
| `start/flows/bug-fix.md` | `diagnosing-bugs`: vòng phản hồi đỏ được, thu nhỏ, giả thuyết kiểm được |
| `spec` và mẫu spec | `to-spec` |
| `tickets` và mẫu ticket | `to-tickets`: tracer bullet, cạnh chặn, expand và contract; 27/11/2026: tiêu đề của spec trong dòng `Part of` (#1495), ở đây đặt sau mã để tìm theo `Part of #<n>` vẫn được |
| `handoff` | `handoff`, `ask-matt/PHASE-BOUNDARIES.md` |
| `write-skill` | `writing-for-agents`, `SKILL-MECHANICS.md`, `.agents/invocation.md` |
| `setup` và mẫu tracker | `setup-matt-pocock-skills` và các mẫu tracker; 1.3.2: chỉ mở issue vào repo của người dùng, repo phải truy cập được, đổi tên CONTEXT.md |
| Subagent mở với ngữ cảnh mới (`prove`, `code-review`, `away`, `create-verify`, `write-skill`) | 1.3.2, #1341 |
| `docs/skills/` | `.agents/writing-docs.md`: cấu trúc trang cho từng skill |
| `teach` (bước viết lại khi chưa hiểu), `teach/references/workspace.md` | `wait-what`; `teach`: MISSION, RESOURCES, bài học, ghi chép, luyện nhớ (2/12/2026, commit `fe3b143`, 30/11/2026) |
| `research` | `research` |

Ngày 13/12/2026, kiểm lại [mattpocock/skills ở `8497ce4`](https://github.com/mattpocock/skills/tree/8497ce434abe59d36dc159ef47d46b4f84912c4f), vẫn là 1.3.2. Work 0.6.2 áp dụng các thay đổi trên nhánh `main` sau đây.

| Work | Nguồn |
|---|---|
| `tdd` | Kiểm hành vi mock [#1580](https://github.com/mattpocock/skills/pull/1580) |
| `handoff` và `start` | Ghi thời điểm và xác minh trạng thái [#1554](https://github.com/mattpocock/skills/pull/1554) |
| `start` và `away` | Đọc spec cha [#1548](https://github.com/mattpocock/skills/pull/1548) |
| `grill` | Hoàn tất tra cứu [#1553](https://github.com/mattpocock/skills/pull/1553), [#1574](https://github.com/mattpocock/skills/pull/1574) |
| `setup` | Từ điển theo ngữ cảnh [#1550](https://github.com/mattpocock/skills/pull/1550) |
| Marketplace | Đồng bộ phiên bản [#1571](https://github.com/mattpocock/skills/pull/1571) |

Ngày 21/12/2026, đối chiếu [15 commit mới trên main](https://github.com/mattpocock/skills/compare/8497ce434abe59d36dc159ef47d46b4f84912c4f...6634aff3416b6cd9cc6ac825ab68349096ff35eb). Phiên bản phát hành gần nhất vẫn là 1.3.2.

| Work | Điều áp dụng |
|---|---|
| `code-review` | Bỏ giới hạn số từ của báo cáo [#1605](https://github.com/mattpocock/skills/pull/1605). |
| `setup` | Phân biệt từ điển với tệp hướng dẫn agent [#1598](https://github.com/mattpocock/skills/pull/1598). Giữ liên kết và kiểm phạm vi sau khi xem [#1616](https://github.com/mattpocock/skills/pull/1616). |
| `teach` | Chỉ dẫn URL đã mở trong phiên [#1603](https://github.com/mattpocock/skills/pull/1603). |
| `tickets` | Áp dụng ý tưởng từ `wayfinder` [#1621](https://github.com/mattpocock/skills/pull/1621) cho quyết định còn thiếu ảnh hưởng nghiệm thu. |

## pstack

Lauren Tan, MIT. Trong `cursor/plugins`, commit `99b609a` (24/10/2026), pstack 0.15.32; cập nhật theo commit `c742dd6` (27/10/2026), pstack 0.15.36. Kiểm lại ngày 11/11/2026 ở commit `5866df5` của `cursor/plugins`: thư mục `pstack` không đổi từ `c742dd6`. Kiểm lại ngày 29/11/2026 ở commit `4d5593e` (28/11/2026), pstack 0.15.49: các skill ghi trong bảng không đổi, hoặc chỉ đổi một dòng về model. Upstream đã rút gọn `poteto-mode`, bỏ dòng `skip:` và bỏ playbook `orchestrate`; `work` giữ những phần đã phỏng theo.

| work | Phỏng theo |
|---|---|
| `create-verify` và ví dụ feature map | `create-verification-skill`, `maintain-verification-skill`, `references/feature-map-example/` |
| `prove` | `principle-prove-it-works`, thang chắc chắn của `blast-radius`; phần con số theo `principle-explain-the-number` |
| `away`, `scripts/log.sh` của bản cũ | `figure-it-out`, playbook `autonomous-run`, `show-me-your-work` và `log.sh`, chương 7 của guide (hợp đồng qua đêm, bốn điều kiện); playbook `orchestrate` 0.15.36 (thử lại theo nguyên nhân, kết luận theo commit, trạng thái pull request trực tiếp) |
| `code-review/references/risk.md`, phân loại phát hiện | `interrogate`: rubric và `lead-judgment.md`; 0.15.35: phát hiện phải được chứng minh bằng một lần chạy |
| `start` | `poteto-mode`: câu lập trường, chép bước vào todo, dòng `skip:`, khuôn Reply; `in-your-own-words`: nêu mục tiêu bằng lời của agent |
| `formal-verify` | `create-formal-verification-skill`, `maintain-formal-verification-skill` |
| `write-skill/references/blind-eval.md` | playbook `eval` |
| `teach` | `teach`, `how`, `why`, `bro` (2/12/2026, `cursor/plugins` commit `398a438`, pstack 0.15.50; cùng commit cho các dòng dưới) |
| `reframe` | `reframe` |
| `interrogate` | `interrogate`, mở rộng sang test plan và kết quả eval |
| `swarm` | `swarm`, `arena` (làm dạng arena) |

Ngày 13/12/2026, đối chiếu [pstack 0.15.51 ở `aa9d1df`](https://github.com/cursor/plugins/commit/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb). `write-skill` và `retro` phỏng theo `no-prose` và playbook `eval` về kiểm tra tự động, thử bỏ từng câu, ca đối chứng và chấm mù hai chiều. Hai đề xuất đang mở của cộng đồng cũng gợi ý cách giữ đầu vào khi kiểm lại lỗi trong `interrogate` ([#1471](https://github.com/cursor/plugins/pull/1471)) và thu kết quả trước khi kết thúc `swarm` ([#1513](https://github.com/cursor/plugins/pull/1513)).

Ngày 21/12/2026, [thư mục pstack](https://github.com/cursor/plugins/tree/6e5454d3122958dd6a90e7299668a37cf2440ec3/pstack) vẫn cùng nội dung ở mốc trên.

## tstack

Pham Duy Tung, MIT. Bản 1.0.0: các mục của hợp đồng trong `afk` (danh sách luôn dừng, chỉ thị thường trực, dừng nhận việc mới ở 70% ngân sách). Kiểm lại ngày 13/12/2026, vẫn là bản 1.0.0 tại [`bde75c0`](https://github.com/duy-tung/tstack/commit/bde75c04ab).

Kiểm lại ngày 21/12/2026, nhánh chính vẫn ở cùng commit.

## Giấy phép gốc

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```
MIT License

Copyright (c) 2026 Lauren Tan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
