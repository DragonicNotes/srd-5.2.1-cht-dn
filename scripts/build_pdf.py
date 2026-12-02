#!/usr/bin/env python3
"""Build one B5 PDF book from the translated chapters in dnd.srd.5.2-main-tc/.

Page size: ISO B5, 176 x 250 mm (not the JIS B5 182 x 257 mm).

Usage:
  uv run --with weasyprint --with markdown scripts/build_pdf.py \
      [--only FILE.md ...] [OUTPUT.pdf]

Default output: dist/dnd-srd-5.2-zh-TW-B5.pdf. --only builds a subset of the
chapters (LICENSE is added only on a full build). The book is rendered in one
WeasyPrint pass so the table of contents and page numbers stay consistent.
"""
import argparse
import html as htmllib
import re
import sys
import time
from pathlib import Path

import markdown
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "dnd.srd.5.2-main-tc"
CHAPTERS = [
    "playing-the-game.md", "character-creation.md", "classes.md",
    "character-origins.md", "feats.md", "equipment.md", "spells.md",
    "rules-glossary.md", "gameplay-toolbox.md", "magic-items.md",
    "monsters.md", "monsters-A-Z.md", "animals.md",
]
TITLE = "龍與地下城 SRD 5.2 繁體中文版"

COMMENT = re.compile(r"<!--.*?-->", re.S)
H_TAG = re.compile(r"<h([12])>(.*?)</h\1>", re.S)
TAG = re.compile(r"<[^>]+>")
CJK = "　-〿㐀-鿿＀-￯"
SOFT_BREAK = re.compile(rf"(?<=[{CJK}])\n(?=[{CJK}])")

CSS = """
@page {
  size: 176mm 250mm;
  margin: 16mm 14mm 17mm 14mm;
  @top-center { content: string(chapter); font-family: "Noto Sans CJK TC", sans-serif; font-size: 8pt; color: #666; }
  @bottom-center { content: counter(page); font-family: "Noto Sans CJK TC", sans-serif; font-size: 8pt; color: #666; }
}
@page cover { @top-center { content: none; } @bottom-center { content: none; } }
html { font-family: "Noto Serif CJK TC", "Noto Sans CJK TC", serif; font-size: 9.5pt; line-height: 1.6; }
body { margin: 0; text-align: justify; }
h1, h2, h3, h4, h5, th, strong { font-family: "Noto Sans CJK TC", sans-serif; }
section.cover { page: cover; break-after: page; text-align: center; padding-top: 70mm; }
section.cover h1 { font-size: 26pt; border: none; string-set: chapter ""; margin: 0 0 10mm; text-align: center; }
section.cover p { font-size: 11pt; color: #555; text-align: center; }
section.toc { break-after: page; }
section.toc h1 { string-set: chapter "目錄"; font-size: 17pt; margin: 0 0 6mm; }
section.toc ul { list-style: none; padding: 0; margin: 0; }
section.toc li { margin: 0; line-height: 1.5; }
section.toc li.l1 { font-family: "Noto Sans CJK TC", sans-serif; font-weight: 700; margin-top: 3mm; font-size: 10.5pt; }
section.toc li.l2 { padding-left: 5mm; font-size: 8.5pt; }
section.toc a { color: inherit; text-decoration: none; }
section.toc a::after { content: leader('.') target-counter(attr(href), page); font-weight: normal; }
section.chapter { break-before: page; }
section.chapter > h1 { string-set: chapter content(); }
h1 { font-size: 17pt; line-height: 1.3; margin: 0 0 7mm; padding-bottom: 2mm; border-bottom: 1.2pt solid #7a1f1f; text-align: left; break-after: avoid; }
h2 { font-size: 13pt; margin: 6mm 0 2mm; color: #7a1f1f; break-after: avoid; text-align: left; }
h3 { font-size: 11pt; margin: 4.5mm 0 1.5mm; break-after: avoid; text-align: left; }
h4 { font-size: 10pt; margin: 3.5mm 0 1.2mm; break-after: avoid; text-align: left; }
h5, h6 { font-size: 9.5pt; margin: 3mm 0 1mm; break-after: avoid; text-align: left; }
p { margin: 0 0 2.2mm; orphans: 2; widows: 2; }
ul, ol { margin: 0 0 2.2mm; padding-left: 5mm; }
li { margin-bottom: 1mm; }
hr { border: none; border-top: 0.5pt solid #999; margin: 2.5mm 0; }
blockquote { margin: 3mm 0; padding: 2mm 3mm; background: #f4f1ea; border-left: 2pt solid #7a1f1f; font-size: 8.8pt; }
blockquote p:last-child { margin-bottom: 0; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 8pt; line-height: 1.4; text-align: left; }
thead { display: table-header-group; }
th { background: #7a1f1f; color: #fff; font-weight: 700; padding: 1mm 1.2mm; }
td { padding: 0.9mm 1.2mm; border-bottom: 0.4pt solid #bbb; vertical-align: top; overflow-wrap: anywhere; }
tr { break-inside: avoid; }
table.c6 { font-size: 7.4pt; }
table.c8 { font-size: 6.6pt; }
table.c8 th, table.c8 td { padding: 0.8mm 0.7mm; }
table.c12 { table-layout: fixed; font-size: 7.6pt; text-align: center; }
table.c12 th, table.c12 td { padding: 0.7mm 0.4mm; }
table.c12 td { overflow-wrap: normal; }
table.c12 td:nth-child(4n+1) { text-align: left; }
section.license pre { white-space: pre-wrap; font-family: "Noto Sans CJK TC", sans-serif; font-size: 8.5pt; line-height: 1.5; text-align: left; }
"""


