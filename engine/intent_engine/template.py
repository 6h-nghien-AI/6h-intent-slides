"""Đọc template .pptx của người dùng ra token JSON.

Lấy: kích thước slide, bảng màu theme, font tiêu đề và font chữ thường, danh sách layout
cùng placeholder (vị trí theo tỉ lệ 0–1 của slide, khớp với ``regions`` trong schema).

Template dạng PDF hoặc ảnh (spec mục 2) không đi qua đây: skill rút token gần đúng
và cho người dùng xác nhận, rồi ghi ra cùng định dạng JSON này.
"""
from __future__ import annotations

from pathlib import Path

from lxml import etree
from pptx import Presentation

NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
COLOR_SLOTS = ("dk1", "lt1", "dk2", "lt2", "accent1", "accent2", "accent3",
               "accent4", "accent5", "accent6", "hlink", "folHlink")


def _theme_xml(master):
    for rel in master.part.rels.values():
        if rel.reltype.endswith("/theme"):
            return etree.fromstring(rel.target_part.blob)
    return None


def _color(el) -> str | None:
    if el is None or len(el) == 0:
        return None
    c = el[0]
    # srgbClr val="1F497D" | sysClr val="windowText" lastClr="000000"
    return (c.get("lastClr") or c.get("val") or "").upper() or None


def _box(shape, sw: int, sh: int) -> dict | None:
    if shape.left is None or shape.top is None or shape.width is None or shape.height is None:
        return None
    return {k: round(v, 4) for k, v in {
        "x": shape.left / sw, "y": shape.top / sh, "w": shape.width / sw, "h": shape.height / sh}.items()}


def read_template(path: str | Path) -> dict:
    prs = Presentation(str(path))
    sw, sh = prs.slide_width, prs.slide_height
    masters = []
    for m in prs.slide_masters:
        theme = _theme_xml(m)
        colors, fonts = {}, {}
        if theme is not None:
            scheme = theme.find(".//a:clrScheme", NS)
            if scheme is not None:
                for slot in COLOR_SLOTS:
                    colors[slot] = _color(scheme.find(f"a:{slot}", NS))
            for key, tag in (("heading", "majorFont"), ("body", "minorFont")):
                latin = theme.find(f".//a:{tag}/a:latin", NS)
                fonts[key] = latin.get("typeface") if latin is not None else None
        layouts = []
        for i, lay in enumerate(m.slide_layouts):
            phs = []
            for ph in lay.placeholders:
                phs.append({
                    "idx": ph.placeholder_format.idx,
                    "type": str(ph.placeholder_format.type).split(".")[-1].split(" ")[0].lower(),
                    "name": ph.name,
                    "box": _box(ph, sw, sh),
                })
            layouts.append({"index": i, "name": lay.name, "placeholders": phs})
        masters.append({"colors": colors, "fonts": fonts, "layouts": layouts})
    return {
        "source": Path(path).name,
        "slide": {"width_emu": sw, "height_emu": sh, "ratio": round(sw / sh, 4)},
        "masters": masters,
    }
