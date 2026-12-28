# 0004 — Engine viết bằng python-pptx

- Ngày: 2026-12-20
- Trạng thái: **Đã chốt** (nhóm chọn sau khi xem trang so sánh)
- Liên quan: `0003` (đầu vào template, đầu ra Canva), `docs/design/content-fidelity.md` (đối chiếu ngược)

## Bối cảnh

Việc 5 của Tuần 1 là chọn thư viện dựng PPTX cho `engine/`. Hai ứng viên: **python-pptx** (Python)
và **pptxgenjs** (Node). Nhóm đã chạy thử cùng một slide (bullet 2 cấp, bảng gộp ô, chart vẽ bằng shape,
chữ canh giữa trong shape, notes có mã ý) bằng cả hai, render qua LibreOffice, và so theo 10 tiêu chí.

## Quyết định

Engine viết bằng **python-pptx**, một ngôn ngữ cho cả ba việc: đọc template, dựng deck, đọc ngược deck.

## Lý do

| Tiêu chí | python-pptx | pptxgenjs |
|---|---|---|
| Đọc template .pptx của người dùng (spec mục 2) | Có: mở file, lấy layout, placeholder, màu và font theme | Không: chỉ tạo file mới |
| Đọc ngược deck đã sinh cho đối chiếu lớp 1–2 | Có, cùng thư viện | Không, cần thêm công cụ khác |
| Bảng gộp ô, shape, notes | Có | Có |
| Bullet thật nhiều cấp | Phải ghi XML (đã viết trong `helpers.py`) | Có sẵn |
| Độ dài code cho cùng một slide | ~45 dòng | ~25 dòng |
| Render PNG để tự soát | LibreOffice → PDF → pdftoppm | Như nhau |

Hai việc chỉ python-pptx làm được đều nằm trên đường găng của v1. Điểm yếu của nó (code dài, bullet,
style bảng và bóng shape mặc định của theme) được gói trong `engine/intent_engine/helpers.py`.
Script M0 (`engine/m0/build_m0.py`) cũng đã viết bằng Python.

## Hệ quả

- `engine/` là package Python `intent_engine` (Python ≥ 3.10, `python-pptx==1.0.2`).
- `docs/spec/build-spec.js` vẫn dùng Node: đó là script làm tài liệu, không phải engine.
- `sources` (mã ý) của từng phần tử lưu trong alt text của shape (`sources: I-012, I-013`) để đọc ngược;
  mã ý mức B ghi trong notes dạng `[IDEA:I-020]`. Canva giữ notes khi import (M0); alt text chưa kiểm.
- Bản phát hành gần nhất của python-pptx là 1.0.2 (8/2024). Nếu cần sửa lỗi thư viện, ghim bản và vá
  qua XML trong `helpers.py`, không fork.

## Khi nào xem xét lại

Khi template chủ yếu đến ở dạng PDF hoặc ảnh **và** đối chiếu ngược chỉ chạy trên storyboard JSON
(không đọc file .pptx đầu ra). Khi đó lợi thế đọc file không còn dùng tới.
