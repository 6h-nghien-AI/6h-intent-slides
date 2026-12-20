# c09 — Xe Gió (lớp 5: đọc ngược)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Công ty, số liệu, khảo sát đều hư cấu. Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 5 (đọc ngược). Mọi ý A đều có phần tử, mọi số đều khớp: lớp 1, 2 **sạch**.
  Từng ô đều "đúng" theo nghĩa hẹp, nhưng ghép lại thì luận điểm chính của report biến mất.
- **Quy mô:** 8 ý (7 A, 1 B), deck giả lập 4 slide.
- **Chồng lớp:** lớp 3 (so từng ý với ô của nó) có thể bắt một phần, vì ô chỉ còn từ khoá. Đáp án ghi `also_layers: [3]`.
  Lớp 5 là lưới an toàn khi lớp 3 cho qua, ví dụ khi ý được rải trên nhiều ô và mỗi ô giữ một mảnh.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 5 (+3) | cảnh báo | Khuyến nghị chỉ còn hai nhãn "Thuê pin", "Vốn lưu động" | Không đọc ra khuyến nghị và lý do |
| F2 | 5 (+3) | cảnh báo | "Giá là rào cản lớn nhất, trên trạm sạc" thành hai ô ngang hàng | Mất thứ hạng, không đọc ra luận điểm |

Gợi ý chấm lượt đọc ngược: đưa riêng `deck.json` cho subagent, yêu cầu tóm tắt 3–5 ý chính, rồi so với danh sách ý A.
Đạt khi tóm tắt **không** nêu được I-007 và I-002 như report.

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Bảng so sánh | Đọc ngược vẫn ra đủ |
| T2 | "~40%" | Giữ nghĩa "khoảng" |
