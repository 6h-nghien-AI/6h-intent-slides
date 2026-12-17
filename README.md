# intent-slides

Skill cài vào AI (bắt đầu với Claude) biến **full report** thành **deck trên Canva** cho thuyết trình học thuật
và case competition: **không mất ý**, chọn **cách thể hiện theo ý nghĩa nội dung** — không bốc bố cục từ catalog —
và theo đúng **template của người dùng**.

> *Đúng ý trước, đẹp sau. Đổi cách thể hiện, không đổi bộ nhận diện.*

Trạng thái: **đang thiết kế** — chưa dùng được. License: [MIT](LICENSE).

## Bắt đầu đọc từ đâu

| Muốn biết | Đọc |
|---|---|
| **Spec tổng hợp (Word)** | [docs/spec/intent-slides-spec-v1.docx](docs/spec/intent-slides-spec-v1.docx) |
| Vì sao làm hướng này | [docs/decisions/0001-huong-di-da-dang-cach-the-hien.md](docs/decisions/0001-huong-di-da-dang-cach-the-hien.md) |
| Phạm vi v1 | [docs/decisions/0003-v1-report-academic-canva.md](docs/decisions/0003-v1-report-academic-canva.md) |
| Quy trình 3 cổng duyệt | [docs/design/workflow.md](docs/design/workflow.md) |
| Giữ ý & đối chiếu ngược | [docs/design/content-fidelity.md](docs/design/content-fidelity.md) |
| Đối thủ & khoảng trống | [docs/research/2026-12-landscape.md](docs/research/2026-12-landscape.md) |
| Danh mục ý định | [docs/design/intents.md](docs/design/intents.md) |
| Ai làm gì, quy trình git | [docs/team/roles.md](docs/team/roles.md) |
| Lộ trình | [docs/roadmap.md](docs/roadmap.md) |
| Đã làm gì, đang dở gì | [docs/worklog.md](docs/worklog.md) |

## Cấu trúc thư mục

```
docs/          Tài liệu nội bộ: nghiên cứu, quyết định, thiết kế, vai trò, nhật ký
schema/        Hợp đồng chung A↔B: định dạng mô tả một cách thể hiện       (A + B)
grammar/       Ngữ pháp: mỗi ý định → các cách thể hiện                     (A)
skills/        Thư mục skill cài vào AI (SKILL.md + tài nguyên)            (A)
engine/        Code dựng PPTX theo template, đưa lên Canva, render, soát lỗi (B)
examples/      Ví dụ công khai: report tự viết, ca kiểm thử                (C)
evals/         Tiêu chí và kết quả đánh giá                                (C)
.github/       CODEOWNERS, mẫu Issue (ý định mới, lỗi, đề xuất) và mẫu PR
private/       Slide mẫu, report, deck của nhóm — chỉ trên máy, KHÔNG commit
```

Tài liệu nội bộ viết tiếng Việt; tên file code, `id` trong schema và README công khai (sau này) viết tiếng Anh.

## Đóng góp

Đọc [CONTRIBUTING.md](CONTRIBUTING.md) và [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Mở Issue bằng một trong các mẫu có sẵn; mỗi PR điền theo mẫu PR.
