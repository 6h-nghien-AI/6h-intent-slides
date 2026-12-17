# intent-slides

Skill cài vào AI (Claude, Codex, Cursor…) giúp **hoàn thiện slide thuyết trình có sẵn** bằng cách
chọn **cách thể hiện theo ý nghĩa nội dung** — không bốc bố cục từ catalog — và giữ nguyên bộ nhận diện của người dùng.

> *Đổi cách thể hiện, không đổi bộ nhận diện.*

Trạng thái: **đang thiết kế** — chưa dùng được. License: [MIT](LICENSE).

## Bắt đầu đọc từ đâu

| Muốn biết | Đọc |
|---|---|
| Vì sao làm hướng này | [docs/decisions/0001-huong-di-da-dang-cach-the-hien.md](docs/decisions/0001-huong-di-da-dang-cach-the-hien.md) |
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
engine/        Code Python đọc/sửa .pptx, render xem trước                 (B)
examples/      Deck mẫu thật dùng để test & demo                           (C)
evals/         Tiêu chí và kết quả đánh giá                                (C)
.github/       CODEOWNERS, mẫu Issue (ý định mới, lỗi, đề xuất) và mẫu PR
```

Tài liệu nội bộ viết tiếng Việt; tên file code, `id` trong schema và README công khai (sau này) viết tiếng Anh.

## Đóng góp

Đọc [CONTRIBUTING.md](CONTRIBUTING.md) và [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
Mở Issue bằng một trong các mẫu có sẵn; mỗi PR điền theo mẫu PR.
