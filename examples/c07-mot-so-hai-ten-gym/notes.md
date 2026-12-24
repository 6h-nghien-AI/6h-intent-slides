# c07 — FitNhà (mẫu lỗi 2: một số liệu, hai tên gọi)

- **Nguồn:** tự viết cho bộ ca kiểm thử, dựng lại **mẫu lỗi 2** của content-fidelity mục 4 bằng dữ liệu hư cấu.
  Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 4 (chéo slide). F1 là lỗi **của report** (cài trong `report.md`), F2 là lỗi của deck.
- **Quy mô:** 8 ý (7 A, 1 B), deck giả lập 4 slide.
- **Cách máy bắt F1:** dữ kiện số mang `metric`. Gom theo (giá trị, đơn vị): 68% có hai `metric` khác nhau → nghi vấn.
  Lớp 4 đưa nghi vấn cho AI xem; ở đây đúng là một số hai tên nên báo người dùng.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 4 | báo | Report gọi 68% bằng hai tên (§2, §4) | Một số hai tên, hỏi người dùng, không tự sửa |
| F2 | 4 | cảnh báo | Deck đổi "hội viên" thành "khách tập" ở hai ô | Thuật ngữ lệch |

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Một ô mang hai mã ý | Hợp lệ |
| T2 | Deck giữ cả hai tên gọi | Deck không được tự sửa mâu thuẫn của report |
