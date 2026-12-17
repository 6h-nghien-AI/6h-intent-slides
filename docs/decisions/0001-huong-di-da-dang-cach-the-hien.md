# 0001 — Hướng đi: đa dạng cách thể hiện theo ý nghĩa nội dung

- Ngày: 2026-12-14
- Trạng thái: **Đã chốt** — đầu vào/đầu ra được thay bởi [0003](0003-v1-report-academic-canva.md); phần lõi giữ nguyên

## Bối cảnh

Muốn làm một skill cài vào AI (Claude, Codex, Cursor…) để người dùng hoàn thiện slide thuyết trình.
Khảo sát (xem `docs/research/2026-12-landscape.md`) cho thấy các công cụ lớn đã đa dạng về phong cách,
nhưng chọn bố cục bằng cách bốc từ catalog theo "vai trò trang", nên các deck vẫn ra cùng một khuôn.

## Quyết định

Sản phẩm cạnh tranh ở **tầng cách thể hiện**, không ở tầng theme:

1. **Phân tích ý định** của từng slide (xem `docs/design/intents.md`).
2. **Ngữ pháp cách thể hiện:** mỗi ý định có nhiều phương án, ghép từ các thành phần bố cục cơ bản
   (chia lưới, điểm nhấn, tương phản kích thước, khoảng trắng, tràn viền, hướng đọc, cách mã hoá).
3. **Bộ lập nhịp deck:** "dấu vân tay bố cục" mỗi slide; cảnh báo ≥2 slide liền cùng khung; xen dày/thoáng; slide "nghỉ".
4. **Đa dạng trong giới hạn:** làm trên file .pptx có sẵn, giữ slide master / màu / font của người dùng.
   Khẩu hiệu: *đổi cách thể hiện, không đổi bộ nhận diện.*
5. **Người dùng chọn:** 3 phương án mỗi slide, kèm một dòng lý do; duyệt rồi mới ghi vào file.

## Không làm (lúc này)

- Thêm theme / style library — đối thủ đã quá mạnh.
- Tạo deck từ chủ đề trống.

## Nguyên tắc cần giữ

Nhất quán ở **hệ thống** (màu, font, lưới), đa dạng ở **bố cục**. Đa dạng không phải mục tiêu tự thân;
mỗi phương án phải giải thích được vì sao hợp với nội dung.
