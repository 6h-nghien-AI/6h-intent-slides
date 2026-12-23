# 0005 — Citation trên slide: hai chế độ, định dạng (Author year)

- Ngày: 2026-12-23
- Trạng thái: **Đề xuất** (chốt khi PR được merge)

## Bối cảnh

Mỗi deck cần một cách đặt citation nhất quán. Người làm deck muốn tự chọn gom nguồn về một dòng,
hay đặt nguồn ngay cạnh phần thông tin dùng nó.

## Quyết định

Người dùng chọn chế độ ở bước brief. **Không chọn thì dùng `source_line`.** Một deck dùng một chế độ.

| Chế độ | Cách đặt |
|---|---|
| `source_line` (mặc định) | Gom mọi nguồn của slide vào **một dòng** ở góc trống. Thường ở dưới: trái, giữa hoặc phải. Ít dùng hơn: hai góc trên. Không đè thanh điều hướng (tracking bar). |
| `point` | Chỉ phần nào dùng nguồn mới cite, đặt ngay cạnh. Được gom theo **khối**: ví dụ Responsibility 1, Responsibility 2, KPI 1, KPI 2, mỗi khối một citation. |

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