def render(text: str) -> str:
    text = text.lstrip("﻿")
    text = COMMENT.sub("", text)
    out = markdown.markdown(text, extensions=["tables", "sane_lists"])
    out = COMMENT.sub("", out)
    out = SOFT_BREAK.sub("", out)

    def classify(m: re.Match) -> str:
        table = m.group(0)
        first = table[: table.index("</tr>")]
        cols = first.count("<th") + first.count("<td")
        cls = "c12" if cols >= 11 else "c8" if cols >= 8 else "c6" if cols >= 6 else ""
        return table.replace("<table>", f'<table class="{cls}">', 1) if cls else table

    return re.sub(r"<table>.*?</table>", classify, out, flags=re.S)


def build_html(files: list[str], full: bool) -> str:
    toc: list[tuple[int, str, str]] = []
    counter = 0

    def number(m: re.Match) -> str:
        nonlocal counter
        counter += 1
        ident = f"h{counter}"
        toc.append((int(m.group(1)), ident, htmllib.unescape(TAG.sub("", m.group(2))).strip()))
        return f'<h{m.group(1)} id="{ident}">{m.group(2)}</h{m.group(1)}>'

    sections = []
    for name in files:
        body = H_TAG.sub(number, render((SRC / name).read_text(encoding="utf-8")))
        sections.append(f'<section class="chapter">\n{body}\n</section>')
    if full:
        license_text = (SRC / "LICENSE").read_text(encoding="utf-8").lstrip("﻿")
        counter += 1
        toc.append((1, f"h{counter}", "授權條款（LICENSE）"))
        sections.append(
            f'<section class="chapter license"><h1 id="h{counter}">授權條款（LICENSE）</h1>'
            f"<pre>{htmllib.escape(license_text)}</pre></section>"
        )
    items = "\n".join(
        f'<li class="l{lvl}"><a href="#{i}">{htmllib.escape(t)}</a></li>' for lvl, i, t in toc
    )
    cover = (
        f'<section class="cover"><h1>{TITLE}</h1><p>System Reference Document 5.2.1</p>'
        "<p>CC BY 4.0 授權翻譯</p></section>"
    )
    toc_html = f'<section class="toc"><h1>目錄</h1><ul>{items}</ul></section>'
    return (
        '<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8">'
        f"<title>{TITLE}</title><style>{CSS}</style></head><body>{cover}{toc_html}"
        + "\n".join(sections)
        + "</body></html>"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", nargs="+", metavar="FILE.md", help="build only these chapters")
    ap.add_argument("output", nargs="?", type=Path, default=ROOT / "dist" / "dnd-srd-5.2-zh-TW-B5.pdf")
    args = ap.parse_args()
    if args.only and args.only[-1].endswith(".pdf"):  # `--only a.md OUT.pdf`
        args.output = Path(args.only.pop())
        if not args.only:
            ap.error("--only needs at least one chapter")
    files = CHAPTERS
    if args.only:
        unknown = [f for f in args.only if f not in CHAPTERS]
        if unknown:
            print(f"FAIL: unknown chapter(s): {', '.join(unknown)}", file=sys.stderr)
            return 2
        files = [f for f in CHAPTERS if f in args.only]
    missing = [f for f in files + (["LICENSE"] if not args.only else []) if not (SRC / f).is_file()]
    if missing:
        print(f"FAIL: missing input file(s): {', '.join(missing)}", file=sys.stderr)
        return 1
    start = time.monotonic()
    document = build_html(files, full=not args.only)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pdf = HTML(string=document, base_url=str(ROOT)).render()
    pdf.write_pdf(args.output)
    print(f"wrote {args.output}: {len(pdf.pages)} pages, {time.monotonic() - start:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
