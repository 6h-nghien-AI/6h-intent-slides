"""Đọc ngược deck .pptx đã sinh, phục vụ đối chiếu ngược lớp 1 (phủ) và 2 (dữ kiện).

Mỗi phần tử: id, tên, loại, chữ (bảng thì theo ô), ``sources`` (mã ý trong alt text),
vị trí theo tỉ lệ. Mỗi slide: notes và các mã ``[IDEA:...]`` tìm thấy trong notes.
"""
from __future__ import annotations

import re
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

from .helpers import get_sources

IDEA_TAG = re.compile(r"\[IDEA:([^\]]+)\]")


def _kind(shape) -> str:
    if getattr(shape, "has_table", False):
        return "table"
    if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
        return "group"
    if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
        return "picture"
    if shape.is_placeholder:
        return "placeholder"
    if shape.shape_type == MSO_SHAPE_TYPE.TEXT_BOX:
        return "text"
    if shape.element.tag.endswith("}cxnSp"):
        return "line"
    return "shape"


def _element(shape, sw: int, sh: int) -> dict:
    el = {
        "id": shape.shape_id,
        "name": shape.name,
        "kind": _kind(shape),
        "sources": get_sources(shape),
        "box": None,
        "text": "",
    }
    if None not in (shape.left, shape.top, shape.width, shape.height):
        el["box"] = {"x": round(shape.left / sw, 4), "y": round(shape.top / sh, 4),
                     "w": round(shape.width / sw, 4), "h": round(shape.height / sh, 4)}
    if el["kind"] == "table":
        cells = [[c.text for c in row.cells] for row in shape.table.rows]
        el["cells"] = cells
        el["text"] = "\n".join(" | ".join(r) for r in cells)
    elif el["kind"] == "group":
        el["children"] = [_element(s, sw, sh) for s in shape.shapes]
    elif shape.has_text_frame:
        el["text"] = shape.text_frame.text
    return el


def read_deck(path: str | Path) -> dict:
    prs = Presentation(str(path))
    sw, sh = prs.slide_width, prs.slide_height
    slides = []
    for n, slide in enumerate(prs.slides, start=1):
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        tags = []
        for m in IDEA_TAG.finditer(notes):
            tags += [t.strip() for t in m.group(1).split(",") if t.strip()]
        slides.append({
            "number": n,
            "layout": slide.slide_layout.name,
            "elements": [_element(s, sw, sh) for s in slide.shapes],
            "notes": notes,
            "notes_ideas": tags,
        })
    return {"source": Path(path).name, "slides": slides}


def idea_coverage(deck: dict) -> dict[str, list[int]]:
    """Mã ý → danh sách số slide có mặt (trên phần tử hoặc trong notes). Dùng cho lớp 1."""
    cov: dict[str, set[int]] = {}

    def walk(els, n):
        for e in els:
            for s in e["sources"]:
                cov.setdefault(s, set()).add(n)
            walk(e.get("children", []), n)

    for s in deck["slides"]:
        walk(s["elements"], s["number"])
        for t in s["notes_ideas"]:
            cov.setdefault(t, set()).add(s["number"])
    return {k: sorted(v) for k, v in sorted(cov.items())}
