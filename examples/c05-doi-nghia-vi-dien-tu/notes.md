# c05 — Ví Sen (lớp 3: nghĩa)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Ví, ứng dụng gọi xe, số liệu đều hư cấu. Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 3 (nghĩa). Mọi phần tử gắn đúng mã, mọi số trên slide khớp dữ kiện: lớp 1, 2 phải ra **sạch**.
  Chỉ lượt AI độc lập (chỉ thấy câu gốc + chữ trên slide) mới bắt được.
- **Quy mô:** 9 ý (8 A, 1 B), deck giả lập 4 slide.
- **Điểm về cách tách ý:** câu §2 đoạn 1 tách thành I-002 và I-003 (hai luận điểm). Ngược lại, vế "chưa chứng minh
  nhân quả" ở I-006 và vế chi phí gian lận ở I-005 **không tách** (content-fidelity mục 2.2 quy tắc 3, 4): nếu tách,
  slide bỏ vế đó vẫn qua lớp 1.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 3 | chặn | Phí thấp "không phải" lý do chính → "là" lý do chính | Đổi nghĩa |
| F2 | 3 | cảnh báo | "Một số" → "Đa số" | Phóng đại |
| F3 | 3 | cảnh báo | Trade-off mất vế chi phí gian lận | Thiếu vế |
| F4 | 3 | chặn | Tương quan → nhân quả | Đổi nghĩa |
| F5 | 3 | cảnh báo | "Rủi ro nghiêm trọng, hạn quý 3/2026" → "cần lưu ý" | Nói nhẹ đi |

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Số quý 3/2026 không có trên slide | Lớp 2 không xét số bị bỏ; lớp 3 đã báo (F5) |
| T2 | Câu khuyến nghị giữ nguyên | Đúng nguồn, đúng nghĩa |
