"""Kiểm bộ ca kiểm thử trong examples/ (đối chiếu ngược, docs/design/content-fidelity.md).

Hai việc:
1. Đáp án nhất quán: bảng ý đúng format, dữ kiện chép nguyên từ report, deck và findings trỏ đúng mã.
2. Chạy bản máy móc của lớp 1 (phủ), lớp 2 (số + đơn vị) và lớp 4 (ô trùng, gom dữ kiện) rồi so với đáp án:
   mọi lỗi máy bắt được phải có trong đáp án (hoặc trong danh sách bẫy `must_not_flag`), và mọi lỗi
   loại máy bắt được trong đáp án phải bắt ra thật. Lớp 3, 5 và lỗi tên riêng cần AI, script chỉ kiểm format.

Chạy: python evals/check_cases.py [examples/] [--dup-threshold 0.8]
"""
from __future__ import annotations

import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXEMPT_ROLES = {"deck-title", "section-title", "nav", "page-number"}
IDEA_TAG = re.compile(r"\[IDEA:([^\]]+)\]")
NUM = re.compile(r"(?<![\w])\d+(?:[.,]\d+)*")
DUP_THRESHOLD = 0.8  # mặc định; đổi bằng --dup-threshold, hiệu chỉnh lại sau M2
SEVERITY = {
    "missing-a-idea": "block", "a-idea-in-notes-only": "block", "missing-b-in-notes": "warn",
    "unsourced-content": "block", "unknown-source-id": "block",
    "number-mismatch": "block", "number-not-in-source": "block", "unit-mismatch": "block",
    "name-mismatch": "block", "citation-mismatch": "block",
    "meaning-changed": "block", "added-content": "block",
    "clause-dropped": "warn", "overstated": "warn", "understated": "warn",
    "duplicate-elements": "warn", "term-drift": "warn", "not-recoverable": "warn",
    "report-contradiction": "report", "report-same-value-two-names": "report",
}
LAYER = {
    **{k: 1 for k in ("missing-a-idea", "a-idea-in-notes-only", "missing-b-in-notes",
                      "unsourced-content", "unknown-source-id")},
    **{k: 2 for k in ("number-mismatch", "number-not-in-source", "unit-mismatch",
                      "name-mismatch", "citation-mismatch")},
    **{k: 3 for k in ("meaning-changed", "added-content", "clause-dropped", "overstated", "understated")},
    **{k: 4 for k in ("duplicate-elements", "term-drift", "report-contradiction", "report-same-value-two-names")},
    "not-recoverable": 5,
}
NUMBER_KINDS = {"number-mismatch", "number-not-in-source", "citation-mismatch"}


def to_number(token: str) -> float:
    """Chuẩn hoá số kiểu Việt: '.' tách nghìn, ',' thập phân."""
    return float(token.replace(".", "").replace(",", "."))


def walk(elements):
    for e in elements:
        yield e
        yield from walk(e.get("children", []))


