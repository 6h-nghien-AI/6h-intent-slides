# engine/ — Dựng deck và đưa lên Canva (vai B)

Theo quyết định 0003: đầu vào là report + **template của người dùng**, đầu ra trên **Canva**.
Viết bằng **python-pptx** (quyết định 0004).

## Cài và chạy

```bash
cd engine
pip install -r requirements.txt
python -m pytest -q                      # test; test render tự bỏ qua nếu thiếu LibreOffice

python -m intent_engine template <template.pptx> -o tokens.json   # màu, font, layout, placeholder
python -m intent_engine readback <deck.pptx> -o deck.json         # chữ, sources, notes, độ phủ mã ý
python -m intent_engine render   <deck.pptx> out/png              # PNG từng slide
```

Render cần LibreOffice (`soffice`) và poppler (`pdftoppm`) trong PATH.

## Cấu trúc

| File | Việc |
|---|---|
| `intent_engine/helpers.py` | Dựng chữ, bullet, shape, đường, bảng, notes. Mỗi phần tử chữ nhận `sources` |
| `intent_engine/template.py` | Đọc template .pptx ra token JSON (vị trí placeholder theo tỉ lệ 0–1, khớp `regions` của schema) |
| `intent_engine/readback.py` | Đọc ngược deck cho đối chiếu lớp 1 (phủ) và 2 (dữ kiện); `idea_coverage()` trả mã ý → slide |
| `intent_engine/render.py` | LibreOffice → PDF → PNG |
| `tests/` | Deck mẫu 1 slide (số liệu tự đặt) và test cho từng phần |
| `checks/build_canva_check.py` | Dựng deck 3 slide để import vào Canva kiểm bullet, alt text, slide mẫu |
| `m0/` | Script và kết quả M0 (thử import Canva). Giới hạn thụt lề bullet cấp 2 ở M0 đã hết khi dùng bullet thật, xem bên dưới |

## Quy ước rút ra từ M0

`helpers.py` đã làm sẵn những điều sau, renderer không cần tự nhớ:

- **Bullet thật** (`buChar`). Canva đọc thành list lồng nhau, giữ thụt lề cấp 2 và cỡ chữ (cấp 2 nhỏ hơn 12,5%).
  Canva tự đổi ký tự cấp 2 thành `◦`, nên engine dùng sẵn `◦`.
- **Canh chữ trong shape luôn ghi rõ** (mặc định giữa, giữa), vì Canva canh trái nếu không ghi.
- **Bảng không dùng style theme**: tắt sọc hàng và màu mặc định, kẻ viền và tô hàng đầu theo tham số.
- **Shape và đường không bóng đổ** kế thừa từ theme; màu đường ghi rõ.
- **Font**: dùng tên có sẵn trên Canva. "Be Vietnam Pro" bị Canva đổi thành "Be Vietnam".
- **`sources`** lưu trong alt text của shape: `sources: I-012, I-013`. Phần tử không mang nội dung (cột chart,
  khung) để trống.

Ảnh LibreOffice không giống hệt Canva: dùng để bắt tràn chữ, chồng phần tử, khoảng trống,
không thay được bước xem trên Canva.

## Kết quả kiểm trên Canva (2026-12-20)

Deck dựng bằng `checks/build_canva_check.py`, import bằng tay vào Canva, soát bằng Claude in Chrome.

| Phần tử | Kết quả | Ghi chú |
|---|---|---|
| Bullet thật 2 cấp | giữ được | Thành list lồng nhau của Canva, sửa được. Thụt lề cấp 2 và thụt lề treo khi xuống dòng còn nguyên |
| Cỡ chữ cấp 2 | giữ được | Tỉ lệ cấp 2 / cấp 1 vẫn 0,875 |
| Ký tự bullet | giới hạn | Cấp 1 còn `•`. Cấp 2 bị Canva đổi `–` thành `◦` (đã đổi engine sang `◦`) |
| Alt text `sources` | giữ được | Đủ trên textbox, shape, bảng, ở cả 3 slide. Phần tử không có mã thì không có alt text. Canva giới hạn alt text 250 ký tự |
| Notes `[IDEA:..]` | giữ được | Như M0. Canva giới hạn notes 5000 ký tự |
| Chữ canh giữa trong shape | giữ được | Lỗi canh trái của M0 hết khi ghi canh lề rõ |
| Bóng shape, style bảng | giữ được | Không bóng, bảng đúng màu và viền, ô gộp còn |

Hệ quả: mã ý đi theo deck sang Canva được bằng alt text (câu hỏi mở trong `content-fidelity.md` mục 5).
Một phần tử nên mang tối đa khoảng 30 mã ý để vừa 250 ký tự.

## Việc tiếp theo

1. Kiểm tràn chữ tự động từ readback + kích thước khung (ước lượng số dòng theo cỡ chữ).
2. Renderer đầu tiên theo `grammar/` khi schema v1 chốt: đọc `regions` tỉ lệ, áp lên layout của template.
3. Hàm dựng deck từ storyboard JSON (chờ định dạng storyboard của M2).
