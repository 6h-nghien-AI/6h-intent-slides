const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  ShadingType, HeadingLevel, AlignmentType, LevelFormat, BorderStyle, Footer,
  PageNumber, TableOfContents, PageBreak, ExternalHyperlink,
} = require("docx");

const FONT = "Arial";
const W = 9026; // A4 width 11906 - 2*1440 margins
const ACCENT = "1F4E79";
const HEAD_FILL = "DCE6F0";
const NOTE_FILL = "F3F6FA";

// ---------- helpers ----------
function runs(text, opts = {}) {
  // **bold** and `code` inline markup
  const out = [];
  const re = /(\*\*[^*]+\*\*|`[^`]+`)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...opts }));
    const t = m[0];
    if (t.startsWith("**")) out.push(new TextRun({ text: t.slice(2, -2), bold: true, ...opts }));
    else out.push(new TextRun({ text: t.slice(1, -1), font: "Consolas", ...opts, size: (opts.size || 21) - 1 }));
    last = m.index + t.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...opts }));
  return out;
}
const p = (text, o = {}) => new Paragraph({ children: runs(text, o.run), spacing: { after: 120 }, ...o.para });
const h1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const h2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t)] });
const bullet = (t, level = 0) => new Paragraph({ numbering: { reference: "bul", level }, children: runs(t), spacing: { after: 60 } });
const num = (t, ref = "num") => new Paragraph({ numbering: { reference: ref, level: 0 }, children: runs(t), spacing: { after: 60 } });

function table(headers, rows, widths) {
  const total = widths.reduce((a, b) => a + b, 0);
  const scale = W / total;
  const ws = widths.map((x) => Math.round(x * scale));
  ws[ws.length - 1] += W - ws.reduce((a, b) => a + b, 0);
  const border = { style: BorderStyle.SINGLE, size: 4, color: "B7C4D3" };
  const borders = { top: border, bottom: border, left: border, right: border };
  const cell = (text, i, head) => new TableCell({
    width: { size: ws[i], type: WidthType.DXA },
    borders,
    shading: head ? { type: ShadingType.CLEAR, fill: HEAD_FILL, color: "auto" } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: String(text).split("\n").map((line) =>
      new Paragraph({ children: runs(line, { size: 19, bold: head || undefined }), spacing: { after: 40 } })),
  });
  return new Table({
    width: { size: W, type: WidthType.DXA },
    columnWidths: ws,
    rows: [
      new TableRow({ tableHeader: true, children: headers.map((t, i) => cell(t, i, true)) }),
      ...rows.map((r) => new TableRow({ children: r.map((t, i) => cell(t, i, false)) })),
    ],
  });
}
const gap = () => new Paragraph({ children: [], spacing: { after: 120 } });

function note(text) {
  return new Table({
    width: { size: W, type: WidthType.DXA },
    columnWidths: [W],
    rows: [new TableRow({ children: [new TableCell({
      width: { size: W, type: WidthType.DXA },
      shading: { type: ShadingType.CLEAR, fill: NOTE_FILL, color: "auto" },
      borders: {
        left: { style: BorderStyle.SINGLE, size: 24, color: ACCENT },
        top: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
        bottom: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
        right: { style: BorderStyle.NONE, size: 0, color: "FFFFFF" },
      },
      margins: { top: 100, bottom: 100, left: 180, right: 140 },
      children: [new Paragraph({ children: runs(text, { size: 20 }) })],
    })] })],
  });
}

// ---------- content ----------
const REPO = "https://github.com/6h-nghien-AI/6h-intent-slides";
const c = [];

// Title block
c.push(new Paragraph({ heading: HeadingLevel.TITLE, children: [new TextRun("Spec v1 — intent-slides")] }));
c.push(p("Skill AI biến full report thành deck trên Canva cho thuyết trình học thuật", { run: { size: 26, color: "555555" } }));
c.push(table(["Mục", "Nội dung"], [
  ["Phiên bản", "1.1 — 2026-12-18"],
  ["Trạng thái", "Bản nháp, chờ cả nhóm duyệt"],
  ["Nhóm", "@daohuuloc1405-sudo · @nhthinh1110 · @itskoi-thefish"],
  ["Nguồn", "Quyết định 0001, 0003 trong repo; spec gốc \"Skill làm slide New Gen Academic\" (@nhthinh1110, 2026-12-14)"],
  ["Repo", REPO],
], [1, 3]));
c.push(gap());
c.push(note("**Cách dùng tài liệu này:** đây là bản tổng hợp để cả nhóm cùng theo. Khi spec và các file trong repo khác nhau, **file trong repo là bản đúng** (docs/decisions, docs/design). Muốn đổi điều gì trong spec, ghi quyết định mới trong docs/decisions/ rồi cập nhật lại file này."));
c.push(new Paragraph({ children: [new PageBreak()] }));
c.push(new Paragraph({ children: [new TextRun({ text: "Mục lục", bold: true, size: 28, font: FONT })], spacing: { after: 120 } }));
c.push(new TableOfContents("Mục lục", { hyperlink: true, headingStyleRange: "1-2" }));
c.push(p("(Trong Word: bấm chuột phải vào mục lục → Update Field để cập nhật số trang.)", { run: { size: 18, color: "777777", italics: true } }));
c.push(new Paragraph({ children: [new PageBreak()] }));

// 1
c.push(h1("1. Tóm tắt và mục tiêu"));
c.push(p("Xây một **skill** (thư mục hướng dẫn, quy tắc và công cụ để AI đọc khi làm việc, không train hay fine-tune model) biến **full report đã đúng và đủ** thành **deck trên Canva**: dày thông tin, logic, đa dạng cách thể hiện, sửa được, theo đúng template của người dùng, và không phải hướng dẫn lại từ đầu mỗi lần."));
c.push(p("Điểm khác biệt so với các công cụ hiện có:"));
c.push(bullet("**Không mất ý:** mọi ý quan trọng của report đều có chỗ trên deck, kiểm tra bằng cơ chế đối chiếu ngược."));
c.push(bullet("**Chọn cách thể hiện theo ý nghĩa nội dung:** hỏi \"các ý này liên hệ với nhau kiểu gì\", không bốc bố cục từ catalog theo loại trang."));
c.push(bullet("**Theo template của người dùng:** đổi cách thể hiện, không đổi bộ nhận diện."));
c.push(note("**Nguyên tắc ưu tiên:** làm đúng trước khi làm đủ. Cái gì chưa làm tốt thì để trống và báo, không làm ẩu."));

// 2
c.push(h1("2. Người dùng và vấn đề"));
c.push(p("**Người dùng v1:** sinh viên làm thuyết trình môn học và case competition / pitch (hai loại dùng chung một logic), bắt đầu từ chính nhóm."));
c.push(p("**Đầu vào:** full report hoặc full content đã chốt, kèm reference, flow, framework nếu có, và template của người dùng."));
c.push(p("**Template nhận ở 3 dạng: file .pptx, PDF hoặc ảnh chụp.** Với .pptx, skill đọc trực tiếp màu, font, lưới, layout. Với PDF và ảnh, skill rút ra màu, font gần nhất và lưới, rồi đưa cho người dùng xác nhận ở bước brief trước khi dùng. Template chỉ dùng để lấy bộ nhận diện; việc hoàn thiện một deck .pptx có sẵn vẫn để sau v1 (mục 3)."));
c.push(table(["Vấn đề hiện tại", "Yêu cầu cho skill", "Cách kiểm tra"], [
  ["Content bị cắt mất ý quan trọng", "Liệt kê mọi ý của report trước khi rút gọn; ý nào cũng có chỗ đến", "Bảng đối chiếu ý → slide, không ý A nào bỏ trống"],
  ["Format chỉ có bảng, bullet, flow đơn giản", "Chọn cách thể hiện theo quan hệ giữa các ý", "Storyboard ghi rõ cách thể hiện cho từng slide"],
  ["Thừa khoảng trống", "Thiếu nội dung thì đổi cách thể hiện hoặc phóng to figure", "Soát ảnh render: không có mảng trống lớn vô cớ"],
  ["Phải hướng dẫn kỹ, tốn thời gian", "Quy tắc flow, bố cục, figure viết sẵn trong skill", "Số vòng sửa mỗi deck"],
  ["Chữ, chi tiết bị nhoè", "Chữ, bảng, chart là object thật, không làm slide dạng ảnh", "Bấm vào sửa được chữ trên Canva"],
  ["Nhìn là biết AI làm", "Cấm lặp khung; icon chỉ dùng khi mang nghĩa", "Tối đa 2 slide liền nhau cùng một khung"],
  ["Chất lượng không đồng nhất", "Theo template, có checklist tự soát", "Mọi slide qua checklist trước khi giao"],
], [3, 4, 4]));

// 3
c.push(h1("3. Phạm vi v1"));
c.push(p("v1 làm thật tốt **phần thân** của deck: các slide nội dung."));
c.push(table(["Làm trong v1", "Để sau"], [
  ["Đọc report, lập bảng ý, viết content theo slide", "Tự research thêm ngoài report"],
  ["Storyboard và chọn cách thể hiện", "Animation, transition, video"],
  ["Bảng, chart cơ bản, flow, timeline, matrix, so sánh, hierarchy, persona, framework có tên", "Sơ đồ phức tạp nhiều lớp (chừa khung cho người dùng tự dựng)"],
  ["Màu, font, lưới theo template của người dùng", "Cover nghệ thuật, collage ảnh, mockup sản phẩm"],
  ["Chừa chỗ ảnh, ghi chú cần ảnh gì", "Tự tìm ảnh người thật, ảnh có bản quyền"],
  ["Ghi citation đúng như report", "Tự thêm hoặc sửa nguồn"],
  ["Đầu ra trên Canva", "Đầu vào là deck .pptx có sẵn (hoàn thiện deck)"],
  ["Academic: môn học, case competition", "Báo cáo công việc, sales, pitch gọi vốn"],
], [1, 1]));
c.push(gap());
c.push(p("Slide cover, divider và team member làm theo template đơn giản ở v1."));

// 4
c.push(h1("4. Quy trình: 8 bước, 3 cổng duyệt"));
c.push(p("Ở mỗi cổng duyệt, chưa ổn thì sửa ngay tại đó rồi mới đi tiếp. AI không tự nhảy qua bước."));
c.push(table(["#", "Bước", "Đầu ra", "Cổng"], [
  ["1", "Người dùng đưa full report / full content + template", "", ""],
  ["2", "AI hỏi brief: mục đích, số slide, chế độ Present / Read, ngôn ngữ", "Brief", ""],
  ["3", "Bảng ý + content: đánh số ý, gắn mức A/B/C, ý nào vào slide nào, ý nào bị bỏ", "Bảng ý", "**Duyệt 1**"],
  ["4", "Storyboard: mỗi slide một thông điệp, ý định, cách thể hiện, figure, nguồn ý", "Storyboard + đối chiếu ngược lần 1", "**Duyệt 2**"],
  ["5", "Làm thử 3 slide trên template của người dùng", "3 slide trên Canva", "**Duyệt 3**"],
  ["6", "Dựng cả deck: chữ và bảng là object sửa được", "Deck", ""],
  ["7", "AI tự soát trên ảnh render + đối chiếu ngược lần 2", "Báo cáo soát", ""],
  ["8", "Giao deck trên Canva", "", ""],
], [0.5, 5, 3, 1.3]));
c.push(gap());
c.push(p("Deck dài làm **theo từng section** để giữ chất lượng và tiết kiệm lượt dùng."));

// 5
c.push(h1("5. Giữ ý và đối chiếu ngược"));
c.push(p("Report là nguồn duy nhất: AI được rút chữ và đổi hình thức, **không được đổi nghĩa**."));
c.push(h2("5.1 Quy tắc"));
[
  "Trước khi viết slide, đánh số mọi ý của report: luận điểm, số liệu, framework, so sánh, khuyến nghị, trade-off, hạn chế.",
  "Gắn mức cho từng ý: **A** bắt buộc lên slide · **B** vào speaker notes · **C** vào appendix hoặc bỏ. Người dùng duyệt (cổng 1).",
  "Số, đơn vị, tên riêng, citation chép nguyên. Số tự tính phải ghi công thức và được duyệt.",
  "Không thêm ý, ví dụ hay benchmark không có trong report.",
  "Gặp mâu thuẫn trong report thì báo, không tự sửa.",
  "Không đủ chỗ thì tách slide hoặc đổi cách thể hiện, không âm thầm cắt ý A.",
  "Cuối cùng đối chiếu ngược: mọi ý A có mặt trên deck, đúng nghĩa.",
].forEach((t) => c.push(num(t, "rules")));
c.push(h2("5.2 Bảng ý có định danh"));
c.push(p("**Một ý** là một luận điểm có thể đúng hoặc sai một cách độc lập. Mỗi số liệu (số + đơn vị) là **một dữ kiện riêng**, gắn vào ý chứa nó. Câu chứa hai luận điểm thì tách thành hai ý. Định nghĩa này là **tạm thời**, xem lại sau M2."));
c.push(p("Mỗi ý có mã riêng không đổi suốt quy trình (vd. `I-012`), loại ý, mức A/B/C, vị trí trong report, câu gốc, và các dữ kiện rút ra (số + đơn vị, tên riêng, thuật ngữ, citation). Mọi phần tử chữ trên slide mang danh sách mã ý nó lấy từ đâu. Phần tử nội dung không có nguồn bị coi là ý tự thêm."));
c.push(h2("5.3 Đối chiếu ngược: 5 lớp (bản nháp, cần phát triển)"));
c.push(p("Chạy hai lần: sau storyboard (cổng 2) và sau khi dựng xong deck (bước 7)."));
c.push(table(["Lớp", "Kiểm tra gì", "Bắt được lỗi kiểu", "Cách làm"], [
  ["1. Phủ", "Mỗi ý A gắn với ít nhất 1 phần tử trên slide; ý B có trong notes", "Ý A bị rơi mất", "Đếm từ danh sách mã ý"],
  ["2. Dữ kiện", "Số, đơn vị, tên riêng, citation khớp đúng ý được gắn", "Sai số, đổi đơn vị, số lạ không có nguồn", "So khớp sau chuẩn hoá"],
  ["3. Nghĩa", "Chữ trên slide giữ đủ nghĩa của ý A", "Thiếu một vế, đổi nghĩa, phóng đại, nói nhẹ đi", "Subagent riêng: chỉ thấy câu gốc + chữ trên slide"],
  ["4. Chéo slide", "Hai ô gần như trùng chữ; cùng một số liệu mang hai tên", "Ô sau chép ô trước làm rơi ý thật; thuật ngữ lệch", "So độ giống; gom dữ kiện theo giá trị"],
  ["5. Đọc ngược", "Chỉ đọc deck, tóm tắt lại, so với danh sách ý A", "Ý có mặt nhưng không còn nhận ra", "Subagent riêng: không được xem report"],
], [1.2, 3, 3, 3]));
c.push(gap());
c.push(p("**Lớp 3 và lớp 5 chạy bằng subagent**, tách khỏi phiên đang dựng deck: subagent mới không mang ngữ cảnh của phiên chính và chỉ nhận đúng đầu vào ghi ở cột \"Cách làm\". Như vậy AI không tự chấm bài của chính mình."));
c.push(p("Lỗi lớp 1–2 và \"đổi nghĩa\" ở lớp 3 **chặn** việc giao deck; còn lại là cảnh báo. Mâu thuẫn trong chính report chỉ báo, không tự sửa."));
c.push(p("**Hai mẫu lỗi dùng làm ca kiểm thử** (viết lại thành report tự tạo, không dùng dữ liệu gốc):"));
c.push(bullet("**Ô trùng làm rơi ý:** hai ô trung hạn và dài hạn trùng nguyên văn; ý dài hạn thật không xuất hiện ở đâu."));
c.push(bullet("**Một số liệu, hai tên gọi:** report gọi cùng một con số bằng hai chỉ số khác nhau ở hai phần."));
c.push(note("**Gắn cờ (v1.1):** hiện mới có 2 ca kiểm thử, chưa đủ để chứng minh \"bắt được mọi lỗi\" ở M2. Đề xuất tăng lên khoảng 8–10 ca, mỗi lớp ít nhất 1 ca. Chưa phải yêu cầu, cần nhóm xem lại."));

// 6
c.push(h1("6. Chọn cách thể hiện"));
c.push(h2("6.1 Ý định của slide"));
c.push(p("Mỗi slide được gán một **ý định chính** và tối đa một ý định phụ. Danh mục khoảng 48 ý định chia 5 nhóm (chi tiết trong docs/design/intents.md):"));
c.push(table(["Nhóm", "Ví dụ"], [
  ["A. Định lượng — dữ liệu nói gì", "Con số đắt giá, thay đổi theo thời gian, xếp hạng, bộ phận/tổng thể, độ lệch, phân bố, tương quan"],
  ["B. Cấu trúc — các phần liên hệ thế nào", "Quy trình, nhân quả, phân cấp, vòng lặp, tầng, phễu, ma trận 2×2, **framework có tên**, **hành trình khách hàng**, **campaign nhiều giai đoạn**"],
  ["C. Lập luận — thuyết phục", "Khẳng định + bằng chứng, so sánh, vấn đề → giải pháp, đánh đổi, phương án + tiêu chí, khuyến nghị, rủi ro"],
  ["D. Kể chuyện — làm người nghe nhớ", "Câu chuyện, trích dẫn, ẩn dụ, câu hỏi khơi gợi, chân dung người dùng, tầm nhìn"],
  ["E. Điều hướng — người nghe đang ở đâu", "Mục lục, ngăn chương, tóm tắt, cầu nối, kêu gọi hành động, roadmap"],
], [3, 6]));
c.push(gap());
c.push(p("Từ 3 ý định ngang nhau trở lên trên một slide → skill **đề xuất tách slide**."));
c.push(h2("6.2 Hai chế độ độ dày"));
c.push(table(["Chế độ", "Dùng khi"], [
  ["Present", "Đứng thuyết trình, chiếu màn hình — thoáng hơn (mặc định)"],
  ["Read", "Nộp file, người chấm tự đọc — chi tiết hơn"],
], [1, 4]));
c.push(gap());
c.push(p("Skill luôn hỏi chế độ ở bước brief. **Không đặt ngưỡng cứng** về số từ hay cỡ chữ (quyết định 0003)."));
c.push(p("Để script ở bước 7 có cái để đo, v1.1 thêm **ngưỡng mềm**: vượt ngưỡng thì **chỉ cảnh báo, không chặn**. Con số dưới đây là giá trị khởi điểm, chỉnh lại sau M3."));
c.push(table(["Ngưỡng mềm", "Present", "Read"], [
  ["Cỡ chữ thân tối thiểu", "14 pt", "10 pt"],
  ["Mức lấp vùng chữ (diện tích chữ / diện tích ô)", "40–85%", "50–95%"],
], [3, 1, 1]));
c.push(gap());
c.push(h2("6.3 Ngữ pháp ghép từ thành phần"));
c.push(p("Cách thể hiện không bốc từ một catalog cố định mà **ghép từ các thành phần bố cục**: chia lưới, điểm nhấn, tương phản kích thước, khoảng trắng, tràn viền, hướng đọc, cách mã hoá (chữ, số, sơ đồ, hình). Các thành phần được **rút phần lớn từ slide mẫu** của nhóm (mốc M1)."));
c.push(p("Mỗi cách thể hiện được mô tả thành một thẻ: dùng khi nào, không dùng khi nào, các ô nội dung và sức chứa chữ, vùng bố cục theo tỉ lệ, đặc trưng cho bộ lập nhịp. Định dạng thẻ theo schema/representation.schema.json."));
c.push(h2("6.4 Nhịp deck"));
c.push(bullet("Tối đa 2 slide liền nhau cùng một khung."));
c.push(bullet("Xen kẽ slide dày và slide thoáng; có slide \"nghỉ\" ở điểm chuyển ý."));
c.push(bullet("Icon chỉ dùng khi mang nghĩa."));

// 7
c.push(h1("7. Ngôn ngữ thiết kế"));
c.push(p("Màu, font, lưới **luôn theo template của người dùng**. Các quy tắc dưới đây rút từ slide mẫu của nhóm và áp dụng bên trong template đó."));
c.push(table(["Đặc điểm", "Quy tắc cho skill"], [
  ["Thanh điều hướng section", "Có khi template cho phép, tô đậm section hiện tại"],
  ["Tiêu đề lớn, rõ cấp", "Tiêu đề nói luôn kết luận khi slide có kết luận"],
  ["2–4 module trên một slide", "Chia theo lưới, có thứ tự đọc rõ"],
  ["Keyword in đậm hoặc tô màu", "Chỉ nhấn từ mang ý, không tô cả câu"],
  ["Dải key takeaway", "Dùng cho slide phân tích"],
  ["Framework được gọi tên (SWOT, PESTEL, VRIO…)", "Hình dạng bố cục đi theo đúng cấu trúc framework"],
  ["Ảnh, screenshot đi cùng chữ", "Ảnh phải minh hoạ một ý cụ thể"],
  ["Citation ngay trên slide", "Đúng như report"],
], [1, 1]));
c.push(gap());
c.push(p("**Không học theo:** nhồi nguyên đoạn report vào ô; canh đều hai bên làm chữ giãn; chữ nhỏ đè lên nền ảnh hoặc hoạ tiết tối; font viết tay cho đoạn dài."));

// 8
c.push(h1("8. Nền tảng và đầu ra"));
c.push(bullet("**Chạy trên Claude trước.** Nén thư mục skill thành ZIP, tải lên ở Customize → Skills, bật code execution."));
c.push(bullet("**Đầu ra trên Canva.** Dựng PPTX (chữ, bảng là object sửa được) rồi import vào Canva."));
c.push(bullet("**Chart:** **mặc định vẽ bằng shape** (object sửa được trong PPTX). **Claude in Chrome** tạo chart trực tiếp trên Canva chỉ để thử nghiệm ở M0, chưa dùng trong quy trình chính, vì thao tác qua giao diện Canva dễ hỏng và khó tái lập."));
c.push(bullet("**Không tạo slide dạng ảnh:** chữ trong ảnh AI sinh ra dễ nhoè, sai và không sửa được. Ảnh chỉ dùng để minh hoạ."));
c.push(note("**Cần kiểm chứng ở M0:** giới hạn khi import PPTX vào Canva (số element mỗi file, bảng, font). Nhóm chưa nắm rõ — không thiết kế dựa trên con số nào cho tới khi test."));
c.push(gap());
c.push(p("ChatGPT và các AI khác dùng cùng chuẩn Agent Skills nên về nguyên tắc tái dùng được; để sau v1."));

// 9
c.push(h1("9. Cấu trúc skill và repo"));
c.push(table(["Trong skill", "Chứa gì", "Lấy từ repo"], [
  ["SKILL.md", "Khi nào dùng, 8 bước, 3 cổng duyệt — giữ ngắn", "docs/design/workflow.md"],
  ["references/content-rules.md", "Giữ ý A/B/C, đối chiếu ngược", "docs/design/content-fidelity.md"],
  ["references/design-language.md", "Ngữ pháp, nhịp deck, Present/Read", "docs/design/intents.md"],
  ["references/layouts/", "Thành phần bố cục + thẻ cách thể hiện", "grammar/"],
  ["references/qa-checklist.md", "Lỗi hay gặp, bổ sung sau mỗi deck", "evals/"],
  ["scripts/", "Dựng PPTX, render, kiểm tra tràn chữ", "engine/"],
  ["assets/", "Font, icon được phép dùng", ""],
], [3, 4, 3]));
c.push(gap());
c.push(note("**Repo công khai.** Slide mẫu, report và deck của nhóm có bài làm của người khác, ảnh và thông tin cá nhân. Chúng **không bao giờ được commit** — để trong thư mục private/ (git bỏ qua) hoặc chia sẻ ngoài git. Thẻ trong repo chỉ ghi cấu trúc; ảnh mẫu (nếu có) phải che chữ và thông tin cá nhân."));

// 10
c.push(h1("10. Tiêu chí chất lượng"));
c.push(table(["Hạng mục", "Đạt khi", "Mức"], [
  ["Đủ ý", "Mọi ý mức A có trên deck", "Bắt buộc"],
  ["Đúng nguồn", "Không sai số liệu, không ý tự thêm, không đổi nghĩa", "Bắt buộc"],
  ["Đúng template", "Màu, font, lưới theo template người dùng", "Bắt buộc"],
  ["Sửa được", "Chữ, bảng, chart chỉnh được trên Canva", "Bắt buộc"],
  ["Hiển thị", "Không tràn, đè, cắt chữ sau khi lên Canva. Cỡ chữ dưới ngưỡng mềm (mục 6.2) thì cảnh báo", "Bắt buộc"],
  ["Đúng cách thể hiện", "Cách thể hiện hợp với ý định của slide", "Nên đạt"],
  ["Đa dạng", "Tối đa 2 slide liền nhau cùng một khung", "Nên đạt"],
  ["Khoảng trống", "Không có mảng trống lớn vô chủ đích. Mức lấp vùng chữ ngoài ngưỡng mềm (mục 6.2) thì cảnh báo", "Nên đạt"],
  ["Công sửa tay", "Không quá 2 vòng sửa sau bản đầu", "Nên đạt"],
], [2, 5, 1.5]));
c.push(gap());
c.push(p("Mỗi lỗi lặp lại được ghi vào qa-checklist — đó là cách skill tốt lên qua từng deck. Ca kiểm thử dùng report tự viết trong examples/; report thật của nhóm chạy trong private/."));

// 11
c.push(h1("11. Lộ trình"));
c.push(p("Bước đầu tiên là thử đường ra Canva, vì nếu nó hỏng thì mọi thứ phía sau phải đổi."));
c.push(table(["Mốc", "Việc", "Xong khi", "Người kiểm tra"], [
  ["M0", "PPTX 3 slide (chữ dày, bảng, chart bằng shape) import vào Canva; thử chart bằng Claude in Chrome; đo giới hạn element", "Biết cái gì giữ được, giới hạn thật là bao nhiêu", "@nhthinh1110"],
  ["M1", "Chọn 30–40 slide mẫu tiêu biểu, rút thành phần bố cục → ngữ pháp v1", "Có ngữ pháp cho các ý định academic hay gặp", "@itskoi-thefish"],
  ["M2", "Pipeline content: bảng ý, gắn mức, storyboard, đối chiếu ngược", "Bắt được mọi lỗi cài sẵn trong ca kiểm thử", "@daohuuloc1405-sudo"],
  ["M3", "Dựng 8–10 cách thể hiện hay dùng nhất trên template người dùng", "Mỗi cách thể hiện qua checklist", "@nhthinh1110"],
  ["M4", "Ráp skill, chạy cả deck từ một report thật (không công khai)", "Qua hết mục bắt buộc", "@itskoi-thefish"],
  ["M5", "Chạy report môn khác, sửa skill", "Không quá 2 vòng sửa", "@daohuuloc1405-sudo"],
], [0.8, 5, 3.5, 2]));
c.push(gap());
c.push(p("**Người kiểm tra** (thêm ở v1.1) soát từng bước của mốc và xác nhận cột \"Xong khi\" trước khi mốc được đóng. Người kiểm tra không phải người làm chính của mốc đó. Bảng trên là đề xuất, nhóm chốt khi duyệt PR."));
c.push(note("**Gắn cờ (v1.1):** rủi ro \"tốn lượt dùng\" (mục 13) chưa có cách đo. Đề xuất thêm chỉ số chi phí, ví dụ số lượt dùng cho mỗi 10 slide, vào tiêu chí của M4. Chưa phải yêu cầu, cần nhóm xem lại."));
c.push(gap());
c.push(p("Cách thể hiện nào chưa đạt thì để ngoài v1 — làm đúng trước khi làm đủ."));

// 12
c.push(h1("12. Vai trò và cách làm việc"));
c.push(p("Vai **chưa chốt**; hiện mọi người cùng phụ trách mọi thư mục. Đề xuất chia theo mốc:"));
c.push(table(["Vai", "Phụ trách", "Mốc"], [
  ["A — Thiết kế", "Rút thành phần bố cục từ slide mẫu, ngữ pháp cách thể hiện, nhịp deck, SKILL.md", "M1, M3"],
  ["B — Engine", "Đọc template, dựng PPTX, đưa lên Canva, render, soát tràn chữ", "M0 (làm đầu tiên), M3"],
  ["C — Nội dung & chất lượng", "Bảng ý A/B/C, đối chiếu ngược, qa-checklist, ca kiểm thử, chạy report thật", "M2, M4, M5"],
], [2, 5, 2]));
c.push(gap());
c.push(p("**Quy tắc làm việc:**"));
c.push(bullet("Không push thẳng vào main: mỗi việc một nhánh → PR → ít nhất 1 người khác duyệt → merge → xoá nhánh."));
c.push(bullet("Điền đủ mẫu PR, trong đó có ô \"Không có dữ liệu riêng tư\"."));
c.push(bullet("Quyết định lớn ghi thành file mới trong docs/decisions/ (tiếp theo: 0004)."));
c.push(bullet("Cuối mỗi buổi làm việc thêm một mục vào docs/worklog.md."));
c.push(bullet("Họp 30 phút mỗi tuần chốt ưu tiên."));

// 13
c.push(h1("13. Rủi ro và câu hỏi mở"));
c.push(table(["Rủi ro", "Cách xử lý"], [
  ["Cắt nền ảnh, minh hoạ riêng, bản đồ phức tạp", "Skill chừa khung và ghi rõ cần ảnh gì"],
  ["Chất lượng dao động giữa các lần chạy", "Cổng duyệt, thẻ cách thể hiện, script kiểm tra"],
  ["Deck dài tốn nhiều lượt dùng", "Làm theo từng section"],
  ["AI chép nội dung từ slide mẫu vào deck mới", "Thẻ chỉ ghi cấu trúc; ảnh mẫu che chữ"],
  ["Lộ dữ liệu riêng tư qua repo công khai", "private/ trong .gitignore; ô kiểm tra trong mẫu PR"],
  ["Dùng AI cho bài chấm điểm", "Kiểm tra quy định từng môn trước khi nộp"],
], [1, 1]));
c.push(gap());
c.push(p("**Câu hỏi mở:**"));
[
  "Slide tiếng Anh, tiếng Việt hay cả hai? Quyết định bộ font.",
  "Canva Free hay Pro? Ảnh hưởng font và ảnh dùng được.",
  "Một \"ý\" nhỏ tới mức nào? **Tạm chốt ở v1.1:** một luận điểm đúng/sai được độc lập (mục 5.2).",
  "Mang mã ý theo deck sang Canva bằng cách nào: speaker notes hay file đi kèm?",
  "Template người dùng đưa vào ở dạng nào? **Đã chốt ở v1.1:** .pptx, PDF hoặc ảnh chụp (mục 2).",
  "Chia vai A/B/C cho 3 người thế nào?",
].forEach((t) => c.push(bullet(t)));

// 14
c.push(h1("14. Lịch sử thay đổi"));
c.push(table(["Phiên bản", "Ngày", "Thay đổi"], [
  ["1.0", "2026-12-18", "Bản đầu: gộp spec New Gen Academic với quyết định 0001, 0003"],
  ["1.1", "2026-12-18", "Template nhận .pptx, PDF, ảnh (mục 2) · định nghĩa tạm \"một ý\" (5.2) · lớp 3 và 5 chạy bằng subagent (5.3) · ngưỡng mềm cảnh báo cho Hiển thị và Khoảng trống (6.2, 10) · chart mặc định vẽ bằng shape (8) · thêm người kiểm tra cho từng mốc (11) · gắn cờ: tăng ca kiểm thử M2, chỉ số chi phí M4"],
], [1, 1.3, 5]));

// ---------- document ----------
const doc = new Document({
  creator: "intent-slides",
  title: "Spec v1 — intent-slides",
  styles: {
    default: { document: { run: { font: FONT, size: 21 } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal",
        run: { font: FONT, size: 48, bold: true, color: ACCENT },
        paragraph: { spacing: { before: 0, after: 120 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 30, bold: true, color: ACCENT },
        paragraph: { spacing: { before: 360, after: 140 }, keepNext: true, outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "B7C4D3", space: 4 } } } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FONT, size: 24, bold: true, color: "2E5C8A" },
        paragraph: { spacing: { before: 220, after: 100 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: {
    config: [
      { reference: "bul", levels: [
        { level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
        { level: 1, format: LevelFormat.BULLET, text: "–", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 1080, hanging: 270 } } } } ] },
      { reference: "rules", levels: [
        { level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
          style: { paragraph: { indent: { left: 540, hanging: 360 } } } } ] },
    ],
  },
  sections: [{
    properties: { page: { margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER,
      children: [new TextRun({ text: "Spec v1 — intent-slides · trang ", size: 16, color: "888888" }),
        new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "888888" })] })] }) },
    children: c,
  }],
});

Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(process.argv[2], buf);
  console.log("written", process.argv[2], buf.length);
});
