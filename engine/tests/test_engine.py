from pptx import Presentation
from pptx.oxml.ns import qn
import pytest

from intent_engine.helpers import NO_STYLE_TABLE
from intent_engine.readback import idea_coverage, read_deck
from intent_engine.render import render, tools_available
from intent_engine.template import read_template
from tests.sample_deck import build


@pytest.fixture()
def deck(tmp_path):
    p = tmp_path / "sample.pptx"
    build(p)
    return p


def _shape(prs, name):
    return next(s for s in prs.slides[0].shapes if s.name == name)


def test_bullets_are_real_and_level2_differs(deck):
    prs = Presentation(str(deck))
    paras = _shape(prs, "bullets").text_frame.paragraphs
    chars = [p._p.pPr.find(qn("a:buChar")).get("char") for p in paras]
    assert chars == ["•", "◦", "•"]
    sizes = [p.runs[0].font.size for p in paras]
    assert sizes[1] < sizes[0]


def test_table_has_no_theme_style_and_keeps_merges(deck):
    prs = Presentation(str(deck))
    gf = _shape(prs, "share-table")
    tblPr = gf.table._tbl.tblPr
    assert tblPr.find(qn("a:tableStyleId")).text == NO_STYLE_TABLE
    assert tblPr.get("bandRow") == "0"
    assert gf.table.cell(1, 3).is_merge_origin
    assert gf.table.cell(3, 0).span_width == 4


def test_box_has_no_shadow_and_explicit_align(deck):
    prs = Presentation(str(deck))
    box = _shape(prs, "chart-title")
    assert box.shadow.inherit is False
    assert box.text_frame.paragraphs[0].alignment is not None


def test_readback_sources_notes_and_coverage(deck):
    data = read_deck(deck)
    s = data["slides"][0]
    by_name = {e["name"]: e for e in s["elements"]}
    assert by_name["title"]["sources"] == ["I-001"]
    assert by_name["title"]["text"] == "Thị trường đồ thể thao Việt Nam"
    assert by_name["share-table"]["kind"] == "table"
    assert by_name["share-table"]["cells"][1][0] == "Hãng A"
    assert by_name["bar-0"]["sources"] == []
    assert s["notes_ideas"] == ["I-005"]
    assert idea_coverage(data) == {k: [1] for k in ["I-001", "I-002", "I-003", "I-004", "I-005"]}


def test_template_tokens(deck):
    t = read_template(deck)
    m = t["masters"][0]
    assert t["slide"]["ratio"] == pytest.approx(16 / 9, rel=1e-3)
    assert m["fonts"]["heading"] and m["fonts"]["body"]
    assert m["colors"]["accent1"] and len(m["colors"]) == 12
    assert any(l["name"] == "Title and Content" for l in m["layouts"])
    title = next(l for l in m["layouts"] if l["name"] == "Title Slide")
    assert all(0 <= ph["box"]["x"] <= 1 for ph in title["placeholders"])


@pytest.mark.skipif(not tools_available(), reason="cần LibreOffice và pdftoppm")
def test_render_png(deck, tmp_path):
    pngs = render(deck, tmp_path / "png", dpi=40)
    assert len(pngs) == 1 and pngs[0].stat().st_size > 0


def test_line_and_box_have_effect_ref_zero(deck):
    prs = Presentation(str(deck))
    for name in ("axis", "bar-0", "chart-title"):
        ref = _shape(prs, name)._element.find(qn("p:style") + "/" + qn("a:effectRef"))
        assert ref is None or ref.get("idx") == "0"
    kinds = {e["name"]: e["kind"] for e in read_deck(deck)["slides"][0]["elements"]}
    assert kinds["axis"] == "line"


def test_sources_over_canva_alt_text_limit_raises():
    from pptx.util import Inches
    from intent_engine.helpers import add_text
    prs = Presentation()
    s = prs.slides.add_slide(prs.slide_layouts[6])
    with pytest.raises(ValueError):
        add_text(s, Inches(1), Inches(1), Inches(2), Inches(1), "x", sources=[f"I-{i:03d}" for i in range(40)])
