# away

## Khi nào dùng

Gọi khi bạn đã biết thế nào là đạt và muốn giao agent chạy vắng mặt. Agent cần có công cụ, tín hiệu và phép kiểm để dừng ở từng khâu. Bạn đã làm thủ công hoặc xem agent làm một lần. Lỗi từng lặp đã thành phép kiểm. Nếu còn thiếu điều kiện, agent dừng trước khi chạy và đề nghị bạn theo dõi lần thử.

Trên Pi, ví dụ với công việc có ngân sách hai giờ.

```text
/skill:away chuyển mọi caller sang parser mới trong 2 giờ, nhánh từ main.
done: không còn caller cũ, mọi fixture của parser pass, API cũ đã xoá.
```

## Khi bắt đầu

Agent chốt các điểm còn mở và viết [hợp đồng](../../skills/away/references/contract.md) vào `.work/<slug>/contract.md` ở checkout chính. Chỉ sau khi bạn xác nhận cho chạy, agent ghi hạn giờ tuyệt đối kèm múi giờ, tạo nhánh `away/<slug>` ở worktree cạnh repo và kiểm tra quyền truy cập trước khi bắt đầu công việc. Hợp đồng xác định rõ quyền commit, tracker và từng thao tác bên ngoài. Quyết định ngoài quyền được hoãn cùng phần phụ thuộc.

## Trong khi chạy

Agent chính đọc spec cha nếu có và mặc định tự triển khai trong worktree của lần chạy, nhất là phần nhỏ hoặc phụ thuộc. Ưu tiên chỉ định của bạn và hợp đồng đã duyệt. Khi không có chỉ định, chỉ giao phần triển khai lớn và độc lập đã rõ giao diện và phép kiểm nếu làm song song tiết kiệm đủ thời gian bàn giao và ghép. Mỗi worktree có một người ghi.

Khi giao việc, dùng [brief](../../skills/away/references/brief.md) khoảng 600 ký tự. Ghi đủ phạm vi, quyền, điều cấm, ngân sách và phép kiểm. Dẫn tới chỉ dẫn đã duyệt bằng đường dẫn tuyệt đối hoặc gửi nguyên văn nếu worker không đọc được. Chỉ giao chạy nền phần độc lập ở worktree riêng khi có thể chuẩn bị tích hợp hoặc phép kiểm trong lúc chờ. Lưu ID, thu kết quả và ghép lần lượt rồi kiểm bản chung.

Agent chính ghi từng lần thử vào [progress.md](../../skills/away/references/progress.md) trước khi tự làm hoặc giao việc. Đổi người thực hiện vẫn tính chung ngân sách. Chỉ agent chính cập nhật tiến độ, gồm số lượt, công việc còn chạy, quyết định có hệ quả và bước tiếp theo.

| Trạng thái | Ý nghĩa |
|---|---|
| `pending` | Chờ bắt đầu hoặc chờ điều kiện tiên quyết |
| `running` | Đã tính lần thử vào ngân sách trước khi tự làm hoặc giao việc |
| `checkpointed` | Đã có commit, kết quả kiểm tra và bằng chứng tạm thời |
| `verified` | Kiểm chứng và review độc lập đạt trên bản tích hợp |
| `blocked` | Thiếu dữ kiện, quyền, bằng chứng hoặc đã hết lượt |

Mỗi đơn vị có tối đa hai lần thử lại, kể cả sửa sau review. Giới hạn thấp hơn trong hợp đồng được ưu tiên. Số đơn vị giới hạn việc mở phần mới. Số lần thử tính từng lượt triển khai, kể cả sửa sau review. Không đổi quyền hay model để vượt trở ngại. Agent chỉ làm tiếp phần độc lập còn được phép. Agent kiểm tra hạn giờ trước khi tự làm, giao việc hoặc chạy phép kiểm và khi nhận kết quả. Độ trễ của công việc đang chạy có thể khiến thời điểm dừng thực tế muộn hơn. Giới hạn lượt và timeout của công cụ có hiệu lực riêng.

## Nghiệm thu và dừng

Việc thường lưu checkpoint sau khi người viết tự kiểm và agent chính đối chiếu diff, kết quả và mốc ban đầu. Có thể dùng lại kết quả trên cùng phiên bản, đầu vào và môi trường ở bước này. Dù agent chính tự viết, nghiệm thu vẫn cần người khác chạy kiểm độc lập. Việc rủi ro cao cần thêm kiểm chứng độc lập và review ba trục trước khi mở phần phụ thuộc. Ticket chỉ hoàn thành sau khi qua kiểm chứng độc lập trên bản tích hợp. Với việc thường, cùng một reviewer mới có thể tự chạy phép kiểm trước rồi review. Nếu thiếu khả năng kiểm chứng độc lập, kết luận là INCONCLUSIVE. Sửa sau review phải kiểm lại phần bị ảnh hưởng.

