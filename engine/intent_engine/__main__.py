"""CLI: python -m intent_engine <lệnh> ...

  template <file.pptx> [-o tokens.json]   đọc template ra token JSON
  readback <deck.pptx> [-o deck.json]     đọc ngược deck (chữ, sources, notes, độ phủ mã ý)
  render   <deck.pptx> <thư mục ra>       render PNG từng slide
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .readback import idea_coverage, read_deck
from .render import render
from .template import read_template


def _dump(data: dict, out: str | None) -> None:
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if out:
        Path(out).write_text(text + "\n", encoding="utf-8")
    else:
        sys.stdout.write(text + "\n")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="intent_engine")
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("template")
    t.add_argument("pptx")
    t.add_argument("-o", "--out")
    r = sub.add_parser("readback")
    r.add_argument("pptx")
    r.add_argument("-o", "--out")
    v = sub.add_parser("render")
    v.add_argument("pptx")
    v.add_argument("out_dir")
    v.add_argument("--dpi", type=int, default=80)
    a = ap.parse_args(argv)
    if a.cmd == "template":
        _dump(read_template(a.pptx), a.out)
    elif a.cmd == "readback":
        deck = read_deck(a.pptx)
        deck["coverage"] = idea_coverage(deck)
        _dump(deck, a.out)
    else:
        for p in render(a.pptx, a.out_dir, a.dpi):
            print(p)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
