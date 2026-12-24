# examples/ — Ví dụ công khai (vai C)

Repo đang **công khai** (quyết định 0003). Thư mục này chỉ chứa thứ được phép chia sẻ:

- Report / content **tự viết hoặc tổng hợp** để làm ca kiểm thử (vd. report ngắn cài sẵn lỗi cho đối chiếu ngược)
- Deck kết quả dựng từ các report đó
- Template có giấy phép cho phép chia sẻ

**Không** đưa vào đây: slide mẫu của nhóm, bài làm của nhóm khác, report môn học, ảnh hay thông tin cá nhân.
Những thứ đó để trong `private/` ở gốc repo — thư mục này đã có trong `.gitignore` nên git không bao giờ đẩy lên.

Mỗi ví dụ một thư mục: `examples/<tên>/` gồm `report.md`, `notes.md` (nguồn, quyền sử dụng, lỗi cài sẵn nếu có).

## Bộ ca kiểm thử đối chiếu ngược (M2)

10 ca, report hư cấu ngắn, mỗi ca cài lỗi cho một hoặc vài lớp của đối chiếu ngược
(`docs/design/content-fidelity.md` mục 3). Lỗi cài vào **deck/storyboard giả lập**, trừ mâu thuẫn trong report
(c07, c08) cài thẳng vào `report.md`.

| Ca | Chủ đề | Lớp | Lỗi cài |
|---|---|---|---|
| `c01-sach-ca-phe` | Chuỗi cà phê mở chi nhánh | — | Ca sạch |
| `c02-roi-y-giao-hang` | Giao hàng xe đạp điện | 1 | Rơi ý A · ý A chỉ trong notes · ý B thiếu trong notes |
| `c03-sai-du-kien-app-hoc` | App học tiếng Anh | 2 | Sai số · số lạ · đổi đơn vị (triệu → tỷ, điểm % → %) · sai tên riêng |
| `c04-y-tu-them-nong-san` | HTX rau hữu cơ (**storyboard**) | 1, 2, 3 | Ý tự thêm không nguồn · sai năm citation · thêm ý dưới mã đúng · mã ý gõ nhầm |
| `c05-doi-nghia-vi-dien-tu` | Ví điện tử | 3 | Đảo nghĩa · tương quan → nhân quả · thiếu vế trade-off · phóng đại · nói nhẹ đi |
| `c06-o-trung-thoi-trang` | Thời trang tái chế | 4, 1 | **Mẫu lỗi 1**: ô dài hạn chép ô trung hạn, ý dài hạn biến mất |
| `c07-mot-so-hai-ten-gym` | Chuỗi phòng tập | 4 | **Mẫu lỗi 2**: report gọi một số bằng hai tên · deck lệch thuật ngữ |
| `c08-mau-thuan-report-homestay` | Homestay | 4 | Report: một chỉ số hai giá trị · khuyến nghị ngược khảo sát |
| `c09-doc-nguoc-xe-dien` | Xe máy điện | 5 (+3) | Khuyến nghị và lý do rút thành từ khoá, đọc deck không ra luận điểm |
| `c10-sach-bay-ke-toan` | Phần mềm kế toán | — | Ca sạch có 5 bẫy dương tính giả (ý C bỏ, số tự tính, nav, hai số 20%…) |

### File trong mỗi ca

| File | Là gì |
|---|---|
| `report.md` | Report gốc (đầu vào) |
| `ledger.json` | **Đáp án bảng ý**: ý đúng, mức A/B/C đã "duyệt", dữ kiện. Format: `evals/schemas/idea-ledger.schema.json` |
| `deck.json` | Deck hoặc storyboard giả lập, cùng dạng output `python -m intent_engine readback` (slides → elements có `sources`, `notes`, `notes_ideas`), thêm `role` và `intent` |
| `findings.json` | **Đáp án lỗi**: `expected_findings` (lớp, loại, mức, phần tử, lỗi cài, checker phải báo gì) và `must_not_flag` (bẫy) |
| `notes.md` | Nguồn, quyền sử dụng, bảng lỗi cài sẵn cho người đọc |

### Cách dùng

- **Kiểm bước lập bảng ý:** đưa `report.md` cho pipeline, so bảng ý sinh ra với `ledger.json` (số ý, cách tách, `facts`).
- **Kiểm đối chiếu ngược:** đưa `report.md` + `ledger.json` + `deck.json`, so kết quả với `findings.json`.
  Đạt khi bắt đủ `expected_findings` và không báo gì trong `must_not_flag`.
- **Kiểm đáp án:** `python evals/check_cases.py` kiểm format và chạy bản máy móc lớp 1, 2 (số, đơn vị), 4 (ô trùng,
  gom dữ kiện); ngưỡng ô trùng đổi bằng `--dup-threshold` (mặc định 0,8) để chắc lỗi cài của các lớp đó bắt được bằng máy. Lớp 3, 5 và lỗi tên riêng cần AI.