class Case:
    def __init__(self, path: Path, dup_threshold: float = DUP_THRESHOLD):
        self.path = path
        self.dup_threshold = dup_threshold
        self.name = path.name
        self.errors: list[str] = []
        self.report = (path / "report.md").read_text(encoding="utf-8")
        self.ledger = self._json("ledger.json")
        self.deck = self._json("deck.json")
        self.findings = self._json("findings.json")
        if not (path / "notes.md").exists():
            self.err("thiếu notes.md")
        self.ideas = {i["id"]: i for i in self.ledger["ideas"]}
        self.elements = {}
        for s in self.deck["slides"]:
            for e in walk(s["elements"]):
                if e["id"] in self.elements:
                    self.err(f"mã phần tử trùng: {e['id']}")
                self.elements[e["id"]] = (s["number"], e)

    def _json(self, name):
        return json.loads((self.path / name).read_text(encoding="utf-8"))

    def err(self, msg):
        self.errors.append(msg)

    # ---------- 1. đáp án nhất quán ----------
    def check_ledger(self):
        try:
            import jsonschema
            schema = json.loads((ROOT / "evals/schemas/idea-ledger.schema.json").read_text(encoding="utf-8"))
            for e in jsonschema.Draft202012Validator(schema).iter_errors(self.ledger):
                self.err(f"ledger sai schema: {e.message} tại {list(e.path)}")
        except ImportError:
            pass
        if len(self.ideas) != len(self.ledger["ideas"]):
            self.err("ledger có mã ý trùng")
        for i in self.ledger["ideas"]:
            for r in i.get("relates_to", []):
                if r["id"] not in self.ideas:
                    self.err(f"{i['id']} relates_to mã không có: {r['id']}")
            if "derived" in i:
                d = i["derived"]
                if not d["approved"]:
                    self.err(f"{i['id']}: số tự tính chưa được duyệt")
                for f in d["from"]:
                    if f not in self.ideas:
                        self.err(f"{i['id']} derived.from mã không có: {f}")
            for f in i["facts"]:
                if "derived" not in i and f["raw"] not in self.report:
                    self.err(f"{i['id']}: dữ kiện không chép nguyên từ report: {f['raw']!r}")
                if f["kind"] == "number":
                    m = NUM.search(f["raw"])
                    if not m or to_number(m.group()) != f["value"]:
                        self.err(f"{i['id']}: value {f.get('value')} không khớp raw {f['raw']!r}")
                    if "unit" in f and f["unit"] not in f["raw"]:
                        self.err(f"{i['id']}: unit {f['unit']!r} không có trong raw {f['raw']!r}")

    def check_deck_format(self):
        for s in self.deck["slides"]:
            tags = []
            for m in IDEA_TAG.finditer(s.get("notes", "")):
                tags += [t.strip() for t in m.group(1).split(",") if t.strip()]
            if tags != s.get("notes_ideas", []):
                self.err(f"slide {s['number']}: notes_ideas {s.get('notes_ideas')} khác mã trong notes {tags}")
            for e in walk(s["elements"]):
                if e.get("role", "content") not in EXEMPT_ROLES | {"content", "citation"}:
                    self.err(f"{e['id']}: role lạ {e.get('role')}")

    def check_findings_format(self):
        ids = set()
        for f in self.findings["expected_findings"]:
            ids.add(f["id"])
            k = f["kind"]
            if k not in SEVERITY:
                self.err(f"{f['id']}: kind lạ {k}")
                continue
            if f["severity"] != SEVERITY[k]:
                self.err(f"{f['id']}: severity {f['severity']} khác bảng mức ({SEVERITY[k]})")
            if f["layer"] != LAYER[k]:
                self.err(f"{f['id']}: layer {f['layer']} khác bảng mức ({LAYER[k]})")
            for i in f.get("ideas", []):
                if i not in self.ideas and k != "unknown-source-id":
                    self.err(f"{f['id']}: mã ý không có trong ledger: {i}")
            for e in f.get("elements", []):
                if e not in self.elements:
                    self.err(f"{f['id']}: phần tử không có trong deck: {e}")
            if not f.get("planted") or not f.get("expected_output"):
                self.err(f"{f['id']}: thiếu planted / expected_output")
        for t in self.findings.get("must_not_flag", []):
            if t["id"] in ids:
                self.err(f"mã trùng giữa findings và must_not_flag: {t['id']}")

    # ---------- 2. bản máy móc lớp 1, 2, 4 ----------
    def mechanical(self) -> list[dict]:
        out = []
        on_slide, in_notes = set(), set()
        for s in self.deck["slides"]:
            in_notes |= set(s.get("notes_ideas", []))
            for t in s.get("notes_ideas", []):
                if t not in self.ideas:
                    out.append({"kind": "unknown-source-id", "ideas": [t], "elements": []})
        content = []
        for eid, (n, e) in self.elements.items():
            if e.get("role", "content") in EXEMPT_ROLES:
                continue
            if not e.get("text", "").strip():
                continue
            cite = e.get("role") == "citation"  # không tính phủ ý, không xét trùng (0005)
            if not cite:
                content.append(e)
            src = e.get("sources", [])
            if not src:
                out.append({"kind": "unsourced-content", "ideas": [], "elements": [eid]})
                continue
            for i in src:
                if i not in self.ideas:
                    out.append({"kind": "unknown-source-id", "ideas": [i], "elements": [eid]})
                elif not cite:
                    on_slide.add(i)
            valid = [self.ideas[i] for i in src if i in self.ideas]
            if valid:  # mã sai đã báo ở unknown-source-id, không so số
                out += self._numbers(eid, e, valid)
        for i in self.ledger["ideas"]:
            if i["level"] == "A" and i["id"] not in on_slide:
                kind = "a-idea-in-notes-only" if i["id"] in in_notes else "missing-a-idea"
                out.append({"kind": kind, "ideas": [i["id"]], "elements": []})
            if i["level"] == "B" and i["id"] not in in_notes and i["id"] not in on_slide:
                out.append({"kind": "missing-b-in-notes", "ideas": [i["id"]], "elements": []})
        out += self._duplicates(content)
        out += self._fact_groups()
        return out

    def _numbers(self, eid, e, ideas):
        facts = [f for i in ideas for f in i["facts"] if f["kind"] == "number"]
        text = e["text"]
        out = []
        for m in NUM.finditer(text):
            v = to_number(m.group())
            cands = [f for f in facts if f["value"] == v]
            if not cands:
                out.append({"kind": "number", "elements": [eid], "tokens": [m.group()]})
                continue
            if any("unit" not in f for f in cands):
                continue
            after = text[m.end():].lstrip().casefold()
            if not any(after.startswith(f["unit"].casefold()) for f in cands):
                out.append({"kind": "unit-mismatch", "elements": [eid], "tokens": [m.group()]})
        return out

    def _duplicates(self, content):
        out = []
        body = {e["id"]: e["text"].split(":", 1)[-1].strip().casefold() for e in content}
        ids = list(body)
        for a in range(len(ids)):
            for b in range(a + 1, len(ids)):
                x, y = body[ids[a]], body[ids[b]]
                if min(len(x), len(y)) >= 15 and difflib.SequenceMatcher(None, x, y).ratio() >= self.dup_threshold:
                    out.append({"kind": "duplicate-elements", "elements": sorted([ids[a], ids[b]]), "ideas": []})
        return out

    def _fact_groups(self):
        by_value, by_metric = {}, {}
        for i in self.ledger["ideas"]:
            for f in i["facts"]:
                if f["kind"] == "number" and "metric" in f:
                    by_value.setdefault((f["value"], f.get("unit")), []).append((i["id"], f["metric"]))
                    by_metric.setdefault(f["metric"], []).append((i["id"], f["value"]))
        out = []
        for rows in by_value.values():
            if len({m for _, m in rows}) > 1:
                out.append({"kind": "report-same-value-two-names", "ideas": sorted({i for i, _ in rows}), "elements": []})
        for rows in by_metric.values():
            if len({v for _, v in rows}) > 1:
                out.append({"kind": "report-contradiction", "ideas": sorted({i for i, _ in rows}), "elements": []})
        return out

    def compare(self):
        mech = self.mechanical()
        expected = self.findings["expected_findings"]
        traps = self.findings.get("must_not_flag", [])

        def matches(m, f):
            if m["kind"] == "number":
                if f["kind"] not in NUMBER_KINDS:
                    return False
            elif m["kind"] != f["kind"]:
                return False
            if m.get("tokens"):
                return m["elements"] == f.get("elements", [])[:1] and set(m["tokens"]) <= set(f.get("tokens", []))
            if m["elements"]:
                return set(m["elements"]) <= set(f.get("elements", []))
            return set(m["ideas"]) == set(f.get("ideas", []))

        used = set()
        for m in mech:
            hit = [f for f in expected if matches(m, f)]
            if hit:
                used |= {f["id"] for f in hit}
                continue
            if any(matches(m, t) for t in traps if "kind" in t):
                continue
            self.err(f"máy bắt được lỗi không có trong đáp án: {m}")
        auto = {"missing-a-idea", "a-idea-in-notes-only", "missing-b-in-notes", "unsourced-content",
                "unknown-source-id", "unit-mismatch", "duplicate-elements", "report-same-value-two-names"}
        for f in expected:
            is_auto = f["kind"] in auto or (f["kind"] in NUMBER_KINDS and f.get("tokens"))
            if f["kind"] == "report-contradiction" and f.get("auto"):
                is_auto = True
            if is_auto and f["id"] not in used:
                self.err(f"{f['id']} ({f['kind']}) là loại máy bắt được nhưng bản máy móc không bắt ra")
        return mech


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description="Kiểm bộ ca kiểm thử đối chiếu ngược")
    ap.add_argument("examples", nargs="?", default=str(ROOT / "examples"))
    ap.add_argument("--dup-threshold", type=float, default=DUP_THRESHOLD,
                    help="độ giống (0–1) để coi hai ô là trùng, so phần chữ sau dấu ':' (mặc định %(default)s)")
    args = ap.parse_args(argv[1:])
    base = Path(args.examples)
    cases = sorted(p for p in base.iterdir() if (p / "ledger.json").exists())
    layers_hit: dict[int, list[str]] = {n: [] for n in range(1, 6)}
    clean, failed = [], 0
    print(f"{'Ca':34} {'ý':>3} {'A':>3} {'slide':>5} {'lỗi':>4}  lớp")
    for p in cases:
        c = Case(p, args.dup_threshold)
        c.check_ledger()
        c.check_deck_format()
        c.check_findings_format()
        if not c.errors:
            c.compare()
        exp = c.findings["expected_findings"]
        ls = sorted({f["layer"] for f in exp} | {l for f in exp for l in f.get("also_layers", [])})
        for l in ls:
            layers_hit[l].append(c.name)
        if not exp:
            clean.append(c.name)
        n_a = sum(1 for i in c.ledger["ideas"] if i["level"] == "A")
        print(f"{c.name:34} {len(c.ideas):>3} {n_a:>3} {len(c.deck['slides']):>5} {len(exp):>4}  "
              f"{','.join(map(str, ls)) or 'sạch'}")
        for e in c.errors:
            print(f"    LỖI: {e}")
        failed += bool(c.errors)
    print()
    for l, names in layers_hit.items():
        print(f"Lớp {l}: {len(names)} ca")
        if not names:
            print(f"    LỖI: lớp {l} chưa có ca nào")
            failed += 1
    print(f"Ca sạch: {len(clean)}")
    if not clean:
        failed += 1
    print("OK" if not failed else f"{failed} chỗ hỏng")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
