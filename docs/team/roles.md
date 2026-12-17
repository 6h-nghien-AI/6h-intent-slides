# Vai trò và cách làm việc

## Phân công hiện tại (2026-12-18)

Nhóm có **3 thành viên**.

| GitHub | Vai |
|---|---|
| `@daohuuloc1405-sudo` | chưa chốt |
| `@nhthinh1110` | chưa chốt (tác giả spec New Gen Academic) |
| thành viên thứ ba | đã được mời vào org — cập nhật tên GitHub khi nhận lời |

Khi chưa chốt vai, mọi người cùng phụ trách mọi thư mục; mọi PR cần một người khác duyệt (`.github/CODEOWNERS`).
Khi chốt, cập nhật bảng trên và tách CODEOWNERS theo thư mục.

## Ba vai (theo pipeline v1 — quyết định 0003)

| | **A — Thiết kế** | **B — Engine** | **C — Nội dung & chất lượng** |
|---|---|---|---|
| Phụ trách | Rút thành phần bố cục từ slide mẫu, ngữ pháp cách thể hiện, nhịp deck, `SKILL.md` | Đọc template người dùng, dựng PPTX, đưa lên Canva (chart qua Claude in Chrome hoặc shape), render, soát tràn chữ | Bảng ý A/B/C, đối chiếu ngược, `qa-checklist`, ca kiểm thử, chạy report thật, tài liệu người dùng |
| Mốc chính | M1, M3 | **M0 (làm đầu tiên)**, M3 | M2, M4, M5 |
| Thư mục | `docs/design/`, `grammar/`, `skills/` | `engine/` | `examples/`, `evals/`, `docs/design/content-fidelity.md` |
| Sản phẩm giao | `grammar/<intent>.md` theo `_template.md` | Renderer cho mỗi cách thể hiện, kèm kiểm thử | Bộ ca kiểm thử (report tự viết, cài sẵn lỗi), bảng chấm trong `evals/` |
| Xong khi | B dựng được bố cục chỉ từ spec, không phải hỏi lại | Deck lên Canva không tràn/đè chữ, đúng template, sửa được | Đối chiếu ngược bắt được mọi lỗi cài sẵn |

## Hợp đồng chung giữa A và B

`schema/representation.schema.json` mô tả mỗi cách thể hiện: `intent`, `id`, các ô nội dung (slot),
ràng buộc (số chữ tối đa, cần ảnh hay không), vùng bố cục theo tỉ lệ. Chốt cùng nhau trước khi A và B làm song song.
Sửa schema cần cả A và B duyệt.

## Vòng đời một cách thể hiện

1. A mở Issue (mẫu "Cách thể hiện mới") + viết spec trong `grammar/<intent>.md`
2. B làm renderer trong `engine/`, thử trên Canva
3. C chạy trên ca kiểm thử trong `examples/` (và report thật trong `private/`), chấm theo `evals/`
4. PR → người khác duyệt → merge

## Quy trình git

- Không push thẳng vào `main` — luật "protect main" bắt PR + 1 người duyệt.
- Mỗi việc một nhánh: `<vai>/<việc>` (vd. `a/intent-comparison`, `b/canva-m0`) hoặc `docs/<việc>` cho tài liệu.
- PR nhỏ, merge trong 1–2 ngày; điền đủ mẫu PR; xoá nhánh sau khi merge. Mỗi sáng kéo `main` mới về.
- **Repo công khai:** trước khi commit, kiểm tra không có slide mẫu, report, deck của nhóm, ảnh hay thông tin cá nhân.
  Những thứ đó để trong `private/`.
- Quản lý việc bằng GitHub Issues + một bảng GitHub Projects (Todo / Doing / Done).
- Họp 30 phút mỗi tuần chốt ưu tiên; ghi kết quả vào `docs/worklog.md`.
