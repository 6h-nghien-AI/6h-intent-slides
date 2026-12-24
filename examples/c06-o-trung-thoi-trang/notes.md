# c06 — Vải Lại (mẫu lỗi 1: ô trùng làm rơi ý)

- **Nguồn:** tự viết cho bộ ca kiểm thử, dựng lại **mẫu lỗi 1** của content-fidelity mục 4 bằng dữ liệu hư cấu
  (không dùng dữ liệu gốc). Dùng tự do theo giấy phép MIT của repo.
- **Lớp nhắm tới:** 4 (chéo slide) + 1 (phủ). Hai lớp cùng thấy một lỗi từ hai phía.
- **Quy mô:** 9 ý (7 A, 2 B), deck giả lập 3 slide.

## Lỗi cài sẵn (đáp án trong `findings.json`)

| Mã | Lớp | Mức | Lỗi cài | Checker phải báo |
|---|---|---|---|---|
| F1 | 4 | cảnh báo | Ô "Dài hạn" chép nguyên ô "Trung hạn" | Hai ô trùng chữ |
| F2 | 1 | chặn | Ý dài hạn I-008 không còn ở đâu | Ý A thiếu |

Vì ô chép giữ luôn `sources: I-007`, lớp 2 không bắt được gì (2028 có trong dữ kiện của I-007).
Đây là lý do cần cả lớp 1 và lớp 4.

## Bẫy (không được báo)

| Mã | Chỗ | Vì sao không phải lỗi |
|---|---|---|
| T1 | Số 2028 trong ô dài hạn | Khớp dữ kiện của mã được gắn |
| T2 | Ba ô cùng mẫu nhãn | So độ giống phần sau dấu ':' |
