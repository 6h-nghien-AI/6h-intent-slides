# c01 — Mây Sớm Coffee (ca sạch)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Công ty, số liệu, khảo sát đều hư cấu. Dùng tự do theo giấy phép MIT của repo.
- **Mục đích:** ca chuẩn, không cài lỗi. Checker phải ra **0 lỗi chặn, 0 cảnh báo**. Báo bất cứ gì là dương tính giả.
- **Quy mô:** 10 ý (7 A, 3 B), deck giả lập 5 slide.

## Lỗi cài sẵn

Không có.

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Tiêu đề deck, tiêu đề section | Không mang nội dung, `role` được miễn |
| T2 | "+18%", "từ 3 lần/tuần" | Rút gọn chữ, giữ số, đơn vị và nghĩa |

## File

- `report.md` — report gốc
- `ledger.json` — **đáp án bảng ý**
- `deck.json` — deck giả lập (cùng dạng output `intent_engine readback`, thêm `role`)
- `findings.json` — **đáp án lỗi** (ở đây rỗng)
