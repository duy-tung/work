# away

## Khi nào dùng

Gọi khi bạn đã biết thế nào là đạt và muốn giao agent chạy vắng mặt. Agent cần có công cụ, tín hiệu và phép kiểm để dừng ở từng khâu. Bạn đã làm thủ công hoặc xem agent làm một lần. Lỗi từng lặp đã thành phép kiểm. Nếu còn thiếu điều kiện, agent dừng trước khi chạy và đề nghị bạn theo dõi lần thử.

Trên Pi, ví dụ với công việc có ngân sách hai giờ.

```text
/skill:away chuyển mọi caller sang parser mới trong 2 giờ, nhánh từ main.
done: không còn caller cũ, mọi fixture của parser pass, API cũ đã xoá.
```

## Khi bắt đầu

Agent chốt các điểm còn mở và viết [hợp đồng](../../skills/away/references/contract.md) vào `.work/<slug>/contract.md` ở checkout chính. Chỉ sau khi bạn xác nhận cho chạy, agent ghi hạn giờ tuyệt đối kèm múi giờ, tạo nhánh `away/<slug>` ở worktree cạnh repo và kiểm tra quyền truy cập trước khi giao việc. Hợp đồng xác định rõ quyền commit, tracker và từng thao tác bên ngoài. Quyết định ngoài quyền được hoãn cùng phần phụ thuộc.

## Trong khi chạy

Mỗi [brief](../../skills/away/references/brief.md) nhắm tới 600 ký tự. Luôn ghi rõ phạm vi, quyền, điều cấm, giới hạn và phép kiểm. Yêu cầu worker đọc phần chỉ dẫn đã duyệt trong hợp đồng qua đường dẫn tuyệt đối. Nếu worker không truy cập được, gửi nguyên văn phần đó dù brief dài hơn. Agent chính đối chiếu diff với kết quả worker đã chạy. Nếu đúng phiên bản, đầu vào và môi trường, không cần chạy lặp lại ở bước này. Nghiệm thu vẫn cần kiểm chứng độc lập.

Agent đọc spec cha nếu có và giao mỗi đơn vị độc lập cho một worker mới. Trong một cây làm việc chỉ một worker ghi tại một thời điểm. Chỉ giao chạy nền các đơn vị độc lập đã chốt giao diện, mỗi đơn vị trong worktree riêng. Trừ ngân sách từng phần trước khi giao, lưu ID và chuẩn bị kiểm tích hợp trong lúc chờ. Thu kết quả, ghép lần lượt rồi kiểm lại. Tiến độ nằm trong [progress.md](../../skills/away/references/progress.md) cạnh hợp đồng. Chỉ agent chính cập nhật tệp này, gồm số lượt, công việc còn chạy, quyết định có hệ quả và bước tiếp theo.

| Trạng thái | Ý nghĩa |
|---|---|
| `pending` | Chờ bắt đầu hoặc chờ điều kiện tiên quyết |
| `running` | Đã tính lần thử vào ngân sách trước khi giao việc |
| `checkpointed` | Đã có commit, kết quả kiểm tra và bằng chứng tạm thời |
| `verified` | Kiểm chứng và review độc lập đạt trên bản tích hợp |
| `blocked` | Thiếu dữ kiện, quyền, bằng chứng hoặc đã hết lượt |

Mỗi đơn vị có tối đa hai lần thử lại, kể cả sửa sau review. Giới hạn thấp hơn trong hợp đồng được ưu tiên. Số đơn vị giới hạn việc mở phần mới. Số lần thử tính từng lượt triển khai, kể cả sửa sau review. Không đổi quyền hay model để vượt trở ngại. Agent chỉ làm tiếp phần độc lập còn được phép. Hạn giờ do agent kiểm tra khi giao việc và nhận kết quả. Độ trễ của công việc đang chạy có thể khiến thời điểm dừng thực tế muộn hơn. Giới hạn lượt và timeout của công cụ có hiệu lực riêng.

## Nghiệm thu và dừng

Việc thường lưu checkpoint sau khi worker tự kiểm và agent chính đối chiếu diff, kết quả và mốc ban đầu. Việc rủi ro cao cần thêm kiểm chứng độc lập và review ba trục trước khi mở phần phụ thuộc. Ticket chỉ hoàn thành sau khi qua kiểm chứng độc lập trên bản tích hợp. Với việc thường, cùng một reviewer mới có thể tự chạy phép kiểm trước rồi review. Nếu thiếu khả năng kiểm chứng độc lập, kết luận là INCONCLUSIVE. Sửa sau review phải kiểm lại phần bị ảnh hưởng.

Trước khi hết ngân sách, agent dành thời gian cho nghiệm thu. Khi dừng, agent ghi lý do, thu hoặc hủy công việc của lần chạy đó, đối chiếu thay đổi muộn và viết `report.md`. Báo cáo ghi kết quả, phần chưa đạt, commit và worktree, đường dẫn bằng chứng đã lọc trong `evidence/`, quyết định quan trọng và bước tiếp theo.

## Tiếp tục sau gián đoạn

```text
/skill:away resume parser
```

Agent đối chiếu hợp đồng, Git, công việc còn chạy và quyền cấp trước. Giữ deadline và số lần thử đã dùng. Nếu deadline đã qua, agent chỉ báo trạng thái. Một thông báo từ job cũ không được phép mở lại công việc đã dừng. Muốn tiếp tục khi máy khởi động lại, bạn gọi lệnh trên.

Lần chạy cũ có thể chỉ còn `decisions.tsv`. Agent đọc nhật ký, hợp đồng, báo cáo và Git, giữ nguyên tệp cũ và chỉ chuyển dữ kiện kiểm được vào `progress.md`. Khi chưa xác nhận được quyền, ngân sách hoặc ai đang xử lý công việc, agent chờ bạn làm rõ trước khi giao việc tiếp.
