"""Deck mẫu 1 slide dùng chung cho test: bullet 2 cấp, bảng gộp ô, chart bằng shape, notes.

Nội dung là số liệu tự đặt, không lấy từ report thật.
"""
from __future__ import annotations

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches

from intent_engine.helpers import (Bullet, TextStyle, add_box, add_bullets, add_line, add_table,
                                   add_text,
                                   set_notes)


def build(path) -> None:
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    add_sample_slide(prs)
    prs.save(str(path))


def add_sample_slide(prs) -> None:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_text(s, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7), "Thị trường đồ thể thao Việt Nam",
             TextStyle(size=28, bold=True), sources=["I-001"], name="title")
    add_bullets(s, Inches(0.5), Inches(1.2), Inches(5.8), Inches(1.8), [
        Bullet("Tăng trưởng ổn định giai đoạn 2021–2025"),
        Bullet("Phân khúc giá rẻ chiếm ưu thế", level=1),
        Bullet("Đối thủ chính: Hãng A, Hãng B, Hãng C"),
    ], sources=["I-002", "I-003"], name="bullets")
    add_table(s, Inches(0.5), Inches(3.3), Inches(5.8), Inches(1.6), [
        ["Hãng", "2023", "2024", "Ghi chú"],
        ["Hãng A", "12%", "14%", "Dẫn đầu"],
        ["Hãng B", "9%", "10%", ""],
        ["Tổng hợp từ báo cáo mẫu", "", "", ""],
    ], header_fill="E0E7FF", merges=[(1, 3, 2, 3), (3, 0, 3, 3)], sources=["I-004"], name="share-table")
    base, top = 6.6, 1.5
    add_line(s, Inches(7), Inches(base), Inches(12.5), Inches(base), name="axis")
    for i, v in enumerate([12, 9, 7, 5]):
        h = v / 12 * (base - top - 0.6)
        add_box(s, Inches(7.3 + i * 1.3), Inches(base - h), Inches(0.9), Inches(h),
                fill="F59E0B" if i == 0 else "1D4ED8", name=f"bar-{i}")
        add_text(s, Inches(7.3 + i * 1.3), Inches(base - h - 0.4), Inches(0.9), Inches(0.35), f"{v}%",
                 TextStyle(size=12), align="center", sources=["I-004"], name=f"bar-label-{i}")
    add_box(s, Inches(7.3), Inches(1.2), Inches(4.8), Inches(0.5), shape=MSO_SHAPE.ROUNDED_RECTANGLE,
            fill="E0E7FF", text="Thị phần 2024", style=TextStyle(size=14, bold=True), name="chart-title")
    set_notes(s, "[IDEA:I-005] Ý mức B đọc khi thuyết trình.")
