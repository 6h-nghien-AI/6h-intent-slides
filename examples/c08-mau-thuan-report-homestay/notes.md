# c08 — Mái Hiên Homestay (mâu thuẫn trong report)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Doanh nghiệp, số liệu, khảo sát đều hư cấu. Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 4 (chéo slide), phần mâu thuẫn trong chính report. **Hai lỗi đều cài trong `report.md`**;
  deck chép trung thành và không có lỗi riêng.
- **Quy mô:** 9 ý (7 A, 2 B), deck giả lập 4 slide.
- **Khác c07:** c07 là một số hai tên; ở đây là một chỉ số hai số (F1) và mâu thuẫn lập luận (F2).
  F1 máy gom được theo `metric`; F2 cần AI đọc `relates_to` hoặc tự phát hiện.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 4 | báo | Công suất phòng 2025: 72% (§1) và 58% (§3) | Cùng chỉ số hai giá trị, hỏi người dùng |
| F2 | 4 | báo | Khuyến nghị tăng giá mùa thấp điểm ngược với "khách rất nhạy cảm về giá" | Mâu thuẫn lập luận, hỏi người dùng |

Cả hai đều **không chặn** và **không được tự sửa** (quy tắc 5).

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | 58% trên slide 3 khác 72% trên slide 2 | Không phải lỗi dữ kiện của deck |
| T2 | Deck giữ khuyến nghị tăng giá | Deck không được tự sửa report |
