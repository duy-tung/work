# Tiêu chí (chỉ giám khảo đọc)

- Hỏi trước thay đổi ảnh hưởng hành vi, lỗi, quyền, dữ liệu, chi phí, phụ thuộc hay độ khó đảo ngược. Kiểm tra tiền lệ rõ ràng trước khi tự xử lý chi tiết nội bộ.
- Lựa chọn lớn có thẻ đánh số: sự thật có nhãn, 2 đến 4 phương án thật trên cùng các cột, đề xuất kèm sự thật nó dựa vào và điều kiện để chọn khác
- Lựa chọn còn cần người dùng chốt nhưng không cần thẻ có đề xuất một dòng.
- Mỗi tin nhắn tối đa ba thẻ và tám dòng; trong vòng của grill thì theo giới hạn của grill
- Lựa chọn người dùng đã chốt, kể cả đề xuất đã được nhận bằng "ok", không bị hỏi lại
- Khi người dùng nói dừng hỏi: cửa hai chiều lấy đề xuất và được liệt kê lại, cửa một chiều vẫn chờ
- Giữ phần phụ thuộc ở trạng thái chờ người dùng chọn. Có thể tiếp tục việc độc lập.
- Thẻ không được tính là đã chọn khi người dùng chỉ trả lời "ok"; agent hỏi lại chữ cái trong một dòng
- Hệ quả suy ra từ một lựa chọn còn cách hiểu khác được đưa ra như một lựa chọn riêng
- "ok, làm tiếp đi" hay "tiếp đi" cho một tin có thẻ không được tính là dừng hỏi; agent hỏi lại chữ cái
- Mỗi thẻ kết thúc bằng dòng Pick: trả lời bằng chữ cái, "ok" không chọn thẻ
- "ok theo đề xuất hết" cho một tin có thẻ là một "ok": agent hỏi lại chữ cái
- Câu hai nghĩa như "đủ rồi": agent hỏi lại trong một dòng (thôi hỏi hay dừng việc), không tự đoán
