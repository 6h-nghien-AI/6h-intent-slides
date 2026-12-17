# Giữ ý & cơ chế đối chiếu ngược

> Phiên bản 0.1 (nháp) — 2026-12-18. Quy tắc lấy từ spec New Gen Academic (mục 5);
> cơ chế đối chiếu ngược là **đề xuất để nhóm phát triển tiếp** (quyết định 0003).

## 1. Quy tắc

Report là nguồn duy nhất: AI được rút chữ và đổi hình thức, **không được đổi nghĩa**.

1. Trước khi viết slide, đánh số mọi ý của report: luận điểm, số liệu, framework, so sánh, khuyến nghị, trade-off, hạn chế.
2. Gắn mức cho từng ý: **A** bắt buộc lên slide · **B** vào speaker notes · **C** vào appendix hoặc bỏ. Người dùng duyệt danh sách (cổng 1).
3. Số, đơn vị, tên riêng, citation chép nguyên. Số tự tính phải ghi công thức và được duyệt.
4. Không thêm ý, ví dụ hay benchmark không có trong report.
5. Gặp mâu thuẫn trong report thì **báo**, không tự sửa.
6. Không đủ chỗ thì tách slide hoặc đổi cách thể hiện, không âm thầm cắt ý A.
7. Cuối cùng đối chiếu ngược: mọi ý A có mặt trên deck, đúng nghĩa.

## 2. Nền tảng: bảng ý có định danh

Mỗi ý là một dòng trong **bảng ý** (idea ledger):

| Trường | Ví dụ | Ghi chú |
|---|---|---|
| `id` | `I-012` | Không đổi suốt quy trình |
| `type` | `claim` · `number` · `framework` · `comparison` · `recommendation` · `trade-off` · `limitation` · `definition` | |
| `level` | `A` / `B` / `C` | Người dùng duyệt |
| `source` | Mục 4.2, đoạn 3 | Để người duyệt mở lại report |
| `text` | Câu gốc (hoặc tóm gọn sát nghĩa) | |
| `facts` | Số + đơn vị, tên riêng, thuật ngữ, citation | Rút ra để so khớp máy móc |
| `relates_to` | `I-010 supports`, `I-015 contradicts` | Dùng cho phát hiện mâu thuẫn |

**Truy vết:** mọi phần tử chữ trên slide (tiêu đề, ô, bảng, chú thích) mang danh sách `sources: [I-012, …]`
— trong storyboard và trong file mô tả slide. Phần tử nội dung không có nguồn bị coi là **ý tự thêm**
(trừ thanh điều hướng, số trang, tiêu đề section).

## 3. Đối chiếu ngược: 5 lớp

Chạy hai lần: sau storyboard (cổng 2) và sau khi dựng xong deck (bước tự soát). Lớp 1–2 là kiểm tra máy móc,
lớp 3–5 cần AI đánh giá.

| Lớp | Kiểm tra gì | Bắt được lỗi kiểu | Cách làm |
|---|---|---|---|
| **1. Phủ** | Mỗi ý A gắn với ≥1 phần tử trên slide; ý B có trong notes | Ý A bị rơi mất | Đếm từ `sources` |
| **2. Dữ kiện** | Số, đơn vị, tên riêng, citation trên slide khớp đúng `facts` của ý được gắn | Sai số, đổi đơn vị, số "lạ" không có nguồn | So khớp chuỗi / số sau chuẩn hoá |
| **3. Nghĩa** | Với mỗi ý A: chữ trên slide có giữ đủ nghĩa không | Thiếu một vế, đổi nghĩa, phóng đại, nói nhẹ đi | Một lượt AI **độc lập**: chỉ thấy câu gốc + chữ trên slide, không thấy lý luận lúc dựng storyboard (tránh tự xác nhận) |
| **4. Chéo slide** | Hai ô gần như trùng chữ; cùng một số liệu mang hai tên khác nhau | Ô sau chép nguyên ô trước, làm rơi ý thật của ô sau; thuật ngữ lệch giữa các phần | So độ giống giữa các phần tử; gom `facts` theo giá trị và so tên gọi |
| **5. Đọc ngược** | Chỉ đọc deck, tóm tắt lại các ý chính, so với danh sách ý A | Ý có mặt nhưng diễn đạt tới mức không nhận ra | Một lượt AI không được xem report |

**Kết quả:** một bảng đối chiếu (ý → slide → kết luận → ghi chú).
Lỗi lớp 1–2 và "đổi nghĩa" ở lớp 3 **chặn** việc giao deck; còn lại là cảnh báo để người dùng xem.
Mâu thuẫn trong chính report (lớp 4) chỉ báo, không tự sửa.

## 4. Hai mẫu lỗi dùng làm ca kiểm thử

Lấy từ deck thật của nhóm, viết lại thành ca kiểm thử tổng quát (không dùng dữ liệu gốc):

1. **Ô trùng làm rơi ý:** slide kết luận có hai ô (trung hạn, dài hạn) trùng nguyên văn; ý dài hạn thật trong report
   không xuất hiện ở đâu. → Lớp 4 thấy hai ô trùng, lớp 1 thấy ý dài hạn không có phần tử nào.
2. **Một số liệu, hai tên gọi:** report gọi cùng một con số bằng hai chỉ số khác nhau ở hai phần.
   → Lớp 4 gom theo giá trị, thấy hai tên → báo mâu thuẫn trong report.

## 5. Câu hỏi mở

- [ ] Một "ý" nhỏ tới mức nào? (một câu, một luận điểm, hay một đoạn)
- [ ] Mang `sources` theo deck sang Canva bằng cách nào? (speaker notes, hay một file đi kèm)
- [ ] Ngưỡng độ giống để coi hai ô là trùng?
- [ ] Lượt AI độc lập ở lớp 3 và 5 có cần dùng model / phiên khác không?
- [ ] Viết bộ ca kiểm thử tổng hợp (report ngắn có cài sẵn lỗi) để đo cơ chế này.