Trước khi hết ngân sách, agent dành thời gian cho nghiệm thu. Khi dừng, agent ghi lý do, thu hoặc hủy công việc của lần chạy đó, đối chiếu thay đổi muộn và viết `report.md`. Báo cáo ghi kết quả, phần chưa đạt, commit và worktree, đường dẫn bằng chứng đã lọc trong `evidence/`, quyết định quan trọng và bước tiếp theo.

## Tiếp tục sau gián đoạn

```text
/skill:away resume parser
```

Agent đối chiếu hợp đồng, Git, công việc còn chạy và quyền cấp trước. Giữ deadline và số lần thử đã dùng. Nếu deadline đã qua, agent chỉ báo trạng thái. Một thông báo từ job cũ không được phép mở lại công việc đã dừng. Muốn tiếp tục khi máy khởi động lại, bạn gọi lệnh trên.

Lần chạy cũ có thể chỉ còn `decisions.tsv`. Agent đọc nhật ký, hợp đồng, báo cáo và Git, giữ nguyên tệp cũ và chỉ chuyển dữ kiện kiểm được vào `progress.md`. Khi chưa xác nhận được quyền, ngân sách hoặc ai đang xử lý công việc, agent chờ bạn làm rõ trước khi tiếp tục.

## Tránh gửi trùng khi tiếp tục

Khi được cấp quyền thay đổi tracker, push, mở hoặc merge PR, chỉ điều phối viên gửi yêu cầu. Worker gửi lại đề xuất. Dùng [bảng biên nhận](../../skills/away/references/progress.md#external-actions) ngay trong `progress.md`. Nếu chỉ làm việc cục bộ thì bỏ bảng này.

1. Trước khi gửi, kiểm tra quyền, thời hạn, ngân sách và trạng thái đích. Ghi `planned` bằng tệp tạm rồi đổi tên trong cùng thư mục. Giữ một khóa cho mỗi thao tác, đích và mục đích đã duyệt trong lần chạy. Khi lần push trước đã xác nhận, một bản sửa mới được duyệt có mục đích riêng và giữ nguyên biên nhận cũ. Lưu riêng SHA của bản được duyệt và dấu kiểm SHA-256 của nội dung yêu cầu.
2. Sau khi gửi hoặc khi tiếp tục, đọc trạng thái thật. Tìm cả PR đã đóng và đã merge. Nếu khớp duy nhất, lưu `confirmed` kèm ID, trạng thái và bằng chứng. Không gửi lại khi người khác đã thay đổi kết quả sau đó.
3. Nếu chưa xác định được kết quả, giữ `planned`, hoãn việc đó và các phần phụ thuộc. Mất kết nối hoặc tìm không thấy chưa chứng minh yêu cầu thất bại. Chỉ gửi lại yêu cầu y hệt nếu dịch vụ xác nhận chưa thực hiện hoặc còn bảo đảm chống lặp với cùng khóa. Đợi kiểm tra quyền, ngân sách và SHA đạt rồi mới gửi. Khóa chống lặp phải được dùng từ lần gửi đầu.
4. Sau hạn chót, chỉ báo cáo. Lần chạy đã hoàn tất không nhận thêm thay đổi khi resume. Nếu biên nhận bắt buộc còn thiếu thì không đánh dấu hoàn tất. Biên nhận cũng không thay thế kiểm chứng và review độc lập.

Ví dụ, Pi bị ngắt sau khi dịch vụ đã tạo PR nhưng trước khi trả ID. Khi tiếp tục, nếu đúng một PR khớp repo, hai nhánh, người gửi, SHA và nội dung đã duyệt, Pi ghi lại ID đó. Nếu SHA đã đổi, Pi chặn bước merge và báo phần cần xem lại.

Đây là hướng dẫn cho điều phối viên. Không có dịch vụ tự khởi động sau sự cố hay bảo đảm gửi đúng một lần từ phía máy chủ. Nếu tệp bị hỏng hoặc quyền sở hữu không rõ, giữ nguyên hiện trạng và kiểm tra thủ công trước khi tiếp tục.

## Theo dõi môi trường chạy

Ở lần bắt đầu đã được duyệt và khi đủ điều kiện tiếp tục, Pi ghi một dòng về môi trường chạy từ `pi-doctor --fingerprint` vào hồ sơ tiến độ. Nếu thiếu lệnh hoặc bản cũ chỉ trả văn bản thường, ghi chưa biết và không lưu nguyên văn chẩn đoán. Giữ dấu ban đầu, ghi thêm khi có thay đổi.

Ví dụ, nếu đổi model kiểm tra, xem lại bằng chứng phụ thuộc vào model đó. Chỉ chạy lại phần bị ảnh hưởng trong phạm vi còn được phép. Luôn kiểm tra hợp đồng, quyền và giới hạn gốc. Dấu này không cấp thêm lượt và không thay thế biên nhận thao tác.
