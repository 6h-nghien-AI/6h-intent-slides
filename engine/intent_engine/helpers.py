"""Hàm dựng phần tử slide bằng python-pptx.

Mỗi hàm sửa sẵn một lỗi đã biết, để renderer không phải nhớ:

- Bullet thật (``a:buChar``): python-pptx không có API, phải ghi XML.
- Cấp 2: với bullet thật, Canva đọc thành list lồng nhau, giữ thụt lề và cỡ chữ (kiểm 2026-12-20;
  M0 mất thụt lề vì bullet là ký tự gõ tay). Canva tự đổi ký tự cấp 2 thành ``◦``, nên engine
  dùng sẵn ``◦`` để PPTX và Canva trông giống nhau.
- Bảng: tắt style mặc định của theme (nền xanh, sọc hàng), tự tô hàng đầu nếu cần.
- Shape: tắt bóng đổ kế thừa từ theme, luôn ghi canh lề ngang và dọc (Canva canh trái
  chữ trong shape nếu không ghi rõ, M0).
- ``sources``: mỗi phần tử chữ mang danh sách mã ý, lưu trong alt text (``descr``) của
  shape để ``readback`` đọc lại (``docs/design/content-fidelity.md`` mục 2).
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Sequence

from lxml import etree
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Pt

SOURCES_PREFIX = "sources:"
ALT_TEXT_LIMIT = 250  # Canva cắt alt text dài hơn 250 ký tự
# Style bảng "No Style, No Grid" có sẵn trong PowerPoint
NO_STYLE_TABLE = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"

ALIGN = {"left": PP_ALIGN.LEFT, "center": PP_ALIGN.CENTER, "right": PP_ALIGN.RIGHT}
ANCHOR = {"top": MSO_ANCHOR.TOP, "middle": MSO_ANCHOR.MIDDLE, "bottom": MSO_ANCHOR.BOTTOM}


@dataclass(frozen=True)
class TextStyle:
    font: str = "Arial"
    size: float = 16
    color: str = "1F2937"
    bold: bool = False
    italic: bool = False


@dataclass(frozen=True)
class Bullet:
    text: str
    level: int = 0  # 0 hoặc 1


BULLET_CHARS = ("•", "◦")
LEVEL_2_SCALE = 0.875  # cỡ chữ cấp 2 so với cấp 1


def rgb(hex_: str) -> RGBColor:
    return RGBColor.from_string(hex_.lstrip("#").upper())


def set_sources(shape, sources: Iterable[str] | None) -> None:
    """Ghi mã ý vào alt text của shape. Bỏ trống = phần tử không mang nội dung."""
    ids = [s.strip() for s in (sources or []) if s and s.strip()]
    if not ids:
        return
    descr = SOURCES_PREFIX + " " + ", ".join(ids)
    if len(descr) > ALT_TEXT_LIMIT:
        raise ValueError(f"sources dài {len(descr)} ký tự, Canva chỉ giữ {ALT_TEXT_LIMIT}. Tách phần tử ra.")
    shape._element._nvXxPr.cNvPr.set("descr", descr)


def get_sources(shape) -> list[str]:
    descr = shape._element._nvXxPr.cNvPr.get("descr") or ""
    if not descr.startswith(SOURCES_PREFIX):
        return []
    return [s.strip() for s in descr[len(SOURCES_PREFIX):].split(",") if s.strip()]


def _style_run(run, st: TextStyle, size: float | None = None) -> None:
    f = run.font
    f.name = st.font
    f.size = Pt(size or st.size)
    f.bold = st.bold
    f.italic = st.italic
    f.color.rgb = rgb(st.color)


def _no_shadow(shape) -> None:
    """Tắt bóng: effectLst rỗng cho PowerPoint, effectRef idx=0 cho LibreOffice."""
    shape.shadow.inherit = False
    ref = shape._element.find(qn("p:style") + "/" + qn("a:effectRef"))
    if ref is not None:
        ref.set("idx", "0")


def add_line(slide, x1, y1, x2, y2, *, color: str = "6B7280", width_pt: float = 1,
             name: str | None = None):
    """Đường thẳng (trục chart, đường kẻ). Màu ghi rõ, không ăn màu và bóng của theme."""
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    ln.line.color.rgb = rgb(color)
    ln.line.width = Pt(width_pt)
    _no_shadow(ln)
    if name:
        ln.name = name
    return ln


def add_text(slide, x, y, w, h, text: str, style: TextStyle = TextStyle(), *,
             align: str = "left", anchor: str = "top", sources: Sequence[str] | None = None,
             name: str | None = None):
    """Textbox một đoạn. Tọa độ là Emu (dùng ``pptx.util.Inches``/``Emu``)."""
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ANCHOR[anchor]
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = ALIGN[align]
        if line:
            r = p.add_run()
            r.text = line
            _style_run(r, style)
    if name:
        box.name = name
    set_sources(box, sources)
    return box


def add_bullets(slide, x, y, w, h, items: Sequence[Bullet], style: TextStyle = TextStyle(), *,
                sources: Sequence[str] | None = None, name: str | None = None):
    """Danh sách bullet thật, 2 cấp. Cấp 2 đổi ký tự và cỡ chữ để vẫn rõ khi mất thụt lề."""
    box = slide.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if item.level not in (0, 1):
            raise ValueError(f"Chỉ hỗ trợ cấp 0 và 1, nhận {item.level}")
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.level = item.level
        p.alignment = PP_ALIGN.LEFT
        size = style.size * (LEVEL_2_SCALE if item.level else 1)
        r = p.add_run()
        r.text = item.text
        _style_run(r, style, size)
        pPr = p._p.get_or_add_pPr()
        indent = Pt(size * 1.2)
        pPr.set("marL", str(int(indent + Pt(style.size * 1.5) * item.level)))
        pPr.set("indent", str(-int(indent)))
        for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
            for old in pPr.findall(qn(tag)):
                pPr.remove(old)
        bu = etree.SubElement(pPr, qn("a:buChar"))
        bu.set("char", BULLET_CHARS[item.level])
    if name:
        box.name = name
    set_sources(box, sources)
    return box


def add_box(slide, x, y, w, h, *, fill: str | None = None, line: str | None = None,
            shape: MSO_SHAPE = MSO_SHAPE.RECTANGLE, text: str = "", style: TextStyle = TextStyle(),
            align: str = "center", anchor: str = "middle", sources: Sequence[str] | None = None,
            name: str | None = None):
    """Shape (cũng dùng làm cột chart). Không bóng đổ, canh chữ luôn ghi rõ."""
    shp = slide.shapes.add_shape(shape, x, y, w, h)
    _no_shadow(shp)
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = rgb(line)
    else:
        shp.line.fill.background()
    tf = shp.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = ANCHOR[anchor]
    p = tf.paragraphs[0]
    p.alignment = ALIGN[align]
    if text:
        r = p.add_run()
        r.text = text
        _style_run(r, style)
    if name:
        shp.name = name
    set_sources(shp, sources)
    return shp


def add_table(slide, x, y, w, h, rows: Sequence[Sequence[str]], style: TextStyle = TextStyle(size=13), *,
              header_fill: str | None = None, border: str | None = "D1D5DB",
              merges: Sequence[tuple[int, int, int, int]] = (), sources: Sequence[str] | None = None,
              name: str | None = None):
    """Bảng thật, không style theme. ``merges``: (hàng đầu, cột đầu, hàng cuối, cột cuối), tính từ 0."""
    n_rows, n_cols = len(rows), max(len(r) for r in rows)
    gf = slide.shapes.add_table(n_rows, n_cols, x, y, w, h)
    tbl = gf.table
    tblPr = tbl._tbl.tblPr
    for attr in ("firstRow", "bandRow", "firstCol", "lastRow", "lastCol", "bandCol"):
        tblPr.set(attr, "0")
    style_id = tblPr.find(qn("a:tableStyleId"))
    if style_id is None:
        style_id = etree.SubElement(tblPr, qn("a:tableStyleId"))
    style_id.text = NO_STYLE_TABLE
    for r, row in enumerate(rows):
        for c in range(n_cols):
            cell = tbl.cell(r, c)
            cell.text = row[c] if c < len(row) else ""
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    _style_run(run, TextStyle(style.font, style.size, style.color,
                                              bold=style.bold or (r == 0 and header_fill is not None),
                                              italic=style.italic))
            if r == 0 and header_fill:
                cell.fill.solid()
                cell.fill.fore_color.rgb = rgb(header_fill)
            else:
                cell.fill.background()
            if border:
                _cell_border(cell, border)
    for r0, c0, r1, c1 in merges:
        tbl.cell(r0, c0).merge(tbl.cell(r1, c1))
    if name:
        gf.name = name
    set_sources(gf, sources)
    return gf


def _cell_border(cell, color: str, width_pt: float = 0.75) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(qn(tag)):
            tcPr.remove(old)
        ln = etree.Element(qn(tag), w=str(int(Pt(width_pt))))
        sf = etree.SubElement(ln, qn("a:solidFill"))
        etree.SubElement(sf, qn("a:srgbClr"), val=color)
        # lnL/R/T/B phải đứng trước fill trong tcPr
        tcPr.insert(0, ln)
    # giữ đúng thứ tự lnL, lnR, lnT, lnB
    lns = [tcPr.find(qn(t)) for t in ("a:lnL", "a:lnR", "a:lnT", "a:lnB")]
    for ln in lns:
        tcPr.remove(ln)
    for i, ln in enumerate(lns):
        tcPr.insert(i, ln)


def set_notes(slide, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text
