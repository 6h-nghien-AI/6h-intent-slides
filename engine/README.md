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
| `m0/` | Script và kết quả thử import Canva (PR #6) |

## Quy ước rút ra từ M0

`helpers.py` đã làm sẵn những điều sau, renderer không cần tự nhớ:

- **Bullet thật** (`buChar`). Canva bỏ thụt lề (`marL`), nên cấp 2 dùng ký tự `–` và chữ nhỏ hơn 12,5% để vẫn
  phân biệt được sau khi import.
- **Canh chữ trong shape luôn ghi rõ** (mặc định giữa, giữa), vì Canva canh trái nếu không ghi.
- **Bảng không dùng style theme**: tắt sọc hàng và màu mặc định, kẻ viền và tô hàng đầu theo tham số.
- **Shape và đường không bóng đổ** kế thừa từ theme; màu đường ghi rõ.
- **Font**: dùng tên có sẵn trên Canva. "Be Vietnam Pro" bị Canva đổi thành "Be Vietnam".
- **`sources`** lưu trong alt text của shape: `sources: I-012, I-013`. Phần tử không mang nội dung (cột chart,
  khung) để trống.

Ảnh LibreOffice không giống hệt Canva: dùng để bắt tràn chữ, chồng phần tử, khoảng trống,
không thay được bước xem trên Canva.

## Việc tiếp theo

1. Kiểm trên Canva: bullet thật (`buChar`) và alt text `sources` có còn sau khi import không.
2. Kiểm tràn chữ tự động từ readback + kích thước khung (ước lượng số dòng theo cỡ chữ).
3. Renderer đầu tiên theo `grammar/` khi schema v1 chốt: đọc `regions` tỉ lệ, áp lên layout của template.
4. Hàm dựng deck từ storyboard JSON (chờ định dạng storyboard của M2).
