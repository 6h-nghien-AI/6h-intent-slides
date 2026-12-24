# c02 — Giao Xanh (lớp 1: phủ)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Công ty, số liệu đều hư cấu. Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 1 (phủ). Lỗi đếm được hoàn toàn từ `sources` và mã `[IDEA:..]` trong notes.
- **Quy mô:** 11 ý (8 A, 3 B), deck giả lập 4 slide.
- **Điểm về cách tách ý:** câu "120 tài xế và 2.300 đơn mỗi ngày" tách thành I-002 và I-003 (hai luận điểm độc lập,
  content-fidelity mục 2.2 quy tắc 1).

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 1 | chặn | Ý A I-006 (chi phí thay pin 22%) bị bỏ hẳn | I-006 không có phần tử nào |
| F2 | 1 | chặn | Ý A I-007 (70% số đơn) chỉ nằm trong notes | Ý A chỉ trong notes không tính là phủ |
| F3 | 1 | cảnh báo | Ý B I-008 không có trong notes | I-008 thiếu trong notes (không chặn) |

Ghi chú: ý B thiếu trong notes chỉ cảnh báo (chốt 2026-12-20); ý A thiếu (F1, F2) vẫn chặn.

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Khuyến nghị thuê pin (I-009) mất lý do đi kèm | Lỗi gốc đã báo ở F1, không nhân đôi |
