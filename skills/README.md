# skills/ — Thư mục skill cài vào AI (vai A)

Theo chuẩn Agent Skills. v1 chạy trên **Claude**: nén thư mục skill thành ZIP, tải lên ở Customize → Skills,
bật code execution.

Cấu trúc dự kiến (theo spec New Gen Academic, tên thư mục chốt sau):

```
skills/<tên-skill>/
├── SKILL.md                       Khi nào dùng, 8 bước, 3 cổng duyệt — giữ ngắn
├── references/
│   ├── content-rules.md           Giữ ý A/B/C, đối chiếu ngược   ← docs/design/content-fidelity.md
│   ├── design-language.md         Ngữ pháp, nhịp deck, Present/Read
│   ├── layouts/                   Thành phần bố cục + thẻ cách thể hiện ← grammar/
│   └── qa-checklist.md            Lỗi hay gặp, bổ sung sau mỗi deck
├── scripts/                       Dựng PPTX, render, kiểm tra tràn chữ ← engine/
└── assets/                        Font, icon được phép dùng
```

Không đưa slide mẫu hay ảnh chưa che thông tin vào đây — repo công khai.

Chưa tạo `SKILL.md` — làm sau M0 và M1.
