# 0006 — Chỗ chừa cho hình ảnh và nguồn tạo ảnh

- Ngày: 2026-12-28
- Trạng thái: **Đề xuất** (chốt khi PR được merge)

## Bối cảnh

Một số slide cần hình để dễ hiểu và bắt mắt hơn. Phần lớn người dùng là sinh viên, ưu tiên dùng gói họ đã có
thay vì trả thêm tiền API theo lượt.

## Thứ tự làm

1. Đúng nội dung và bố cục
2. Vòng tự kiểm (dựng → xem → sửa → xem lại)
3. Lớp hình ảnh, bật/tắt được

Quyết định này không mở lại phần "cover nghệ thuật" mà 0003 để ngoài v1.

## Chỗ chừa ảnh

- Chỉ slide có ý cần hình mới chừa slot. Không ép mọi slide.
- Trong lúc chờ ảnh: giữ ô trống, kèm prompt.
- Người dùng bỏ qua hoặc tắt lớp hình ảnh: layout tự giãn, không để lỗ trống.

## Prompt tạo ảnh

AI viết sẵn một prompt cho mỗi slot, gom thành một lượt. Mỗi prompt đủ các phần:

| Phần | Ghi gì |
|---|---|
| Mục đích | Slide nào, mã ý nào, ảnh giúp hiểu điều gì |
| Chủ thể | Vẽ cái gì, hành động, bối cảnh |
| Phong cách | Flat / 3D / ảnh chụp; giống nhau cho cả deck |
| Màu | Mã hex lấy từ template của người dùng |
| Khung hình | Tỉ lệ đúng bằng slot, vị trí chủ thể, khoảng trống |
| Nền | Trong suốt hoặc màu cụ thể |
| Cấm | Chữ, logo, số liệu, chi tiết không có trong report |

Ảnh sản phẩm thật, screenshot, ảnh người thật: người dùng đưa file, AI không tạo.

## Nguồn tạo ảnh

Hỏi ở bước brief: "Bạn có công cụ tạo ảnh nào?"

| Cách | Điều kiện | Ghi chú |
|---|---|---|
| Dán prompt thủ công (**mặc định**: Gemini app) | Không cần gì thêm | Chạy được ở mọi nơi |
| Codex CLI | Gói ChatGPT trả phí, skill chạy trên máy (ví dụ Claude Code) | Tự động, tính vào hạn mức gói |
| Antigravity CLI (`agy`) | Tài khoản Google, skill chạy trên máy | Tự động, hạn mức gói free và AI Plus thấp |
| API key | Người dùng tự chọn và tự trả | Không bao giờ dán key vào chat |

**Không** tự động hoá trình duyệt trên web Gemini hoặc ChatGPT: điều khoản của hai bên hạn chế truy cập tự động,
tài khoản người dùng có thể bị khoá.

## Còn mở

- Chưa chạy thử Codex CLI và `agy` từ skill. Điều khoản `agy` đổi ngày 2026-12-01, kiểm lại trước khi làm.
