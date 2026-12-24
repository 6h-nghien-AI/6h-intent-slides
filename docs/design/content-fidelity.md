# Giữ ý & cơ chế đối chiếu ngược

> Phiên bản 0.2 (nháp) — 2026-12-20. Quy tắc lấy từ spec New Gen Academic (mục 5);
> cơ chế đối chiếu ngược là **đề xuất để nhóm phát triển tiếp** (quyết định 0003).
> v0.2: chốt format bảng ý (mục 2.1–2.3), định nghĩa "một ý" (mục 2.2), bộ ca kiểm thử (mục 4).

## 1. Quy tắc

Report là nguồn duy nhất: AI được rút chữ và đổi hình thức, **không được đổi nghĩa**.

1. Trước khi viết slide, đánh số mọi ý của report: luận điểm, số liệu, framework, so sánh, khuyến nghị, trade-off, hạn chế.
2. Gắn mức cho từng ý: **A** bắt buộc lên slide · **B** vào speaker notes · **C** vào appendix hoặc bỏ. Người dùng duyệt danh sách (cổng 1).
3. Số, đơn vị, tên riêng chép nguyên. Citation giữ đúng tác giả và năm, trình bày dạng `(Author year)` (quyết định 0005). Số tự tính phải ghi công thức và được duyệt.
4. Không thêm ý, ví dụ hay benchmark không có trong report.
5. Gặp mâu thuẫn trong report thì **báo**, không tự sửa.
6. Không đủ chỗ thì tách slide hoặc đổi cách thể hiện, không âm thầm cắt ý A.
7. Cuối cùng đối chiếu ngược: mọi ý A có mặt trên deck, đúng nghĩa.

## 2. Nền tảng: bảng ý có định danh

Mỗi ý là một dòng trong **bảng ý** (idea ledger). Bảng ý lưu thành `ledger.json`
(JSON Schema: [`evals/schemas/idea-ledger.schema.json`](../../evals/schemas/idea-ledger.schema.json)).

### 2.1 Các trường

| Trường | Bắt buộc | Ví dụ | Ghi chú |
|---|---|---|---|
| `id` | có | `I-012` | `I-` + 3 chữ số. Không đổi suốt quy trình, không dùng lại mã đã xoá |
| `type` | có | `claim` · `number` · `framework` · `comparison` · `recommendation` · `trade-off` · `limitation` · `definition` | |
| `level` | có | `A` / `B` / `C` | Người dùng duyệt ở cổng 1 |
| `source` | có | `§4.2 đoạn 3` | Để người duyệt mở lại report. Số tự tính ghi `tự tính` |
| `text` | có | Câu gốc (hoặc tóm gọn sát nghĩa) | Giữ nguyên điều kiện, phạm vi, mức chắc chắn |
| `facts` | có (có thể rỗng) | xem 2.3 | Rút ra để so khớp máy móc (lớp 2, 4) |
| `relates_to` | không | `[{"id": "I-010", "rel": "supports"}]` | Quan hệ **từ ý này tới** ý kia: `supports` · `contradicts` · `details` · `responds-to` |
| `derived` | chỉ với số tự tính | `{"formula": "(16 − 6) / 16 = 62,5%", "from": ["I-002", "I-003"], "approved": true}` | Quy tắc 3: số tự tính phải có công thức và được duyệt |

### 2.2 Một ý là gì (chốt tạm theo spec v1.1 mục 5.2, xem lại sau M2)

**Một ý là một luận điểm có thể đúng hoặc sai một cách độc lập.** Cách tách khi lập bảng:

1. **Câu chứa hai luận điểm độc lập thì tách thành hai ý.** "Có 210.000 người dùng và doanh thu 8,4 tỷ đồng"
   → hai ý, vì một vế sai không làm vế kia sai.
2. **Số liệu là dữ kiện (`facts`), không phải ý riêng.** Giá trị và mức thay đổi của **cùng một chỉ số** ở cùng
   một ý: "doanh thu 62 tỷ đồng, tăng 18%" là một ý với hai dữ kiện.
3. **Điều kiện, phạm vi, mức chắc chắn đi cùng luận điểm, không tách.** "Có thể giảm… nếu…",
   "chỉ trong mẫu…", "chưa chứng minh nhân quả" nằm trong `text` của ý chính. Đây là chỗ lớp 3 bắt lỗi thiếu vế.
