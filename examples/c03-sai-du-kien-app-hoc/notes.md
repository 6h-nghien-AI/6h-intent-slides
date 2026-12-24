# c03 — LinguaNhanh (lớp 2: dữ kiện)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Công ty, số liệu đều hư cấu; tên trường đại học chỉ dùng làm tên riêng để
  kiểm so khớp, không có chương trình hợp tác thật nào. Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 2 (dữ kiện). Mọi phần tử đều gắn đúng mã ý, nên lớp 1 không thấy gì. Lỗi chỉ lộ ra khi so số,
  đơn vị, tên riêng với `facts`.
- **Quy mô:** 8 ý (7 A, 1 B), deck giả lập 4 slide.
- **Điểm về cách tách ý:** "210.000 người dùng … và doanh thu 8,4 tỷ đồng" tách thành I-002 và I-003.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 2 | chặn | Thêm "gấp 3 lần năm 2024" | Số lạ 3 và 2024, không có trong dữ kiện |
| F2 | 2 | chặn | 8,4 tỷ → 8,1 tỷ | Sai số |
| F3 | 2 | chặn | 6 điểm phần trăm → 6% | Đổi đơn vị |
| F4 | 2 | chặn | 450 triệu → 450 tỷ | Đổi đơn vị |
| F5 | 2 | chặn | Kinh tế Quốc dân → Kinh tế TP.HCM | Sai tên riêng (script chưa tự kiểm, cần so chuỗi tên) |

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | 30 ngày và 30% cùng một ô | Cùng giá trị, khác đơn vị, cả hai có nguồn |
| T2 | Tiêu đề "Năm 2025" | Tiêu đề section được miễn |
