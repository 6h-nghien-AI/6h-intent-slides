# 0002 — Dùng một repo chung (monorepo)

- Ngày: 2026-12-14
- Trạng thái: **Đã chốt**

## Quyết định

Cả nhóm làm chung **một repo**. Ranh giới trách nhiệm chia bằng thư mục + `.github/CODEOWNERS`.

## Lý do

- Skill phải cài được như một thư mục thống nhất; tách repo thì đóng gói phức tạp.
- Sửa `schema/` kéo theo sửa cả `grammar/` (A) và `engine/` (B) → cần nằm trong **cùng một PR**.
- Dự án nhỏ; nhiều repo chỉ thêm chi phí quản lý.

## Khi nào xem xét lại

Khi `engine/` đủ tốt để người khác dùng như thư viện riêng (vd. phát hành PyPI) → tách `engine/` ra,
repo skill khai báo nó như dependency.
