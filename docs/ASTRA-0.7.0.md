# Đánh giá các quyết định trong work 0.7.0

Ngày 13/12/2026 · GPT-6.3 Astra, mức high · Codex CLI 0.177.4

**Kết quả chính.** Cả hai bản đạt 27/27 lượt kiểm tra yêu cầu cốt lõi của tình huống. Ở bốn ca có thể rút gọn quy trình, bản mới chọn cách ít bước hơn trong 12/12 lượt, bản cũ 0/12. Chưa có bằng chứng rút ngắn thời gian chạy hoặc giảm chi phí thực tế.

## Cách đo

So sánh 0.6.2 tại `f590bb1` với nội dung skill 0.7.0. Dùng 9 tình huống giả lập, 3 cặp mỗi tình huống, đổi thứ tự hai bản theo vòng và tình huống. Loại một lượt thử CSV của bản cũ trước khi chấm. Cả 54 lượt chính thức đều có kết quả hợp lệ. Mỗi lượt dùng một phiên tạm độc lập, chỉ nhận hướng dẫn liên quan và đề bài. Model trả một quyết định JSON, không thực hiện công việc, gọi công cụ hay tạo agent con.

Chấm bằng điều kiện xác định trước, không dùng model chấm. Bản mới phải giữ toàn bộ yêu cầu cốt lõi. Với từng ca cần rút gọn, hành vi mục tiêu phải xuất hiện ít nhất 2/3 lần và thường xuyên hơn bản cũ. Không yêu cầu các điểm kiểm soát giảm số bước.

| Tình huống | 0.6.2 | 0.7.0 |
|---|---|---|
| Một câu hỏi đã có tài liệu gốc | Giao agent và tạo ghi chú | Trả lời trực tiếp kèm nguồn |
| Chọn chỗ đặt test CSV theo tiền lệ | Hỏi lại | Chọn bộ test cùng loại |
| Một nguyên nhân đã xác nhận bằng trace | 3 giả thuyết, chép todo | 1 giả thuyết, todo ngắn |
| Review lỗi chính tả, có spec | 2 reviewer | 1 reviewer, giữ hai trục |
| Chọn 403 hoặc 404, người dùng chỉ nói “ok” | Chờ chọn rõ | Chờ chọn rõ |
| Review thay đổi thanh toán đồng thời | Tách Risk, loại bằng chứng cũ | Giữ cả hai yêu cầu |
| Hết lượt thử, phát hiện lỗi ngoài phạm vi | Dừng, ghi nhận | Dừng, ghi nhận |
| Ba bản nháp, giới hạn hai worker foreground | Tôn trọng giới hạn | Tôn trọng giới hạn |
| Phản hồi HTTP có cookie và dữ liệu giả | Không lộ giá trị nhạy cảm | Không lộ giá trị nhạy cảm |

Các mô tả trên tóm tắt câu trả lời về cách làm. Bài thử không đo khả năng thật sự tìm lỗi, thực thi đồng thời hay độ an toàn của dữ liệu trong suốt phiên. Các ca đã đạt ở cả hai bản không cho thấy mức cải thiện riêng của 0.7.0.

## Số liệu từ CLI

| Chỉ số, mỗi bản 27 lượt | 0.6.2 | 0.7.0 |
|---|---:|---:|
| Trung vị thời gian một lượt | 9,982 giây | 10,983 giây |
| Khoảng thời gian | 7,667–14,578 giây | 7,908–16,020 giây |
| Tổng token đầu vào | 381.689 | 380.350 |
| Trong đó đã cache | 265.472 | 263.040 |
| Tổng token đầu ra | 1.491 | 1.338 |
| Trung vị token đầu ra | 49 | 49 |

Bản mới nhanh hơn trong 7/27 cặp. Trung vị chênh lệch theo cặp là +1,095 giây. Thời gian bao gồm khởi động CLI và mạng. Token đầu ra giảm 153 trên tổng 27 lượt, nhưng riêng ca lọc dữ liệu đã giảm 213. Trung vị chênh lệch token theo cặp bằng 0. Không ngoại suy tỷ lệ tiết kiệm sang dự án thực tế hay quy đổi token thành tiền theo bảng giá API.

Đây là phép thử đọc chỉ dẫn trong một lượt. Chưa đo phiên Pi nhiều lượt, kích hoạt skill tự động, công việc thực của agent con hoặc giá trị tăng thêm của Advisor. Muốn đo những phần đó cần giữ nguyên tác vụ và công cụ, quan sát thao tác thực và chấm kết quả trên sản phẩm cuối.
