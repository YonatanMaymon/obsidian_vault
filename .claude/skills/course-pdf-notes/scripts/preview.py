"""Render a quick PNG preview of an .excalidraw.md file to check layout and overlaps.

Usage: python -I preview.py <drawing.excalidraw.md> <out.png>

This is an approximation: shapes are drawn clean (not sketchy) and hachure fills are
shown as light solid fills. It is only meant to spot overlapping labels and bad spacing.
"""
import html
import json
import math
import os
import re
import sys
import warnings

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")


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
    sys.exit('PyMuPDF not found. Install it outside the vault:\n'
             '  python -m pip install --target "%LOCALAPPDATA%\\course-pdf-notes\\pylib" pymupdf')


def bbox(e):
    if e["type"] in ("line", "arrow"):
        xs = [e["x"] + p[0] for p in e["points"]]
        ys = [e["y"] + p[1] for p in e["points"]]
        return min(xs), min(ys), max(xs), max(ys)
    return e["x"], e["y"], e["x"] + e["width"], e["y"] + e["height"]


def main():
    src, out = sys.argv[1], sys.argv[2]
    if not out.lower().endswith(".png"):
        sys.exit("output file must end with .png")
    txt = open(src, encoding="utf-8").read()
    data = json.loads(re.search(r"```json\n(.*?)\n```", txt, re.S).group(1))
    els = [e for e in data["elements"] if not e.get("isDeleted")]
    boxes = [bbox(e) for e in els]
    x0 = min(b[0] for b in boxes) - 30
    y0 = min(b[1] for b in boxes) - 30
    W = max(b[2] for b in boxes) - x0 + 30
    H = max(b[3] for b in boxes) - y0 + 30
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{x0} {y0} {W} {H}">'
           f'<rect x="{x0}" y="{y0}" width="{W}" height="{H}" fill="white"/>']

    def dash(e):
        return {"dashed": 'stroke-dasharray="10,6"', "dotted": 'stroke-dasharray="3,5"'}.get(e["strokeStyle"], "")

    def fill(e):
        bg = e["backgroundColor"]
        if bg == "transparent":
            return 'fill="none"'
        op = 0.45 if e.get("fillStyle") == "hachure" else 1
        return f'fill="{bg}" fill-opacity="{op}"'

    for e in els:
        st, sw = e["strokeColor"], e["strokeWidth"]
        if e["type"] == "ellipse":
            svg.append(f'<ellipse cx="{e["x"] + e["width"] / 2}" cy="{e["y"] + e["height"] / 2}" '
                       f'rx="{e["width"] / 2}" ry="{e["height"] / 2}" stroke="{st}" stroke-width="{sw}" {fill(e)} {dash(e)}/>')
        elif e["type"] == "rectangle":
            svg.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["width"]}" height="{e["height"]}" '
                       f'stroke="{st}" stroke-width="{sw}" {fill(e)} {dash(e)}/>')
        elif e["type"] in ("line", "arrow"):
            pts = " ".join(f'{e["x"] + p[0]},{e["y"] + p[1]}' for p in e["points"])
            svg.append(f'<polyline points="{pts}" stroke="{st}" stroke-width="{sw}" {fill(e)} {dash(e)}/>')
            if e["type"] == "arrow":
                (ax, ay), (bx, by) = e["points"][-2], e["points"][-1]
                a = math.atan2(by - ay, bx - ax)
                tx, ty = e["x"] + bx, e["y"] + by
                p1 = (tx - 14 * math.cos(a - 0.4), ty - 14 * math.sin(a - 0.4))
                p2 = (tx - 14 * math.cos(a + 0.4), ty - 14 * math.sin(a + 0.4))
                svg.append(f'<polygon points="{tx},{ty} {p1[0]},{p1[1]} {p2[0]},{p2[1]}" fill="{st}"/>')
        elif e["type"] == "text":
            for i, line in enumerate(e["text"].split("\n")):
                cy = e["y"] + e["fontSize"] * 1.25 * (i + 0.75)
                svg.append(f'<text x="{e["x"] + e["width"] / 2}" y="{cy}" font-size="{e["fontSize"]}" '
                           f'text-anchor="middle" fill="{st}" font-family="sans-serif">{html.escape(line)}</text>')
    svg.append("</svg>")

    fitz = load_pymupdf()
    svg_path = out[:-4] + ".svg"
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write("\n".join(svg))
    fitz.open(svg_path)[0].get_pixmap(dpi=60).save(out)
    print("ok", out)


if __name__ == "__main__":
    main()
