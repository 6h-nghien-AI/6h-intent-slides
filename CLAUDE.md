# Hướng dẫn cho AI làm việc trong repo này

- Trước khi làm gì, đọc `docs/worklog.md` (mục mới nhất) và `docs/roadmap.md` để biết đang ở đâu.
- Hướng sản phẩm: lõi ở `docs/decisions/0001-*.md` (chọn **cách thể hiện theo ý nghĩa nội dung**, nhịp deck);
  phạm vi v1 ở `docs/decisions/0003-*.md`: đầu vào là **full report / full content**, màu theo **template người dùng**,
  đầu ra trên **Canva**, bắt đầu với **academic**. Không đề xuất thêm theme/style library; muốn đổi hướng thì ghi
  quyết định mới trong `docs/decisions/`.
- Giữ ý là ưu tiên số một: không đổi nghĩa, không thêm ý, mọi ý mức A phải có trên deck (`docs/design/content-fidelity.md`).
- **Repo công khai:** không commit slide mẫu, report, deck của nhóm, ảnh hay thông tin cá nhân. Để trong `private/`.
- `main` được bảo vệ: mọi thay đổi đi qua nhánh → PR → người khác duyệt.
- Tôn trọng ranh giới thư mục theo vai trong `docs/team/roles.md`. Sửa `schema/` cần cả A và B duyệt.
- Tài liệu nội bộ viết tiếng Việt; `id`, tên file code viết tiếng Anh.
- Cuối mỗi buổi có thay đổi đáng kể: thêm mục vào `docs/worklog.md`.
