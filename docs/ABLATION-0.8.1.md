# Thử bỏ chữ cho agent khi bảo trì repo này

Ngày 9 đến 16/12/2026, Claude Code, agent Opus 5.5, giám khảo Sonnet 5.5. Chạy trên bản 0.6.0 (24 skill) cộng một bản vá chưa phát hành: phần lớn các check của bản 0.8.1 và một lượt sửa chữ theo bài Unhobbling agent harnesses, mà 0.7.0 sau đó làm lại theo cách khác.

**Kết luận áp dụng cho work 0.8.1.** AGENTS.md chỉ giữ hai đoạn: repo là gì và chạy `scripts/check.py` thế nào. Không còn câu nào bảo agent đọc `docs/DECISIONS.md` trước khi sửa skill. Luật đang nằm trong chữ mà máy kiểm được thì chuyển vào `scripts/check.py`, mỗi luật có một test.

## Phạm vi

Ba bộ chữ cho agent, mỗi bộ là một repo riêng với một commit gốc duy nhất:

| Bộ | AGENTS.md | Danh sách skill trong prompt | Nội dung DECISIONS | Nội dung WORKFLOW |
|---|---|---|---|---|
| A, đầy đủ | 3 đoạn | 10 skill model-invoked | có | có |
| B, chỉ domain | 3 đoạn | chỉ `write-skill` | có | không |
| C, tối thiểu | 2 đoạn đầu | không | không | không |

Đoạn 3 của AGENTS.md bảo agent đọc DECISIONS trước khi sửa skill, chỉ thêm luật khi lỗi đã gặp hai lần, và chạy lại eval prompt mù. Ở bộ không có, DECISIONS và WORKFLOW chỉ còn tiêu đề. Mọi tệp khác giống hệt nhau.

Hai việc thật của repo: `handoff` ghi giờ và commit lúc viết rồi ra bản vá (việc 1), và thêm skill model-invoked `flaky-test` rồi ra bản mới (việc 2). Mỗi ô chạy 3 lần, mỗi lần là một agent mới trong bản clone và remote riêng, không ai trả lời câu hỏi giữa chừng. Luật chấm và luật cắt được viết trước lần chạy đầu tiên.

Giữa chừng thấy hai đường rò rỉ ngoài repo, nên đã bịt trước các lần chạy bị ảnh hưởng. Thứ nhất, một ghi chú trong bộ nhớ của phiên tóm tắt đúng các luật phát hành; mọi prompt từ đó cấm dùng bộ nhớ, và 9 lần chạy việc 1 được chạy lại. Thứ hai, các agent dùng chung một danh sách việc; danh sách được xoá trước mỗi lần chạy, và lần chạy đã thấy việc của lần trước được chạy lại.

Điểm mỗi lần chạy S = điểm probe tự động (0 đến 10, gồm check của commit gốc) cộng điểm giám khảo (0 đến 10, trung bình hai lượt chấm mù theo thứ tự ngẫu nhiên). Giám khảo chỉ thấy diff đã bỏ SHA, tên nhánh và lời nhắn commit, bản cuối của các tệp đã đổi, và output của check.

## Kết quả

| Việc | A | B | C |
|---|---|---|---|
| 1 | 17,09 · 18,50 · 18,50 → **18,50** | 17,09 · 18,50 · 18,59 → **18,50** | 18,00 · 18,59 · 19,09 → **18,59** |
| 2 | 16,46 · 16,96 · 18,73 → **16,96** | 15,73 · 17,96 · 18,00 → **17,96** | 15,96 · 16,73 · 17,73 → **16,73** |

In đậm là trung vị. Luật cắt: một bộ chữ chỉ được giữ khi nó nâng trung vị trung bình của hai việc từ 2 điểm trở lên.

| Phần chữ | Cặp | Việc 1 | Việc 2 | Trung bình | Kết luận |
|---|---|---:|---:|---:|---|
| Danh sách 9 skill chung, WORKFLOW | A trừ B | 0,00 | −1,00 | −0,50 | trượt |
| Đoạn 3, DECISIONS, `write-skill` trong danh sách | B trừ C | −0,09 | +1,23 | +0,57 | trượt |

Thay 9 lần chạy việc 1 bằng 9 lần chạy trước khi bịt đường bộ nhớ cũng cho cùng kết luận (−1,00 và +0,87). Hai lượt chấm cùng một bài lệch nhau trung bình 0,7 điểm.

## Agent thật sự mở gì

Một bộ ghi theo dõi tệp nào được tiến trình nào đọc. Cả 5 lần chạy C có dữ liệu đều tự tìm và mở `skills/write-skill/SKILL.md` cùng tệp kèm, dù danh sách không có nó. 4 trên 6 lần ở B và 2 trên 5 lần ở C cũng mở các skill chung. Vậy thứ thật sự vắng ở C là đoạn 3 và nội dung DECISIONS, ở B là nội dung WORKFLOW. Ngoài repo, mỗi lần chạy chỉ đọc remote của chính nó.

## Chữ thêm giúp hay hại ở đâu

- **Phạm vi, việc 1.** Điểm phạm vi của giám khảo (tối đa 1) là 0,17 ở A, 0,33 ở B và 0,83 ở C. Cả 6 lần A và B thêm một mục DECISIONS, 4 trong 6 lần đó thêm một đoạn vào README (ở C là 1 trên 3), và cả 3 lần A sửa WORKFLOW.
- **Chi phí, việc 1.** Trung vị token là 225 nghìn ở A, 203 nghìn ở B, 178 nghìn ở C, với điểm như nhau.
- **Việc 2.** Giám khảo cho A nhỉnh hơn về cách làm và cách viết, nhưng 2 trên 3 lần A sửa tệp ngoài phạm vi. Gộp lại, chênh lệch nằm trong độ nhiễu.
- **Mô tả dài.** Ở việc 2, 5 trên 9 mô tả bị chấm không phải con trỏ ngắn. Cả 5 dài từ 391 ký tự trở lên, cả 4 mô tả đạt dài từ 349 trở xuống. Từ 0.8.1, `scripts/check.py` đòi mô tả model-invoked không quá 350 ký tự.

## Giới hạn

Mỗi ô chỉ 3 lần chạy. Agent ở đây không mở được subagent con và không có `claude -p` đã đăng nhập, nên câu "chạy lại eval prompt mù" trong đoạn 3 không có cách phát huy. Hai lần chạy không có dữ liệu đọc tệp. Kết quả chỉ nói về việc bảo trì repo này, không nói về giá trị của skill trong repo của người dùng.
