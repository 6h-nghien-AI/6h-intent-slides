"""M0: dựng các file PPTX test để thử import vào Canva.

Chạy:  python engine/m0/build_m0.py --out engine/m0/out

Sinh ra:
  m0_core_arial.pptx      3 slide lõi (chữ dày + bullet 2 cấp, bảng 6x5 gộp ô, chart vẽ bằng shape), font Arial
  m0_core_gfont.pptx      cùng nội dung, font Google "Be Vietnam Pro"
  m0_density.pptx         3 slide lần lượt 50 / 100 / 200 element
  m0_long_36.pptx         deck 36 slide trộn 3 loại slide lõi

Mỗi slide có speaker notes mang mã ý dạng [IDEA:Sxx-Iyy] để kiểm tra
Canva còn giữ notes và mã ý sau khi import hay không.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Pt

SLIDE_W, SLIDE_H = Emu(12192000), Emu(6858000)  # 16:9, 13.333 x 7.5 in
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x6B, 0x72, 0x80)
ACCENT = RGBColor(0x1D, 0x4E, 0xD8)
ACCENT_2 = RGBColor(0xF5, 0x9E, 0x0B)
GRID = RGBColor(0xD1, 0xD5, 0xDB)
HEAD_FILL = RGBColor(0xE0, 0xE7, 0xFF)

FONT_ARIAL = "Arial"
FONT_GFONT = "Be Vietnam Pro"


def inch(x: float) -> Emu:
    return Emu(int(x * 914400))


def new_prs() -> Presentation:
    prs = Presentation()
    prs.slide_width, prs.slide_height = SLIDE_W, SLIDE_H
    return prs


def blank(prs: Presentation):
    return prs.slides.add_slide(prs.slide_layouts[6])


def set_notes(slide, idea_code: str, extra: str = "") -> None:
    slide.notes_slide.notes_text_frame.text = (
        f"[IDEA:{idea_code}] Ghi chú người nói: tiếng Việt có dấu (ă â ê ô ơ ư đ). {extra}".strip()
    )


def style_run(run, font: str, size: float, bold=False, color=INK) -> None:
    run.font.name = font
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color


def add_title(slide, text: str, font: str, subtitle: str | None = None) -> None:
    tb = slide.shapes.add_textbox(inch(0.5), inch(0.3), inch(12.3), inch(0.8))
    tb.name = "title"
    tf = tb.text_frame
    tf.word_wrap = True
    style_run(tf.paragraphs[0].add_run(), font, 28, bold=True)
    tf.paragraphs[0].runs[0].text = text
    if subtitle:
        p = tf.add_paragraph()
        r = p.add_run()
        r.text = subtitle
        style_run(r, font, 13, color=MUTED)


# ---------- Slide 1: chữ dày + bullet 2 cấp ----------
DENSE_BULLETS = [
    (0, "Thị trường đồ thể thao Việt Nam tăng trưởng ổn định giai đoạn 2021–2025, động lực chính đến từ nhóm khách hàng đô thị 18–35 tuổi."),
    (1, "Tỷ lệ người trưởng thành chơi thể thao ít nhất một lần mỗi tuần tăng rõ rệt sau đại dịch, kéo theo nhu cầu giày chạy bộ và trang phục tập luyện."),
    (1, "Kênh thương mại điện tử chiếm tỷ trọng ngày càng lớn; khách hàng so sánh giá trên nhiều sàn trước khi quyết định mua."),
    (0, "Đối thủ cạnh tranh trực tiếp gồm các thương hiệu quốc tế định vị cao cấp và các chuỗi nội địa định vị giá rẻ."),
    (1, "Nhóm cao cấp mạnh về nhận diện thương hiệu nhưng giá bán cao hơn 30–50% so với mặt bằng chung."),
    (1, "Nhóm giá rẻ linh hoạt về mẫu mã nhưng yếu ở trải nghiệm cửa hàng và dịch vụ hậu mãi."),
    (0, "Khoảng trống chiến lược: phân khúc tầm trung với trải nghiệm thử sản phẩm tại chỗ, đổi trả dễ dàng và cộng đồng người chơi."),
    (1, "Đề xuất ưu tiên mở rộng cửa hàng quy mô vừa tại các thành phố loại 2 như Đà Nẵng, Cần Thơ, Hải Phòng."),
    (1, "Kết hợp chương trình thành viên và sự kiện chạy bộ cuối tuần để giữ chân khách hàng trung thành."),
]


def slide_dense_text(prs, font: str, idea: str):
    s = blank(prs)
    add_title(s, "Bối cảnh thị trường và khoảng trống chiến lược", font,
              "Tóm tắt phân tích từ báo cáo (nội dung hư cấu để kiểm thử)")
    tb = s.shapes.add_textbox(inch(0.5), inch(1.5), inch(12.3), inch(5.6))
    tb.name = "body_bullets"
    tf = tb.text_frame
    tf.word_wrap = True
    for i, (lvl, text) in enumerate(DENSE_BULLETS):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = lvl
        bullet = "•" if lvl == 0 else "–"
        r = p.add_run()
        r.text = f"{bullet} {text}"
        style_run(r, font, 16 if lvl == 0 else 14, bold=(lvl == 0), color=INK if lvl == 0 else MUTED)
        p.space_after = Pt(4)
        if lvl == 1:
            # thụt lề cấp 2 bằng XML marL để không phụ thuộc vào master
            p._pPr.set("marL", str(inch(0.45)))
    set_notes(s, idea, "Slide chữ dày, 9 dòng, bullet 2 cấp.")
    return s


# ---------- Slide 2: bảng 6x5 có gộp ô ----------
TABLE = [
    ["Tiêu chí", "Decathlon", "Đối thủ A", "Đối thủ B", "Ghi chú"],
    ["Giá trung bình (nghìn đ)", "450", "820", "310", "Khảo sát 12/2026"],
    ["Số cửa hàng", "18", "25", "60", ""],
    ["Kênh online", "Mạnh", "Trung bình", "Mạnh", ""],
    ["Đổi trả", "365 ngày", "30 ngày", "7 ngày", "Theo chính sách công bố"],
    ["Đánh giá chung", "Tầm trung, trải nghiệm tốt", "", "", ""],
]


def slide_table(prs, font: str, idea: str):
    s = blank(prs)
    add_title(s, "So sánh đối thủ cạnh tranh", font, "Bảng 6×5, có ô gộp ngang và gộp dọc")
    rows, cols = len(TABLE), len(TABLE[0])
    gf = s.shapes.add_table(rows, cols, inch(0.5), inch(1.6), inch(12.3), inch(4.2))
    gf.name = "compare_table"
    tbl = gf.table
    widths = [3.0, 2.3, 2.3, 2.3, 2.4]
    for i, w in enumerate(widths):
        tbl.columns[i].width = inch(w)
    for r in range(rows):
        for c in range(cols):
            cell = tbl.cell(r, c)
            cell.text = TABLE[r][c]
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            para = cell.text_frame.paragraphs[0]
            para.alignment = PP_ALIGN.LEFT if c in (0, 4) else PP_ALIGN.CENTER
            for run in para.runs:
                style_run(run, font, 14, bold=(r == 0 or c == 0))
            cell.fill.solid()
            cell.fill.fore_color.rgb = HEAD_FILL if r == 0 else RGBColor(0xFF, 0xFF, 0xFF)
    # gộp ngang: hàng cuối, cột 1..3
    tbl.cell(5, 1).merge(tbl.cell(5, 3))
    # gộp dọc: cột "Ghi chú", hàng 2..3
    tbl.cell(2, 4).merge(tbl.cell(3, 4))
    tbl.cell(2, 4).text = "Số liệu ước tính"
    for run in tbl.cell(2, 4).text_frame.paragraphs[0].runs:
        style_run(run, font, 14)
    set_notes(s, idea, "Bảng có 2 vùng gộp ô: (6,2)-(6,4) và (3,5)-(4,5).")
    return s


# ---------- Slide 3: chart vẽ bằng shape ----------
CHART = [("2021", 120), ("2022", 150), ("2023", 185), ("2024", 230), ("2025", 270)]


def slide_shape_chart(prs, font: str, idea: str):
    s = blank(prs)
    add_title(s, "Doanh thu ngành đồ thể thao (tỷ đồng, hư cấu)", font,
              "Biểu đồ cột dựng hoàn toàn bằng shape: trục, cột, nhãn số, chú thích")
    x0, y0, w, h = 1.2, 1.7, 10.5, 4.6  # vùng vẽ (inch)
    base_y = y0 + h
    vmax = 300
    # trục
    ax = s.shapes.add_connector(1, inch(x0), inch(base_y), inch(x0 + w), inch(base_y))
    ax.line.color.rgb = INK
    ay = s.shapes.add_connector(1, inch(x0), inch(y0), inch(x0), inch(base_y))
    ay.line.color.rgb = INK
    # lưới + nhãn trục y
    for v in range(0, vmax + 1, 100):
        y = base_y - h * v / vmax
        if v:
            g = s.shapes.add_connector(1, inch(x0), inch(y), inch(x0 + w), inch(y))
            g.line.color.rgb = GRID
        lb = s.shapes.add_textbox(inch(x0 - 0.8), inch(y - 0.18), inch(0.7), inch(0.35))
        lb.text_frame.text = str(v)
        lb.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
        style_run(lb.text_frame.paragraphs[0].runs[0], font, 11, color=MUTED)
    slot = w / len(CHART)
    bar_w = slot * 0.55
    for i, (label, val) in enumerate(CHART):
        bx = x0 + slot * i + (slot - bar_w) / 2
        bh = h * val / vmax
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, inch(bx), inch(base_y - bh), inch(bar_w), inch(bh))
        bar.name = f"bar_{label}"
        bar.fill.solid()
        bar.fill.fore_color.rgb = ACCENT_2 if i == len(CHART) - 1 else ACCENT
        bar.line.fill.background()
        vl = s.shapes.add_textbox(inch(bx), inch(base_y - bh - 0.4), inch(bar_w), inch(0.35))
        vl.text_frame.text = str(val)
        vl.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        style_run(vl.text_frame.paragraphs[0].runs[0], font, 13, bold=True)
        xl = s.shapes.add_textbox(inch(bx), inch(base_y + 0.05), inch(bar_w), inch(0.35))
        xl.text_frame.text = label
        xl.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER
        style_run(xl.text_frame.paragraphs[0].runs[0], font, 12, color=MUTED)
    # chú thích
    src = s.shapes.add_textbox(inch(0.5), inch(6.95), inch(12), inch(0.35))
    src.text_frame.text = "Nguồn: số liệu giả lập phục vụ kiểm thử M0. Cột cam = năm dự báo."
    style_run(src.text_frame.paragraphs[0].runs[0], font, 10, color=MUTED)
    set_notes(s, idea, "Chart = 1 hình chữ nhật/cột + textbox nhãn + connector trục.")
    return s


# ---------- Slide mật độ element ----------
def slide_density(prs, n: int, font: str, idea: str):
    s = blank(prs)
    add_title(s, f"Mật độ: {n} element", font)
    cols = 20 if n > 100 else 10
    rows = -(-(n - 1) // cols)  # trừ title
    gw, gh = 12.3 / cols, 5.8 / rows
    count = 1  # title
    k = 0
    while count < n:
        r, c = divmod(k, cols)
        x, y = 0.5 + c * gw, 1.3 + r * gh
        if k % 2 == 0:
            sh = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, inch(x + 0.03), inch(y + 0.03),
                                    inch(gw - 0.06), inch(gh - 0.06))
            sh.fill.solid()
            sh.fill.fore_color.rgb = ACCENT if (r + c) % 3 else ACCENT_2
            sh.line.fill.background()
            sh.text_frame.text = f"{k + 1}"
            style_run(sh.text_frame.paragraphs[0].runs[0], font, 9, color=RGBColor(0xFF, 0xFF, 0xFF))
        else:
            tb = s.shapes.add_textbox(inch(x), inch(y), inch(gw), inch(gh))
            tb.text_frame.word_wrap = True
            tb.text_frame.text = f"Ý {k + 1}"
            style_run(tb.text_frame.paragraphs[0].runs[0], font, 9)
        count += 1
        k += 1
    set_notes(s, idea, f"Slide có đúng {n} element (gồm title).")
    assert len(s.shapes) == n, (len(s.shapes), n)
    return s


def build(out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    files = []
    for tag, font in (("arial", FONT_ARIAL), ("gfont", FONT_GFONT)):
        prs = new_prs()
        slide_dense_text(prs, font, "S01-I01")
        slide_table(prs, font, "S02-I01")
        slide_shape_chart(prs, font, "S03-I01")
        p = out / f"m0_core_{tag}.pptx"
        prs.save(p)
        files.append(p)

    prs = new_prs()
    for i, n in enumerate((50, 100, 200), start=1):
        slide_density(prs, n, FONT_ARIAL, f"S{i:02d}-D{n}")
    p = out / "m0_density.pptx"
    prs.save(p)
    files.append(p)

    prs = new_prs()
    makers = (slide_dense_text, slide_table, slide_shape_chart)
    for i in range(36):
        makers[i % 3](prs, FONT_ARIAL if i % 2 == 0 else FONT_GFONT, f"S{i + 1:02d}-I01")
    p = out / "m0_long_36.pptx"
    prs.save(p)
    files.append(p)
    return files


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "out")
    for f in build(ap.parse_args().out):
        print(f, f.stat().st_size)
