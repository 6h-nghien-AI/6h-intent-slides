# Nhật ký làm việc

Ghi mới nhất lên trên. Mỗi buổi: đã làm gì, quyết định gì, đang dở gì, việc tiếp theo.
Mục đích: ai (kể cả AI ở phiên sau) mở repo ra cũng nối tiếp được, không mất ngữ cảnh.

---

## 2026-12-28 — Chỗ chừa ảnh và nguồn tạo ảnh

- Đề xuất quyết định 0006: slot ảnh, cấu trúc prompt, thứ tự ưu tiên công cụ tạo ảnh

**Việc tiếp theo:** thử Codex CLI / `agy` sau khi xong nội dung, bố cục và vòng tự kiểm.

## 2026-12-23
- Đề xuất quyết định 0005: citation ba chế độ (`point` mặc định, `source_line`, `hybrid` hạn chế), định dạng `(Author year)`
- Cập nhật `content-fidelity.md`, `workflow.md`, schema (slot `citation`), `evals/check_cases.py` (role `citation`)

**Việc tiếp theo:** A và B duyệt thay đổi schema; engine đặt dòng citation; sau khi merge thì tạo spec v1.2.

## 2026-12-20 — Chọn stack engine
**Quyết định:** engine viết bằng python-pptx → `docs/decisions/0004-engine-python-pptx.md`.
Nhóm chọn sau khi xem trang so sánh hai thư viện (python-pptx và pptxgenjs, chạy thử cùng một slide).

**Đã làm:** khung package `engine/intent_engine/`: helper dựng phần tử (bullet thật, bảng không style theme,
shape không bóng, canh chữ rõ, `sources` trong alt text), đọc template ra token JSON, đọc ngược deck,
render PNG qua LibreOffice. Có test (`engine/tests/`).

**Kiểm trên Canva:** bullet thật giữ được thụt lề và cỡ chữ cấp 2 (Canva đổi ký tự cấp 2 thành `◦`); alt text `sources` còn đủ trên textbox, shape, bảng (giới hạn 250 ký tự). Chi tiết trong `engine/README.md`.

**Việc tiếp theo:** kiểm tràn chữ tự động; renderer đầu tiên khi schema v1 chốt.

## 2026-12-20 — M0: thử import PPTX vào Canva (việc 4)
- M0 xong: `engine/m0/build_m0.py` dựng 4 file PPTX test (3 slide lõi × 2 font, mật độ 50/100/200 element, deck 36 slide)
- Import tay vào Canva (connector Canva không nhận PPTX qua upload), soát bằng Claude in Chrome
- Giữ được: dấu tiếng Việt, bảng thật có gộp ô, chart bằng shape sửa được, speaker notes + mã `[IDEA:..]`, 200 element, 36 slide
- Giới hạn: mất thụt lề bullet cấp 2 (marL), Be Vietnam Pro bị đổi thành "Be Vietnam", chữ trong shape canh trái
- Kết luận: v1 giao Canva là chính. Bảng kết quả ở `engine/m0/README.md`

**Việc tiếp theo:** kiểm bullet thật và cỡ chữ sau import, thử chart native bằng Claude in Chrome, chọn stack engine (0004).

## 2026-12-20 — Ca kiểm thử đối chiếu ngược (việc 8)
- Chốt format bảng ý: `docs/design/content-fidelity.md` v0.2 mục 2 + `evals/schemas/idea-ledger.schema.json`
  (thêm `metric` cho dữ kiện số, `derived` cho số tự tính, `role` cho phần tử được miễn `sources`)
- Định nghĩa "một ý" (mục 2.2): theo spec v1.1 + 7 quy tắc tách (điều kiện và trade-off không tách)
- Bảng mức lỗi theo lớp (chặn / cảnh báo / báo)
- 10 ca trong `examples/c01…c10`: 8 ca cài lỗi, 2 ca sạch; mỗi lớp 1–5 có ít nhất 1 ca; có cả hai mẫu lỗi
- `evals/check_cases.py`: kiểm đáp án, chạy bản máy móc lớp 1, 2, 4

- Chốt: ý B thiếu trong notes chỉ cảnh báo (ý A vẫn chặn); ngưỡng ô trùng 0,8 là tham số `--dup-threshold`, hiệu chỉnh sau M2

**Việc tiếp theo:** nhóm duyệt định nghĩa "một ý" và bảng mức; viết checker thật cho lớp 3, 5 (subagent) và chạy trên bộ ca.

## 2026-12-18 (khuya)
- Spec v1.1: `docs/spec/intent-slides-spec-v1.1.docx` (sửa trong `build-spec.js`), dựa trên góp ý cho v1.0
- Template nhận .pptx, PDF, ảnh · định nghĩa tạm "một ý" · lớp 3 và 5 của đối chiếu ngược chạy bằng subagent
- Ngưỡng mềm (chỉ cảnh báo) cho Hiển thị và Khoảng trống · chart mặc định vẽ bằng shape · người kiểm tra cho từng mốc
- Gắn cờ, chưa thành yêu cầu: tăng ca kiểm thử M2 lên 8–10, chỉ số chi phí cho M4

**Việc tiếp theo:** nhóm duyệt PR, chốt người kiểm tra từng mốc.

## 2026-12-18 (tối)
- Thêm spec tổng hợp cho cả nhóm: `docs/spec/intent-slides-spec-v1.docx` (+ script tạo lại `build-spec.js`)
- Đổi tên thật thành tên GitHub trong các file công khai; xoá tên thật khỏi metadata của file Word

## 2026-12-18
**Quyết định** (gộp spec New Gen Academic (@nhthinh1110) → `docs/decisions/0003`)
- Đầu vào: full report / full content · màu theo template người dùng · đầu ra trên Canva · bắt đầu với academic
- Ngữ pháp ghép từ thành phần, rút phần lớn từ slide mẫu
- Giữ quy tắc A/B/C, phát triển cơ chế đối chiếu ngược · giữ 3 cổng duyệt
- Không đặt ngưỡng cứng số từ / cỡ chữ · bỏ bộ test Decathlon
- Chart: Claude in Chrome trên Canva, hoặc shape; giới hạn element khi import cần đo ở M0
- Nhóm thành 3 người; vai chưa chốt

**Đã làm**
- `docs/design/content-fidelity.md`: quy tắc + nháp cơ chế đối chiếu ngược 5 lớp
- `docs/design/workflow.md`: 8 bước, 3 cổng
- `intents.md` v0.2: thêm `named-framework`, `customer-journey`, `campaign-phases`; chế độ `present` / `read`
- Roadmap theo mốc M0–M5; `private/` vào `.gitignore` cho dữ liệu mẫu
- PR #1, #2 đã merge. Đồng bộ các file còn lại theo 0003: README (cấu trúc), engine, skills, evals, grammar,
  roles (3 vai theo pipeline mới), mẫu PR (thêm ô "không có dữ liệu riêng tư"), mẫu báo lỗi, CODEOWNERS, CONTRIBUTING
- Đã mời thành viên thứ ba (`@itskoi-thefish`) vào org, thêm vào CODEOWNERS

**Việc tiếp theo:** chốt vai cho 3 người, bắt đầu M0 (thử đường ra Canva).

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