4. **Trade-off là một ý** (cả hai vế). Tách ra thì slide có thể giữ vế lợi mà vẫn qua lớp 1.
5. **Framework:** tên framework + danh sách thành phần là một ý `framework`. Thành phần nào mang luận điểm riêng
   ("nguồn cung là điểm nghẽn") thì thành ý riêng, `relates_to` → ý framework bằng `details`.
6. **Bảng trong report:** mỗi hàng mang một phép so sánh là một ý `comparison`.
7. **Không phải ý:** tiêu đề mục, câu dẫn ("bảng dưới so sánh…"), câu nhắc lại ý đã có.

### 2.3 Dữ kiện (`facts`)

| `kind` | Trường | Ví dụ | So khớp |
|---|---|---|---|
| `number` | `raw`, `value`, `unit` (tuỳ), `metric` (tuỳ) | `{"raw": "8,4 tỷ đồng", "value": 8.4, "unit": "tỷ", "metric": "doanh thu 2025"}` | Giá trị sau chuẩn hoá (`.` nghìn, `,` thập phân); `unit` là chữ **phải đứng ngay sau** số trên slide (`%`, `tỷ`, `triệu`, `điểm phần trăm`…) |
| `name` | `raw` | `{"kind": "name", "raw": "Sông Hàn Brew"}` | Chuỗi |
| `term` | `raw` | `{"kind": "term", "raw": "hội viên"}` | Chuỗi; dùng cho lớp 4 (thuật ngữ lệch) |
| `citation` | `raw` | `{"kind": "citation", "raw": "Nguyễn & Trần (2024)"}` | Tên + năm |

- `raw` chép **nguyên văn** từ report (số tự tính thì từ `derived`). Năm, tháng, cỡ mẫu cũng là `number`:
  mọi số hiện trên slide phải khớp một dữ kiện của ý được gắn, nếu không là "số lạ".
- `metric` đặt tên chỉ số mà report dùng cho con số đó. Lớp 4 gom theo giá trị (cùng số, khác `metric` → nghi
  một số hai tên) và theo `metric` (cùng chỉ số, khác số → nghi mâu thuẫn). Kết quả gom chỉ là **nghi vấn**,
  AI xem lại trước khi báo (vd. hai chỉ số khác nhau tình cờ cùng 20%).

### 2.4 Truy vết

Mọi phần tử chữ trên slide (tiêu đề, ô, bảng, chú thích) mang danh sách `sources: [I-012, …]`
— trong storyboard và trong file mô tả slide (engine ghi vào alt text: `sources: I-012, I-013`).
Phần tử nội dung không có nguồn bị coi là **ý tự thêm**. Ngoại lệ, đánh dấu bằng `role`:
`deck-title`, `section-title`, `nav`, `page-number` (đề xuất: engine đặt tên shape theo tiền tố `role:` để readback đọc ra).
Dòng citation mang `role: citation`: vẫn phải có `sources` và được so dữ kiện (lớp 2), nhưng **không tính là đã phủ ý**
và không bị xét trùng chữ (lớp 4).
Ý B nằm trong speaker notes dạng `[IDEA:I-007] …`. Ý A chỉ có trong notes **không** tính là đã phủ.

## 3. Đối chiếu ngược: 5 lớp

Chạy hai lần: sau storyboard (cổng 2) và sau khi dựng xong deck (bước tự soát). Lớp 1–2 là kiểm tra máy móc,
lớp 3–5 cần AI đánh giá.

