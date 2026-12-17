# Nhật ký làm việc

Ghi mới nhất lên trên. Mỗi buổi: đã làm gì, quyết định gì, đang dở gì, việc tiếp theo.
Mục đích: ai (kể cả AI ở phiên sau) mở repo ra cũng nối tiếp được, không mất ngữ cảnh.

---

## 2026-12-17
**Quyết định**
- Tên dự án: `intent-slides`
- License MIT, chủ bản quyền "intent-slides contributors"
- Repo công khai, đặt trong một GitHub Organization chung
- Giữ email Gmail hiện tại trong lịch sử commit (người dùng đã biết email sẽ hiện công khai)

**Đã làm:** tạo org `6h-nghien-AI`, đẩy repo công khai lên https://github.com/6h-nghien-AI/6h-intent-slides (tên repo có tiền tố `6h-`, tên dự án vẫn là `intent-slides`).

**Rà repo trên GitHub:** thêm mẫu Issue (cách thể hiện mới, lỗi, đề xuất), mẫu PR, `CODE_OF_CONDUCT.md`; sửa README.
Ruleset "protect main" đã tạo nhưng **chưa có hiệu lực** (đang Disabled, chưa chọn nhánh áp dụng).

**Phân vai:** chưa chia A/B/C — `@daohuuloc1405-sudo` và `@nhthinh1110` cùng phụ trách mọi thư mục, PR cần người kia duyệt.

**Hoàn tất Tuần 0:** `@nhthinh1110` đã vào org (Owner); ruleset "protect main" có hiệu lực trên `main`
(cấm xoá, cấm force push, bắt PR + 1 người duyệt); CODEOWNERS hết lỗi. Từ đây mọi thay đổi đi qua nhánh → PR.
Còn treo: mô tả + topics cho repo (hộp thoại web báo lỗi khi lưu).

**Việc tiếp theo:** Tuần 1 — cả nhóm chốt `schema/representation.schema.json` v1 (xem `docs/roadmap.md`).

## 2026-12-14
**Đã làm**
- Khảo sát các repo AI làm slide → `docs/research/2026-12-landscape.md`
- Chốt hướng: đa dạng cách thể hiện theo ý nghĩa nội dung, làm trên deck có sẵn → `docs/decisions/0001`
- Chốt một repo chung → `docs/decisions/0002`
- Danh mục ~45 ý định, 5 nhóm, 8 ý định MVP → `docs/design/intents.md`
- Phân vai A/B/C + quy trình git → `docs/team/roles.md`
- Dựng khung thư mục repo

**Đang dở / việc tiếp theo** → xem "Tuần 0" và "Tuần 1" trong `docs/roadmap.md`
