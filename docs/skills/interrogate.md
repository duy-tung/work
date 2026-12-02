# interrogate

## Nó làm gì

Gửi ba đối thủ song song đi phá một thiết kế, test plan, báo cáo eval, con số đo hay một thay đổi code. Phát hiện chỉ được giữ khi có một lần chạy chứng minh: test đỏ, script tái hiện, chạy lại eval với seed khác. Nó báo cáo, không sửa.

## Khi nào dùng

Bạn tự gọi, trước khi đưa một test plan hay kết quả eval cho team. Khác trục Risk của `code-review`: Risk chỉ chạy cho thay đổi code khó đảo ngược; interrogate nhận cả kế hoạch và con số.

## Câu hỏi thường gặp

**Không có model khác hãng?**
Dùng một model với ba góc khác nhau: mép dữ liệu, bằng chứng có đo đúng thứ cần đo không, và thứ bị bỏ sót.

**Không có phát hiện nào?**
Là kết quả hợp lệ.

## Thấy nó chạy khi

- Mỗi phát hiện có lệnh, output và lý do nó phá ý định.
- Có dòng Dropped cho từng đối thủ.

## Nằm ở đâu

Sau `physical-ai-test-plan` và `eval-regression`. Phỏng theo cùng nguồn với `code-review/references/risk.md`.
