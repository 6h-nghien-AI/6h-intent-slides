# 0005 — Citation trên slide: ba chế độ, định dạng (Author year)

- Ngày: 2026-12-23
- Trạng thái: **Đề xuất** (chốt khi PR được merge)

## Bối cảnh

Mỗi deck cần một cách đặt citation nhất quán. Người làm deck muốn tự chọn gom nguồn về một dòng,
hay đặt nguồn ngay cạnh phần thông tin dùng nó.

## Quyết định

Người dùng chọn chế độ ở bước brief. **Không chọn thì dùng `point`.** Ưu tiên một deck dùng một chế độ (`point` hoặc `source_line`).

| Chế độ | Cách đặt |
|---|---|
| `point` (mặc định) | Chỉ phần nào dùng nguồn mới cite, đặt ngay cạnh. Được gom theo **khối**: ví dụ Responsibility 1, Responsibility 2, KPI 1, KPI 2, mỗi khối một citation. |
| `source_line` | Gom mọi nguồn của slide vào **một dòng** ở góc trống. Thường ở dưới: trái, giữa hoặc phải. Ít dùng hơn: hai góc trên. Không đè thanh điều hướng (tracking bar). |
| `hybrid` (hạn chế) | Một slide có cả citation tại chỗ lẫn dòng nguồn. **Chỉ dùng khi người dùng chọn**, AI không tự chuyển sang. |

### Khi nào nên dùng `source_line`

`point` chuyên nghiệp hơn nên được ưu tiên. AI **gợi ý** `source_line` ở cổng duyệt khi:

- một nguồn dùng cho từ 3 thông tin trở lên, hoặc
- slide có trên 10 trích dẫn trong text.

Người dùng quyết; họ cũng có thể chọn `source_line` chỉ để làm cho nhanh.

**Còn mở:** cơ chế và điều kiện tách cho `hybrid` (nguồn nào xuống dòng cuối, nguồn nào ở tại chỗ). Chốt sau khi thử trên slide thật.

### Định dạng

| Trường hợp | Viết |
|---|---|
| Một tác giả | `(Nguyen 2024)` |
| Hai tác giả | `(Nguyen and Tran 2024)` |
| Từ ba tác giả | `(Nguyen et al. 2024)` |
| Nhiều nguồn trong một dòng | `(Nguyen 2024; Tran 2023)` |
| Không có năm | `(Nguyen n.d.)` |

- Luôn là `(Author year)`, **không** viết `Author (year)`, kể cả khi report viết kiểu đó.
- Chỉ đổi cách trình bày. Tác giả và năm giữ đúng như report; không tự thêm hay sửa nguồn (0003).

## Hệ quả

- Layout phải chừa chỗ cho slot `citation` (`schema/representation.schema.json`).
- Phần tử citation mang `role: citation` và `sources`, nhưng **không tính là đã phủ ý** (lớp 1).
