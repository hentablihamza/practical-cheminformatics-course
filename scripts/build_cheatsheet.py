"""Render docs/rdkit_cheatsheet.md to a one-page A4 PDF.

Usage: python scripts/build_cheatsheet.py
Needs reportlab (pip install reportlab).
"""
from pathlib import Path
import re

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "docs" / "rdkit_cheatsheet.md"
TARGET = ROOT / "docs" / "rdkit_cheatsheet.pdf"

PAGE_W, PAGE_H = A4
MARGIN = 12 * mm
GUTTER = 7 * mm
COL_W = (PAGE_W - 2 * MARGIN - GUTTER) / 2


def parse(text):
    """Markdown to [(section title, [(code, description)])]."""
    sections, current = [], None
    for line in text.splitlines():
        if line.startswith("## "):
            current = (line[3:].strip(), [])
            sections.append(current)
        elif line.startswith("- ") and current is not None:
            body = line[2:]
            code, _, note = body.partition("|")
            current[1].append((code.strip().strip("`"), note.strip()))
    return sections


def wrap(c, text, font, size, width):
    words, lines, line = text.split(), [], ""
    for w in words:
        trial = f"{line} {w}".strip()
        if c.stringWidth(trial, font, size) <= width:
            line = trial
        else:
            lines.append(line)
            line = w
    if line:
        lines.append(line)
    return lines


def draw(sections, title, subtitle):
    c = canvas.Canvas(str(TARGET), pagesize=A4)
    c.setTitle("RDKit cheat sheet")
    c.setFont("Helvetica-Bold", 15)
    c.drawString(MARGIN, PAGE_H - MARGIN - 4, title)
    c.setFont("Helvetica", 7.4)
    c.drawString(MARGIN, PAGE_H - MARGIN - 15, subtitle)
    c.setLineWidth(0.6)
    c.line(MARGIN, PAGE_H - MARGIN - 20, PAGE_W - MARGIN, PAGE_H - MARGIN - 20)

    top = PAGE_H - MARGIN - 29
    bottom = MARGIN + 6
    col, y = 0, top
    x = MARGIN

    for name, entries in sections:
        needed = 11 + 9 * len(entries)
        if y - needed < bottom and col == 0:
            col, x, y = 1, MARGIN + COL_W + GUTTER, top
        c.setFont("Helvetica-Bold", 8.6)
        c.setFillGray(0.12)
        c.drawString(x, y, name.upper())
        y -= 9.5
        c.setFillGray(0)
        for code, note in entries:
            if not note and len(code) > 55:          # a habit, not an API call
                c.setFont("Helvetica", 6.6)
                for pl in wrap(c, code, "Helvetica", 6.6, COL_W):
                    c.drawString(x, y, pl)
                    y -= 7.4
                y -= 1.4
                continue
            c.setFont("Courier-Bold", 6.7)
            code_lines = wrap(c, code, "Courier-Bold", 6.7, COL_W)
            for cl in code_lines:
                c.drawString(x, y, cl)
                y -= 7.4
            if note:
                c.setFont("Helvetica-Oblique", 6.5)
                c.setFillGray(0.35)
                for nl in wrap(c, note, "Helvetica-Oblique", 6.5, COL_W - 6):
                    c.drawString(x + 6, y, nl)
                    y -= 7.2
                c.setFillGray(0)
            y -= 1.4
            if y < bottom and col == 0:
                col, x, y = 1, MARGIN + COL_W + GUTTER, top
        y -= 3.5

    c.setFont("Helvetica", 6.3)
    c.setFillGray(0.4)
    c.drawString(MARGIN, MARGIN - 4,
                 "Practical Cheminformatics Course - github.com/hentablihamza/practical-cheminformatics-course")
    c.showPage()
    c.save()


if __name__ == "__main__":
    md = SOURCE.read_text()
    sections = parse(md)
    header = re.search(r"Imports assumed: (.+)", md).group(1).replace("`", "")
    draw(sections, "RDKit cheat sheet",
         "Hamza Hentabli - Practical Cheminformatics Course. Imports assumed: " + header)
    n = sum(len(e) for _, e in sections)
    print(f"wrote {TARGET} ({len(sections)} sections, {n} entries)")
