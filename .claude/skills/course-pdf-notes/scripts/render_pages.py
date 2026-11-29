"""Render PDF pages to PNG so formulas and diagrams can be read from images.

Usage:
  python -I render_pages.py <pdf> <outdir> [--dpi 110]
      -> <outdir>/p01.png, p02.png, ...
  python -I render_pages.py <pdf> <outdir> --zoom 3,7 [--dpi 170]
      -> <outdir>/hi_p03a.png (top half), hi_p03b.png (bottom half), ...
"""
import argparse
import os
import sys
import warnings

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

INSTALL_HINT = (
    "PyMuPDF not found. Install it to a scratch folder outside the vault:\n"
    '  python -m pip install --target "%LOCALAPPDATA%\\course-pdf-notes\\pylib" pymupdf'
)


def load_pymupdf():
    try:
        import pymupdf
        return pymupdf
    except ImportError:
        pass
    for cand in (
        os.environ.get("COURSE_NOTES_PYLIB"),
        os.path.join(os.environ.get("LOCALAPPDATA", ""), "course-pdf-notes", "pylib"),
    ):
        if cand and os.path.isdir(cand):
            sys.path.insert(0, cand)
            try:
                import pymupdf
                return pymupdf
            except ImportError:
                sys.path.remove(cand)
    sys.exit(INSTALL_HINT)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("outdir")
    ap.add_argument("--dpi", type=int)
    ap.add_argument("--zoom", help="comma-separated 1-based page numbers to render as zoomed halves")
    a = ap.parse_args()

    fitz = load_pymupdf()
    os.makedirs(a.outdir, exist_ok=True)
    doc = fitz.open(a.pdf)
    print("pages:", doc.page_count)
    if a.zoom:
        dpi = a.dpi or 170
        for p in a.zoom.split(","):
            n = int(p)
            page = doc[n - 1]
            r = page.rect
            halves = (("a", fitz.Rect(0, 0, r.width, r.height / 2)),
                      ("b", fitz.Rect(0, r.height / 2, r.width, r.height)))
            for tag, clip in halves:
                out = os.path.join(a.outdir, f"hi_p{n:02d}{tag}.png")
                page.get_pixmap(dpi=dpi, clip=clip).save(out)
                print("wrote", out)
    else:
        dpi = a.dpi or 110
        for i, page in enumerate(doc):
            page.get_pixmap(dpi=dpi).save(os.path.join(a.outdir, f"p{i + 1:02d}.png"))
        print("wrote", doc.page_count, "pages to", a.outdir)


if __name__ == "__main__":
    main()
