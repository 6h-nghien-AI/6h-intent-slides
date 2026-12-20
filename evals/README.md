# evals/ — Đánh giá (vai C)

Tiêu chí cho một deck (chốt dần qua M2–M5):

| Hạng mục | Đạt khi | Mức |
|---|---|---|
| **Đủ ý** | Mọi ý mức A có trên deck (đối chiếu ngược lớp 1) | Bắt buộc |
| **Đúng nguồn** | Không sai số liệu, không ý tự thêm, không đổi nghĩa (lớp 2–3) | Bắt buộc |
| **Đúng template** | Màu, font, lưới theo template người dùng | Bắt buộc |
| **Sửa được** | Chữ, bảng, chart chỉnh được trên Canva | Bắt buộc |
| **Hiển thị** | Không tràn, đè, cắt chữ sau khi lên Canva | Bắt buộc |
| **Đúng cách thể hiện** | Cách thể hiện hợp với ý định của slide | Nên đạt |
| **Đa dạng** | Tối đa 2 slide liền nhau cùng một khung | Nên đạt |
| **Khoảng trống** | Không có mảng trống lớn vô chủ đích | Nên đạt |
| **Công sửa tay** | Không quá 2 vòng sửa sau bản đầu | Nên đạt |

Ca kiểm thử dùng report tự viết trong `examples/` (10 ca đối chiếu ngược, xem `examples/README.md`).
`python evals/check_cases.py` kiểm đáp án của bộ ca; `schemas/idea-ledger.schema.json` là format bảng ý. Report thật của nhóm chạy trong `private/`, chỉ ghi kết quả ở đây
(không ghi nội dung).
