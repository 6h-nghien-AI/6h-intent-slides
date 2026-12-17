# Vai trò và cách làm việc

## Phân công hiện tại (2026-12-17)

| GitHub | Vai |
|---|---|
| `@daohuuloc1405-sudo` | A + B + C (chung) |
| `@nhthinh1110` | A + B + C (chung) |

Chưa chia vai: cả hai cùng phụ trách mọi thư mục, mọi PR cần người còn lại duyệt
(`.github/CODEOWNERS`). Ba vai bên dưới vẫn dùng để **phân loại việc** (nhãn Issue, mẫu PR).
Khi muốn chia rõ, cập nhật bảng này và tách CODEOWNERS theo thư mục.

## Hợp đồng chung giữa A và B

File `schema/representation.schema.json` mô tả mỗi cách thể hiện: `intent`, `representation_id`,
các ô nội dung (slot), ràng buộc (số chữ tối đa, cần ảnh hay không), vùng bố cục theo tỉ lệ.
**Tuần đầu cả nhóm ngồi cùng nhau chốt schema** — sau đó A và B làm song song được.
Sửa schema cần cả A và B duyệt.

## Ba vai

| | **A — Ngôn ngữ thiết kế** | **B — Engine** | **C — Chất lượng & phát hành** |
|---|---|---|---|
| Phụ trách | Danh mục ý định, các cách thể hiện, luật nhịp deck, prompt trong `SKILL.md` | Đọc .pptx (nội dung, master, màu, font), dựng slide bằng python-pptx, render ảnh xem trước, tính dấu vân tay bố cục | Kho deck mẫu, tiêu chí đánh giá, demo trước/sau, README & tài liệu, cài đặt trên Claude/Codex/Cursor, phát hành |
| Thư mục | `docs/design/`, `grammar/`, `skills/` | `engine/` | `examples/`, `evals/`, `docs/` (hướng dẫn người dùng) |
| Sản phẩm giao | `grammar/<intent>.md`: mỗi cách thể hiện ghi khi nào dùng / không dùng, ràng buộc, phác thảo | Mỗi cách thể hiện = một renderer, kèm unit test | ≥10 deck thật trong `examples/`, bảng chấm trong `evals/` |
| Xong khi | B dựng được bố cục chỉ từ spec, không phải hỏi lại | Render đúng trên 3 deck template khác nhau, không phá brand | Mỗi bản phát hành có ảnh trước/sau và điểm không giảm |
| Kỹ năng | Gu thiết kế, tư duy trình bày | Python, cấu trúc OOXML | Tỉ mỉ, viết tài liệu |

**Nếu chỉ có 2 người:** phần đánh giá + kho deck mẫu của C → A (người có gu chấm);
phần cài đặt, CI, phát hành của C → B.

## Vòng đời một cách thể hiện

1. A mở Issue + viết spec trong `grammar/<intent>.md`
2. B làm renderer trong `engine/`
3. C chạy trên kho deck mẫu, chấm điểm
4. Merge vào `main`

## Quy trình git

- Không push thẳng vào `main` (bật branch protection trên GitHub).
- Mỗi việc một nhánh, đặt tên `<vai>/<việc>`, vd. `a/intent-comparison`, `b/renderer-split`.
- PR nhỏ, merge trong 1–2 ngày. Mỗi sáng kéo `main` mới về trước khi làm.
- Quản lý việc bằng GitHub Issues + một bảng GitHub Projects (Todo / Doing / Done).
- Họp 30 phút mỗi tuần chốt ưu tiên; ghi kết quả vào `docs/worklog.md`.
