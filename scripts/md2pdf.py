#!/usr/bin/env python3
"""Render a simple Markdown file (like docs/INSTALL.md) to a clean A4 PDF.

Supports: # / ## / ### headings, paragraphs, - bullets, 1. numbered lists,
> blockquotes (rendered as a highlighted box), ``` code blocks, simple pipe
tables, **bold**, *italic*, `code` and [links](url). Needs reportlab
(pip install reportlab). Uses DejaVu Sans when available for full Unicode.

Usage: python3 scripts/md2pdf.py docs/INSTALL.md "dist/How to Install Your Mind-Mate.pdf"
"""
import re
import sys
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (ListFlowable, ListItem, Paragraph, Preformatted,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

INK = colors.HexColor("#1d2b2a")
ACCENT = colors.HexColor("#2f6f5e")
SOFT = colors.HexColor("#eef4f1")
RULE = colors.HexColor("#c9d8d2")

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu", "/Library/Fonts",
             str(Path.home() / "Library/Fonts"), "C:/Windows/Fonts"]


def register_fonts():
    for d in FONT_DIRS:
        base = Path(d)
        files = {k: base / v for k, v in {
            "Body": "DejaVuSans.ttf", "Body-Bold": "DejaVuSans-Bold.ttf",
            "Body-Italic": "DejaVuSans-Oblique.ttf", "Body-BoldItalic": "DejaVuSans-BoldOblique.ttf",
            "Mono": "DejaVuSansMono.ttf"}.items()}
        if all(p.exists() for p in files.values()):
            for name, path in files.items():
                pdfmetrics.registerFont(TTFont(name, str(path)))
            pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold",
                                          italic="Body-Italic", boldItalic="Body-BoldItalic")
            return "Body", "Body-Bold", "Mono", True
    return "Helvetica", "Helvetica-Bold", "Courier", False


BODY, BOLD, MONO, UNICODE = register_fonts()


def safe(text):
    if UNICODE:
        return text
    for a, b in {"→": "->", "←": "<-", "✓": "v", "…": "...", "≥": ">=", "≤": "<="}.items():
        text = text.replace(a, b)
    return text


