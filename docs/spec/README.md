# docs/spec/ — Spec tổng hợp cho cả nhóm

- **`intent-slides-spec-v1.1.docx`** — bản hiện hành (v1.1). Bản Word để đọc, in, góp ý. Tổng hợp quyết định 0001, 0003 và spec New Gen Academic.
- **`intent-slides-spec-v1.docx`** — bản 1.0, giữ lại để so với v1.1.
- **`build-spec.js`** — script tạo ra file docx trên (thư viện `docx` của npm). Nội dung spec nằm trong script, dạng chữ,
  nên xem được thay đổi qua git diff.

**Bản đúng là các file markdown** trong `docs/decisions/` và `docs/design/`. Khi chúng đổi, cập nhật spec:

1. Sửa nội dung trong `build-spec.js`, tăng phiên bản và thêm dòng vào mục "Lịch sử thay đổi"
2. Chạy (cần `npm install docx` ở một thư mục tạm):
   ```
   node build-spec.js intent-slides-spec-v1.1.docx
   ```
3. Mở bằng Word, cập nhật mục lục (chuột phải → Update Field), lưu lại
4. **Repo công khai:** kiểm tra File → Info → Properties không chứa tên thật (Word tự ghi "Last modified by")

Góp ý trực tiếp: mở docx bằng Word, dùng Comment, rồi gửi lại hoặc ghi vào Issue.
