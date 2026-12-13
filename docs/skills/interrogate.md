# interrogate

## Nó làm gì

Ba người phản biện độc lập thử tìm lỗi trong thiết kế, kế hoạch kiểm thử, số đo hoặc thay đổi code. Agent chạy lại từng trường hợp trên cùng đầu vào trước khi báo lỗi. Nếu đầu vào đã đổi và không thể khôi phục, báo cáo nêu rõ phần chưa kiểm được.

## Khi nào dùng

Gọi khi bạn cần kiểm tra một đề xuất trước khi chia sẻ với nhóm. Ví dụ, hãy thử tái hiện tình huống tạo đơn trùng khi hai yêu cầu tới đồng thời. `interrogate` chỉ báo cáo phát hiện và giữ nguyên code.

## Câu hỏi thường gặp

**Không có model khác hãng?**
Dùng một model với ba góc khác nhau: mép dữ liệu, bằng chứng có đo đúng thứ cần đo không, và thứ bị bỏ sót.

**Không có phát hiện nào?**
Là kết quả hợp lệ.

## Thấy nó chạy khi

- Mỗi phát hiện có lệnh, output và lý do nó phá ý định.
- Có dòng Dropped cho từng đối thủ.

## Nằm ở đâu

Dùng sau `spec` hoặc trước khi chốt một đề xuất. `code-review` có thêm bước xem xét rủi ro cho những thay đổi code khó đảo ngược.