| Lớp | Kiểm tra gì | Bắt được lỗi kiểu | Cách làm |
|---|---|---|---|
| **1. Phủ** | Mỗi ý A gắn với ≥1 phần tử trên slide; ý B có trong notes | Ý A bị rơi mất | Đếm từ `sources` |
| **2. Dữ kiện** | Số, đơn vị, tên riêng, citation trên slide khớp đúng `facts` của ý được gắn; ý có nguồn thì phải có citation đúng chỗ theo chế độ đã chọn (0005) | Sai số, đổi đơn vị, số "lạ" không có nguồn | So khớp chuỗi / số sau chuẩn hoá |
| **3. Nghĩa** | Với mỗi ý A: chữ trên slide có giữ đủ nghĩa không | Thiếu một vế, đổi nghĩa, phóng đại, nói nhẹ đi | Một lượt AI **độc lập**: chỉ thấy câu gốc + chữ trên slide, không thấy lý luận lúc dựng storyboard (tránh tự xác nhận) |
| **4. Chéo slide** | Hai ô gần như trùng chữ; cùng một số liệu mang hai tên khác nhau | Ô sau chép nguyên ô trước, làm rơi ý thật của ô sau; thuật ngữ lệch giữa các phần | So độ giống giữa các phần tử; gom `facts` theo giá trị và so tên gọi |
| **5. Đọc ngược** | Chỉ đọc deck, tóm tắt lại các ý chính, so với danh sách ý A | Ý có mặt nhưng diễn đạt tới mức không nhận ra | Một lượt AI không được xem report |

**Kết quả:** một bảng đối chiếu (ý → slide → kết luận → ghi chú).
Lỗi lớp 1–2 và "đổi nghĩa" ở lớp 3 **chặn** việc giao deck; còn lại là cảnh báo để người dùng xem.
Ngoại lệ: ý B thiếu trong notes chỉ **cảnh báo** (chốt 2026-12-20, theo tinh thần ngưỡng mềm của spec v1.1); ý A thiếu vẫn chặn.
Mâu thuẫn trong chính report (lớp 4) chỉ báo, không tự sửa.

Mức của từng loại lỗi (dùng trong `findings.json` của ca kiểm thử):

| Lớp | Loại (`kind`) | Mức |
|---|---|---|
| 1 | `missing-a-idea` · `a-idea-in-notes-only` · `unsourced-content` · `unknown-source-id` | chặn |
| 1 | `missing-b-in-notes` | cảnh báo |
| 2 | `number-mismatch` · `number-not-in-source` · `unit-mismatch` · `name-mismatch` · `citation-mismatch` | chặn |
| 3 | `meaning-changed` · `added-content` | chặn |
| 3 | `clause-dropped` · `overstated` · `understated` | cảnh báo |
| 4 | `duplicate-elements` · `term-drift` | cảnh báo |
| 4 | `report-contradiction` · `report-same-value-two-names` | báo (lỗi của report, không tự sửa) |
| 5 | `not-recoverable` | cảnh báo |

## 4. Ca kiểm thử

Hai mẫu lỗi lấy từ deck thật của nhóm, viết lại thành ca tổng quát (không dùng dữ liệu gốc):

1. **Ô trùng làm rơi ý:** slide kết luận có hai ô (trung hạn, dài hạn) trùng nguyên văn; ý dài hạn thật trong report
   không xuất hiện ở đâu. → Lớp 4 thấy hai ô trùng, lớp 1 thấy ý dài hạn không có phần tử nào. (`examples/c06-*`)
2. **Một số liệu, hai tên gọi:** report gọi cùng một con số bằng hai chỉ số khác nhau ở hai phần.
   → Lớp 4 gom theo giá trị, thấy hai tên → báo mâu thuẫn trong report. (`examples/c07-*`)

Bộ đầy đủ: 10 ca trong [`examples/`](../../examples/README.md), mỗi lớp ít nhất một ca, 2 ca sạch.
`python evals/check_cases.py` kiểm đáp án nhất quán và tự chạy lớp 1, 2 (số), 4 (trùng, gom dữ kiện) để chắc
lỗi cài vào bắt được bằng máy.

## 5. Câu hỏi mở

- [x] Một "ý" nhỏ tới mức nào? → mục 2.2 (tạm, xem lại sau M2)
- [ ] Mang `sources` theo deck sang Canva bằng cách nào? (speaker notes, hay một file đi kèm)
- [x] Ngưỡng độ giống để coi hai ô là trùng? → tạm 0,8 trên phần chữ sau dấu `:`, là tham số cấu hình
  (`--dup-threshold` của `evals/check_cases.py`); hiệu chỉnh lại theo kết quả M2
- [ ] Lượt AI độc lập ở lớp 3 và 5 có cần dùng model / phiên khác không?
- [x] Viết bộ ca kiểm thử tổng hợp (report ngắn có cài sẵn lỗi) để đo cơ chế này. → mục 4
- [x] Ý B thiếu trong notes nên chặn hay chỉ cảnh báo? → chỉ cảnh báo (2026-12-20)
