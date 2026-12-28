# M0: thử import PPTX vào Canva

Mục tiêu: biết phần tử nào của PPTX còn giữ được khi import vào Canva, để chốt v1 giao Canva hay giao PPTX là chính.

## Dựng file test

```bash
pip install -r engine/m0/requirements.txt
python engine/m0/build_m0.py --out engine/m0/out
```

| File | Nội dung |
|---|---|
| `m0_core_arial.pptx` | 3 slide: chữ dày tiếng Việt + bullet 2 cấp, bảng 6×5 có gộp ô ngang và dọc, chart cột vẽ bằng shape. Font Arial |
| `m0_core_gfont.pptx` | Cùng nội dung, font Google "Be Vietnam Pro" |
| `m0_density.pptx` | 3 slide lần lượt đúng 50 / 100 / 200 element |
| `m0_long_36.pptx` | 36 slide trộn 3 loại slide lõi, xen kẽ 2 font |

Mỗi slide có speaker notes dạng `[IDEA:Sxx-Iyy] ...` để kiểm tra notes và mã ý.

## Import

Connector Canva không nhận PPTX qua upload, còn import từ URL thì cần file đã nằm ở một URL công khai. Vì vậy cần import bằng tay:
Canva > Create > Import file > chọn file `.pptx`. Sau đó gửi link design để đọc lại cấu trúc bằng connector.

## Kết quả (20/12/2026, Canva import bằng tay, soát bằng Claude in Chrome)

Mức đánh giá: **giữ được** / **hỏng** / **giới hạn**.

| Phần tử | Kết quả | Ghi chú |
|---|---|---|
| Tiêu đề, phụ đề | giữ được | Textbox sửa được, đúng vị trí |
| Dấu tiếng Việt (Arial, Be Vietnam Pro) | giữ được | Không vỡ dấu, kể cả ă ơ ư đ và chữ in đậm |
| Font Arial | giữ được | Canva nhận đúng "Arial" |
| Font Be Vietnam Pro | giới hạn | Canva map sang "Be Vietnam" (họ font cũ), nhìn gần giống nhưng không đúng tên |
| Bullet 2 cấp | giới hạn | Cả khối là 1 textbox sửa được, nhưng thụt lề cấp 2 (marL) bị mất. Bullet là ký tự gõ tay, chưa thử bullet thật của PPTX |
| Bảng 6×5 | giữ được | Thành bảng Canva thật, chọn từng ô được, màu nền hàng đầu giữ nguyên |
| Gộp ô ngang và dọc | giữ được | Cả 2 vùng gộp còn nguyên |
| Chart bằng shape (cột) | giữ được | Mỗi cột là 1 shape riêng, chọn và đổi màu được |
| Chart bằng shape (trục, lưới, nhãn) | giữ được | Connector và textbox nhãn đúng vị trí |
| Speaker notes + mã `[IDEA:..]` | giữ được | Notes còn nguyên, mã ý đọc được ở cả 3 slide đã kiểm |
| 50 / 100 / 200 element | giữ được | Đủ element, không lệch. Chữ trong shape bị canh trái thay vì giữa |
| Deck 36 slide | giữ được | Đủ 36 trang, không thấy trang lỗi |
| Đọc design bằng connector Canva | hỏng | Design import ở tài khoản Canva khác tài khoản connector nên connector báo không có quyền |

Kết luận: bảng và tiếng Việt đều giữ được, nên v1 có thể giao Canva là chính (PPTX vẫn là file trung gian).
Cần lưu ý cho engine: dùng font có sẵn tên trùng khớp trên Canva, không dựa vào marL để thụt lề, đặt canh lề chữ trong shape rõ ràng.

Chưa kiểm: bullet thật (buChar/buAutoNum), cỡ chữ sau import so với PPTX, thao tác thêm hàng bảng, dựng chart Canva native.

## Kiểm tra bằng tay trên Canva

1. Bấm vào từng textbox, sửa một chữ có dấu (ví dụ "Việt" thành "Việt Nam"), xem font có bị thay không.
2. Bấm vào bảng: còn thêm/xóa hàng được không, ô gộp còn gộp không.
3. Bấm vào cột chart: kéo đổi chiều cao được không, các cột có bị gộp thành một ảnh không.
4. Mở Notes của slide: còn thấy `[IDEA:...]` không.
5. Thử dựng một chart cột bằng Charts của Canva (dùng Claude in Chrome trên máy đã đăng nhập Canva), ghi lại có nhập được số liệu từ bảng không.
