"""Dựng deck kiểm Canva: K1 bullet thật, K2 alt text mang mã ý, K3 slide mẫu đầy đủ.

Chạy từ engine/:  python checks/build_canva_check.py out/engine_canva_check.pptx
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from pptx import Presentation
from pptx.util import Inches
from intent_engine.helpers import *
from tests.sample_deck import add_sample_slide
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
B = prs.slide_layouts[6]
# 1 bullet
s = prs.slides.add_slide(B)
add_text(s, Inches(.5), Inches(.3), Inches(12), Inches(.7), "K1 · Bullet thật 2 cấp (buChar)", TextStyle(size=28, bold=True), sources=["I-101"], name="k1-title")
add_bullets(s, Inches(.5), Inches(1.3), Inches(6), Inches(4), [
    Bullet("Cấp 1: dấu chấm tròn, cỡ 20"), Bullet("Cấp 2: chấm rỗng, cỡ 17,5", 1),
    Bullet("Cấp 2: dòng thứ hai khá dài để xem khi xuống dòng thì thụt lề treo còn giữ được hay không", 1),
    Bullet("Cấp 1: Việt Nam, ă â ê ô ơ ư đ"), Bullet("Cấp 2: cuối danh sách", 1)],
    TextStyle(size=20), sources=["I-102"], name="k1-bullets")
add_text(s, Inches(7), Inches(1.3), Inches(5.8), Inches(4),
    "Cần xem trên Canva:\n1. Bullet có phải bullet thật của Canva (List) hay chỉ là ký tự gõ tay?\n2. Ký tự • và ◦ còn đúng không?\n3. Cấp 2 còn nhỏ hơn cấp 1 không?\n4. Dòng dài xuống dòng có thụt lề treo không?",
    TextStyle(size=16, color="6B7280"), name="k1-guide")
set_notes(s, "[IDEA:I-103] Kiểm bullet thật.")
# 2 alt text
s = prs.slides.add_slide(B)
add_text(s, Inches(.5), Inches(.3), Inches(12), Inches(.7), "K2 · Alt text mang mã ý (sources)", TextStyle(size=28, bold=True), sources=["I-201"], name="k2-title")
add_text(s, Inches(.5), Inches(1.3), Inches(4), Inches(1), "Textbox, alt text: sources: I-202", sources=["I-202"], name="k2-textbox")
add_box(s, Inches(5), Inches(1.3), Inches(3.5), Inches(1), fill="E0E7FF", text="Shape, alt text: sources: I-203, I-204", sources=["I-203", "I-204"], name="k2-shape")
add_table(s, Inches(.5), Inches(2.8), Inches(8), Inches(1.2), [["Bảng", "alt text"], ["sources: I-205", "trên khung bảng"]], header_fill="E0E7FF", sources=["I-205"], name="k2-table")
add_box(s, Inches(9.2), Inches(1.3), Inches(1), Inches(2.7), fill="1D4ED8", name="k2-bar-no-sources")
add_text(s, Inches(.5), Inches(4.5), Inches(12), Inches(2.5),
    "Cần xem trên Canva: chọn từng phần tử, mở Alternative text (chuột phải > Alternative text, hoặc thanh Accessibility).\nTiêu đề: I-201 · Textbox: I-202 · Shape: I-203, I-204 · Bảng: I-205 · Cột xanh: không có.",
    TextStyle(size=16, color="6B7280"), name="k2-guide")
set_notes(s, "[IDEA:I-206] Kiểm alt text.")
add_sample_slide(prs)
prs.save(sys.argv[1])
