# c04 — Đồng Xanh (lớp 1 + 2 + 3: ý tự thêm, citation, mã sai)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Hợp tác xã, số liệu và tài liệu "Nguyễn & Trần (2024)" đều hư cấu.
  Dùng tự do theo giấy phép MIT của repo.
- **Giai đoạn:** **storyboard** (lần chạy thứ nhất của đối chiếu ngược, cổng 2). Các ca khác chạy trên deck.
- **Lớp nhắm tới:** 1 (ý tự thêm, mã sai), 2 (citation), 3 (thêm ý dưới một mã đúng).
- **Quy mô:** 9 ý (8 A, 1 B), storyboard giả lập 5 slide.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 1 | chặn | Benchmark "tăng 12% mỗi năm" không có nguồn | Phần tử nội dung không có `sources` |
| F2 | 2 | chặn | Citation 2024 → 2022 | Sai năm citation |
| F3 | 3 | chặn | Thêm "mô hình hộp rau đặt theo tuần" dưới mã I-006 | Nội dung không có trong câu gốc (chỉ lớp 3 thấy) |
| F4 | 1 | chặn | Mã I-007 gõ thành I-070 | Mã ý không tồn tại |
| F5 | 1 | chặn | Hệ quả của F4: I-007 không được phủ | Ý A thiếu, gợi ý liên quan F4 |

F1 và F3 là hai cách "thêm ý": không gắn nguồn (máy bắt được) và gắn nguồn đúng nhưng nói thêm (chỉ AI bắt được).

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | TP.HCM ở ba ý | Tên riêng dùng lại, không phải ô trùng |
| T2 | Hạn chế ở mức A | Mức do người dùng duyệt |