def inline(text):
    text = safe(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    codes = []

    def keep_code(m):
        codes.append(m.group(1))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<link href="\2" color="#2f6f5e"><u>\1</u></link>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<i>\1</i>", text)
    text = re.sub(r"(?<![\w_])_(?!\s)(.+?)(?<!\s)_(?![\w_])", r"<i>\1</i>", text)
    return re.sub(r"\x00(\d+)\x00",
                  lambda m: f'<font face="{MONO}" size="9" color="#24534a">{codes[int(m.group(1))]}</font>', text)


S = {
    "title": ParagraphStyle("title", fontName=BOLD, fontSize=24, leading=29, textColor=INK, spaceAfter=4),
    "subtitle": ParagraphStyle("subtitle", fontName=BODY, fontSize=11, leading=15, textColor=ACCENT, spaceAfter=14),
    "h2": ParagraphStyle("h2", fontName=BOLD, fontSize=15, leading=19, textColor=ACCENT, spaceBefore=16, spaceAfter=6,
                         keepWithNext=1),
    "h3": ParagraphStyle("h3", fontName=BOLD, fontSize=12, leading=16, textColor=INK, spaceBefore=10, spaceAfter=4,
                         keepWithNext=1),
    "p": ParagraphStyle("p", fontName=BODY, fontSize=10.5, leading=15.5, textColor=INK, spaceAfter=7, alignment=TA_LEFT),
    "li": ParagraphStyle("li", fontName=BODY, fontSize=10.5, leading=15, textColor=INK),
    "quote": ParagraphStyle("quote", fontName=BODY, fontSize=10.5, leading=15.5, textColor=INK),
    "code": ParagraphStyle("code", fontName=MONO, fontSize=8.8, leading=12, textColor=INK),
    "cell": ParagraphStyle("cell", fontName=BODY, fontSize=9.5, leading=13, textColor=INK),
    "cellh": ParagraphStyle("cellh", fontName=BOLD, fontSize=9.5, leading=13, textColor=INK),
}


def boxed(flowables, bg=SOFT):
    t = Table([[flowables]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg), ("LINEBEFORE", (0, 0), (0, -1), 3, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    return t


def parse(md):
    lines = md.splitlines()
    story, i, first_h1 = [], 0, True
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip() == "---":
            i += 1
            continue
        if line.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(safe(lines[i]))
                i += 1
            i += 1
            story.append(boxed([Preformatted("\n".join(block), S["code"])], colors.HexColor("#f5f7f6")))
            story.append(Spacer(1, 8))
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            level, text = len(m.group(1)), m.group(2)
            if level == 1:
                story.append(Paragraph(inline(text), S["title"] if first_h1 else S["h2"]))
                first_h1 = False
            else:
                story.append(Paragraph(inline(text), S["h2"] if level == 2 else S["h3"]))
            i += 1
            continue
        if line.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].strip())
                i += 1
            paras = [p for p in "\n".join(block).split("\n\n") if p.strip()]
            story.append(boxed([Paragraph(inline(p.replace("\n", " ")), S["quote"]) for p in paras]))
            story.append(Spacer(1, 8))
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            data = [[Paragraph(inline(c), S["cellh"] if r == 0 else S["cell"]) for c in row]
                    for r, row in enumerate(rows)]
            longest = [max(len(r[c]) if c < len(r) else 0 for r in rows) for c in range(len(rows[0]))]
            shares = [min(max(n / (sum(longest) or 1), 0.18), 0.62) for n in longest]
            t = Table(data, colWidths=[170 * mm * x / sum(shares) for x in shares], repeatRows=1)
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), SOFT), ("GRID", (0, 0), (-1, -1), 0.5, RULE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
            story += [t, Spacer(1, 8)]
            continue
        lm = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", line)
        if lm:
            ordered = lm.group(2)[0].isdigit()
            first_number = lm.group(2).rstrip(".") if ordered else None
            items = []
            while i < len(lines):
                mm_ = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if not mm_:
                    if lines[i].startswith("   ") and items:
                        items[-1] += " " + lines[i].strip()
                        i += 1
                        continue
                    break
                items.append(mm_.group(3))
                i += 1
            lf = ListFlowable(
                [ListItem(Paragraph(inline(t), S["li"]), leftIndent=14) for t in items],
                bulletType="1" if ordered else "bullet", start=first_number,
                bulletFontName=BODY, bulletFontSize=9 if not ordered else 10, bulletColor=ACCENT,
                leftIndent=14, spaceBefore=2, spaceAfter=8)
            story.append(lf)
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|>|```|\||\s*([-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        text = " ".join(para)
        if first_h1 is False and len(story) == 1 and text.startswith("*") and text.endswith("*"):
            story.append(Paragraph(inline(text.strip("*")), S["subtitle"]))
        else:
            story.append(Paragraph(inline(text), S["p"]))
    return story


def footer(canvas, doc, label):
    canvas.saveState()
    canvas.setStrokeColor(RULE)
    canvas.line(20 * mm, 15 * mm, 190 * mm, 15 * mm)
    canvas.setFont(BODY, 8)
    canvas.setFillColor(colors.HexColor("#5b6b68"))
    canvas.drawString(20 * mm, 10 * mm, safe(label))
    canvas.drawRightString(190 * mm, 10 * mm, str(doc.page))
    canvas.restoreState()


def render(src, dst, label="Mind-Mate · install guide"):
    md = Path(src).read_text(encoding="utf-8")
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    Path(dst).parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(dst), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm,
                            topMargin=20 * mm, bottomMargin=22 * mm, title="How to Install Your Mind-Mate",
                            author="NEXT community")
    doc.build(parse(md), onFirstPage=lambda c, d: footer(c, d, label),
              onLaterPages=lambda c, d: footer(c, d, label))
    return dst


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    print(render(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "Mind-Mate · install guide"))
