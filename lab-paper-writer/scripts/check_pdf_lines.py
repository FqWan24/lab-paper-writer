"""Locate possible one-word lines in rendered papers. Review candidates visually."""
import argparse
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def poppler(path):
    raw = subprocess.check_output(
        ["pdftotext", "-bbox-layout", "-enc", "UTF-8", str(path), "-"]
    )
    # Some TeX math fonts yield XML 1.0 control bytes in the word text.
    raw, dropped = re.subn(rb"[\x00-\x08\x0b\x0c\x0e-\x1f]", b" ", raw)
    if dropped:
        print("Ignored invalid control characters in PDF text. Check formulas visually.",
              file=sys.stderr)
    for page in ET.fromstring(raw).iter():
        if page.tag.rsplit("}", 1)[-1] != "page":
            continue
        lines = []
        for line in page.iter():
            if line.tag.rsplit("}", 1)[-1] != "line":
                continue
            box = tuple(float(line.get(k)) for k in ("xMin", "yMin", "xMax", "yMax"))
            text = " ".join(w.text or "" for w in line)
            lines.append((*box, text.strip()))
        yield lines


def mupdf(path):
    import pymupdf

    with pymupdf.open(path) as doc:
        for page in doc:
            lines = []
            for block in page.get_text("dict", flags=0)["blocks"]:
                for line in block.get("lines", []):
                    text = "".join(s["text"] for s in line["spans"])
                    lines.append((*line["bbox"], text.strip()))
            yield lines


def extract(path):
    if shutil.which("pdftotext"):
        try:
            # Finish decoding before handing off any page, to avoid duplicates.
            pages = list(poppler(path))
        except (ET.ParseError, subprocess.CalledProcessError, OSError, ValueError) as exc:
            print(f"pdftotext failed ({exc}). Trying PyMuPDF.", file=sys.stderr)
        else:
            if pages:
                return pages
            print("pdftotext returned no pages. Trying PyMuPDF.", file=sys.stderr)
    return mupdf(path)


# Attached punctuation or a citation should not hide a lone word.
WORD = re.compile(r"[^\W\d_]+(?:[-'’‐‑][^\W\d_]+)*", re.UNICODE)


def candidates(lines):
    prose = [row for row in lines if len(WORD.findall(row[4])) >= 3]
    for x, y, right, bottom, text in sorted(lines, key=lambda row: (row[1], row[0])):
        words = WORD.findall(text)
        if len(words) != 1 or not re.search(r"[a-zA-Z]", words[0]):
            continue
        if len(words[0]) == 1 or re.search(r"[∑=+×÷−≤≥]", text):
            continue
        h = max(1, bottom - y)
        # A table cell or a word extracted as a separate run can still
        # share its baseline with text in this column.
        if any(abs(top-y) < 0.35*h and other.strip()
               and (0 <= left-right < 5*h or 0 <= x-end < 5*h)
               for left, top, end, _, other in lines):
            continue
        # The preceding line must be in the same column, allowing an indent.
        above = [row for row in prose if 0.55*h < y-row[1] < 2.1*h
                 and abs(x-row[0]) <= 2*h and row[2] > x+4*h]
        prev = max(above, key=lambda row: row[1], default=None)
        # At a page or column break the previous line may be unavailable.
        if prev is None and not re.search(r"""[.!?][\])'’”"]*$""", text):
            continue
        context = prev[4][-72:] if prev else "(check preceding column or page)"
        yield x, y, text, context


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    args = parser.parse_args()
    path = args.pdf.resolve()
    if not path.is_file():
        parser.error("PDF file not found")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="backslashreplace")
    total = 0
    try:
        for n, lines in enumerate(extract(path), start=1):
            if not any(t.strip() for *_, t in lines):
                print(f"p.{n}  No extractable text. Inspect this page visually.")
                continue
            for x, y, text, context in candidates(lines):
                print(f"p.{n}  x={x:.0f} y={y:.0f}  {text}  |  {context}")
                total += 1
    except ImportError:
        parser.error("Use Poppler pdftotext or PyMuPDF, or inspect the rendered PDF directly.")
    except (ET.ParseError, subprocess.CalledProcessError, OSError, RuntimeError, ValueError) as exc:
        parser.error(f"Extraction failed. Inspect the rendered PDF directly. {exc}")
    print(f"{total} candidate(s). Verify the rendered pages, including column breaks and captions.")


if __name__ == "__main__":
    main()
