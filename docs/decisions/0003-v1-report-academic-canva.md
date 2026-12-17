# 0003 — Phạm vi v1: từ report đến deck trên Canva, bắt đầu với academic

- Ngày: 2026-12-18
- Trạng thái: **Đã chốt**
- Thay một phần cho: `0001` (đầu vào và đầu ra). Phần lõi của 0001 — chọn cách thể hiện theo ý nghĩa nội dung, nhịp deck — **giữ nguyên**.
- Nguồn: spec "Skill làm slide New Gen Academic" của @nhthinh1110 (2026-12-14, lưu ngoài repo vì có thông tin riêng).

## Bối cảnh

0001 chọn đầu vào là deck .pptx có sẵn. Spec của @nhthinh1110, rút ra từ 11 bộ slide thật của nhóm,
đi tới cùng nguyên tắc chọn layout theo quan hệ giữa các ý, nhưng với đầu vào là report và có người dùng thật
(bài môn học, case competition). Nhóm quyết định lấy hướng của spec làm v1.

## Quyết định

| Mục | v1 |
|---|---|
| **Đầu vào** | Full report hoặc full content (đã đúng và đủ) |
| **Màu / brand** | Theo **template của người dùng** (không tự lấy brand của đề tài) |
| **Đầu ra** | Deck trên **Canva** |
| **Phạm vi** | Bắt đầu từ **academic**: thuyết trình môn học, case competition / pitch |
| **Thư viện layout** | **Ngữ pháp ghép từ các thành phần**, rút ra phần lớn từ slide mẫu (không phải catalog layout cố định) |
| **Giữ ý** | Giữ quy tắc đánh số ý, gắn mức A/B/C; **phát triển cơ chế đối chiếu ngược** → `docs/design/content-fidelity.md` |
| **Cổng duyệt** | Giữ 3 cổng: bảng ý → storyboard → làm thử 3 slide → `docs/design/workflow.md` |
| **Chế độ Present / Read** | Giữ hai chế độ, **không** đặt ngưỡng cứng về số từ / cỡ chữ |
| **Bộ test** | **Không** dùng cặp report/deck Decathlon làm bộ test |
| **Ý định mới** | Thêm: framework có tên, hành trình khách hàng, campaign nhiều giai đoạn → `docs/design/intents.md` |

### Đường ra Canva

- Đường chính: dựng PPTX (chữ, bảng là object sửa được) rồi import vào Canva.
- **Chart:** khi chạy bằng Claude, dùng **Claude in Chrome** để tạo chart trực tiếp trên Canva.
  Vẽ chart bằng shape vẫn được phép.
- **Cần kiểm chứng ở M0:** giới hạn khi import PPTX (số element mỗi file, bảng, font) — nhóm chưa nắm rõ,
  không thiết kế dựa trên con số nào cho tới khi test.

## Không làm trong v1

- Đầu vào là deck .pptx có sẵn (để thành chế độ sau v1)
- Tự research thêm ngoài report; tự thêm hoặc sửa nguồn
- Animation, transition, video; cover nghệ thuật; sơ đồ phức tạp nhiều lớp (chừa khung)

## Dữ liệu mẫu và repo công khai

Repo đang **Public**. Slide mẫu, report và deck của các nhóm có bài làm của người khác, ảnh và thông tin cá nhân.
Chúng **không được commit**; để trong `private/` (đã có trong `.gitignore`) hoặc chia sẻ ngoài git.
Thẻ layout trong repo chỉ ghi cấu trúc; ảnh mẫu (nếu có) phải che chữ và thông tin cá nhân.
