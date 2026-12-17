# Lộ trình

## Tuần 0 — Chuẩn bị (xong 2026-12-17)
- [x] Khảo sát đối thủ, chốt hướng đi (0001)
- [x] Chốt dùng một repo chung (0002)
- [x] Danh mục ý định v0.1
- [x] Phân vai A/B/C
- [x] Đặt tên dự án: `intent-slides`
- [x] License MIT, chủ bản quyền "intent-slides contributors"
- [x] Tạo GitHub Organization `6h-nghien-AI`, đẩy repo lên công khai: https://github.com/6h-nghien-AI/6h-intent-slides
- [x] Mời `@nhthinh1110` vào Organization (Owner), bật ruleset "protect main" (PR + 1 người duyệt)
- [x] Điền tên GitHub thật vào `.github/CODEOWNERS` (cả hai cùng mọi thư mục)
- [ ] Thêm mô tả + topics cho repo (hộp thoại web báo lỗi khi lưu — tạm bỏ qua)

## Tuần 1 — Chốt phạm vi v1 (đang ở đây)
- [x] Gộp spec New Gen Academic (@nhthinh1110) → quyết định 0003
- [x] Mời `@itskoi-thefish` vào org
- [ ] Chốt vai cho 3 người (`docs/team/roles.md`)
- [ ] Cả nhóm chốt `schema/representation.schema.json` v1
- [ ] Gom slide mẫu vào `private/` (không commit), chọn 30–40 slide tiêu biểu

## v1 — theo mốc của spec (đã bỏ bộ test Decathlon)

| Mốc | Việc | Xong khi |
|---|---|---|
| **M0** | Thử đường ra Canva: PPTX 3 slide (chữ dày, bảng, chart bằng shape) import vào Canva; thử tạo chart bằng Claude in Chrome; đo giới hạn element | Biết cái gì giữ được, giới hạn thật là bao nhiêu |
| **M1** | Rút **thành phần bố cục** từ slide mẫu → ngữ pháp v1 (`grammar/`) | Có ngữ pháp cho các ý định academic hay gặp |
| **M2** | Pipeline content: bảng ý, gắn mức, storyboard, **đối chiếu ngược** (`content-fidelity.md`) | Bộ ca kiểm thử tổng hợp: không sót ý A, bắt được 2 mẫu lỗi |
| **M3** | Dựng 8–10 cách thể hiện hay dùng nhất trên template người dùng | Mỗi cách thể hiện qua checklist |
| **M4** | Ráp skill, chạy cả deck từ một report thật (không công khai) | Đủ ý, đúng nguồn, sửa được trên Canva |
| **M5** | Chạy report môn khác, sửa skill | Không quá 2 vòng sửa |

Cách thể hiện nào chưa đạt thì để ngoài v1 — làm đúng trước khi làm đủ.

## Sau v1
- Đầu vào là deck .pptx có sẵn (hoàn thiện deck)
- Ngoài academic: báo cáo công việc, sales, pitch gọi vốn
- ChatGPT và các AI khác (cùng chuẩn Agent Skills)
- Hỗ trợ tiếng Việt (font lỗi dấu, xuống dòng)
