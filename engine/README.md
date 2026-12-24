# engine/ — Dựng deck và đưa lên Canva (vai B)

Theo quyết định 0003: đầu vào là report + **template của người dùng**, đầu ra trên **Canva**.

Dự kiến:
- **Đọc template** của người dùng: màu, font, lưới, các layout có sẵn
- **Dựng PPTX** theo storyboard: chữ và bảng là object sửa được; mỗi cách thể hiện là một renderer
  đọc spec từ `grammar/` theo `schema/`
- **Đưa lên Canva:** import PPTX; chart tạo bằng **Claude in Chrome** trên Canva, hoặc vẽ bằng shape
- **Soát lỗi:** render ảnh xem trước, kiểm tra tràn chữ, đè, khoảng trống, nhịp lặp khung
- Mang theo `sources` (mã ý) của từng phần tử để chạy đối chiếu ngược (`docs/design/content-fidelity.md`)

**Làm đầu tiên — M0** (`docs/roadmap.md`): thử 3 slide (chữ dày, bảng, chart bằng shape) import vào Canva,
thử tạo chart bằng Claude in Chrome, đo giới hạn element. Kết quả M0 quyết định cách viết phần còn lại.

**M0 xong (2026-12-20):** script và kết quả ở `engine/m0/`. Bảng, tiếng Việt, chart bằng shape, notes đều giữ được
khi import, nên v1 giao Canva là chính. Giới hạn cần xử lý: thụt lề bullet cấp 2, tên font Google, canh chữ trong shape.
