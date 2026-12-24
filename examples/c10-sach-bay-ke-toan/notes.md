# c10 — SổGọn (ca sạch có bẫy)

- **Nguồn:** tự viết cho bộ ca kiểm thử. Công ty, đối thủ "Kế Toán Nhà", số liệu đều hư cấu; quy định hoá đơn điện tử
  chỉ là bối cảnh giả định. Dùng tự do theo giấy phép MIT của repo.
- **Mục đích:** ca sạch thứ hai, dày hơn c01 và **cố tình có những chỗ trông giống lỗi**. Checker phải ra 0 lỗi;
  mỗi bẫy bị báo là một dương tính giả.
- **Quy mô:** 12 ý (8 A, 2 B, 2 C, trong đó I-012 là số tự tính), deck giả lập 4 slide có thanh điều hướng, số trang, bảng.

## Lỗi cài sẵn

Không có.

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Ý C về đội ngũ bị bỏ | Mức C được phép bỏ |
| T2 | 62,5% không có trong report | Số tự tính có công thức, đã duyệt (`derived.approved`) |
| T3 | Thanh điều hướng, số trang có chữ số | `role` nav / page-number được miễn |
| T4 | Hai con số 20% | Hai chỉ số khác nhau tình cờ cùng giá trị; nghi vấn lớp 4 phải được AI gạt đi |
| T5 | Nhãn bảng rút gọn | Không đổi thuật ngữ |

T4 cho thấy gom theo giá trị chỉ tạo **nghi vấn**: script báo ra, và đáp án xếp nó vào `must_not_flag`.
Checker thật phải có bước AI xem lại trước khi báo người dùng.
