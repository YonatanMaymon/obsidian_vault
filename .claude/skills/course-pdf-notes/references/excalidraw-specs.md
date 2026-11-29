# Excalidraw drawings from a spec

`scripts/exgen.py` turns a small Python spec into an Obsidian Excalidraw file that matches the vault style in `.claude/CLAUDE.md`:
- hand-drawn font (`fontFamily` 1)
- light sketchy stroke (`roughness` 1)
- `strokeWidth` 2
- dark strokes on a white background

## Commands
```
python -I "<skill>/scripts/exgen.py" "<scratch>/specs/venn.py" "<scratch>/out/Inclusion-exclusion two sets.excalidraw.md"
python -I "<skill>/scripts/preview.py" "<scratch>/out/Inclusion-exclusion two sets.excalidraw.md" "<scratch>/prev/venn.png"
```
After generating:
1. Read the preview PNG and fix overlaps.
2. Copy the `.excalidraw.md` into `Assets/Excalidraw/` (a shell copy is fine). Check first that no drawing with that name already exists.
3. Embed it in the note with `![[Inclusion-exclusion two sets.excalidraw]]`.

**Naming:** use a short English description such as "DFS run example", "CMOS NAND" or "Total probability partition".

**What the preview can't show:** it draws clean shapes, not sketchy ones. It shows hachure as a light solid fill, and it can't show the hand-drawn font. Use it only to check spacing and overlaps.

## Spec format
The spec is a Python file that defines any of `NODES`, `EDGES`, `SHAPES` and `TEXTS`. Coordinates are in pixels, with y pointing down. Any helper variables and loops in the file are ignored.

```python
BLUE, RED, PURPLE, BROWN = "#1971c2", "#e03131", "#9c36b5", "#a0522d"

# Circles (or other shapes) with a centred label. Edges attach to them.
NODES = {
    "a": {"pos": (100, 100), "r": 24, "label": "s"},              # ellipse by default
    "b": {"pos": (320, 100), "r": 24, "label": "t", "stroke": RED, "bg": "#ffe3e3"},
    "dot": {"pos": (200, 300), "r": 6, "label": "", "bg": "#1e1e1e"},   # small filled point
}

# Lines between nodes: arrows by default, "undirected": True for plain lines.
EDGES = [
    {"from": "a", "to": "b", "label": "3/5", "off": 28},          # label offset perpendicular to the edge
    {"from": "a", "to": "dot", "undirected": True, "bend": 40},   # curved line
]

# Free shapes.
SHAPES = [
    {"type": "rectangle", "box": [40, 40, 600, 360]},            # x, y, width, height
    {"type": "ellipse", "box": [180, 120, 320, 200], "stroke": BROWN, "bg": "#e8c9a8", "fill": "hachure"},
    {"type": "line", "points": [(40, 200), (640, 260)], "stroke": PURPLE},
    {"type": "line", "arrow": True, "points": [(120, 350), (600, 350)]},              # axis
    {"type": "line", "points": [(180, 520), (530, 170)], "style": "dashed"},
    {"type": "line", "points": [(0, 0), (2, 6), (3, 4), (0, 0)], "polygon": True, "bg": "#99e9f2", "fill": "hachure"},
]

# Free text, centred on pos. Keep size >= 20.
TEXTS = [
    {"text": "Ω", "pos": (668, 50), "size": 28},
    {"text": "P(A) = Σ P(A | Eᵢ)·P(Eᵢ)", "pos": (340, 445), "size": 24},
]
```

## Layout tips
- **Text width:** a label is about `len(text) * size * 0.6` pixels wide and `size * 1.25` tall. Use this to keep labels clear of lines, and check the point where a line crosses the label's box.
- **Spacing:** leave at least 20–30 px between labels and lines. For grids of small diagrams (for example the 8 possible graphs on 3 vertices), use cells about 180 px wide with 40 px gaps, and put the caption under each cell.
- **Text:** use Unicode for math in labels (Ω, Σ, ∩, ∪, ∖, ≤, ₁, ², ′). Excalidraw doesn't render LaTeX.
- **Colors:** keep most strokes dark and use one or two accent colors to separate parts:
  - blue `#1971c2`
  - red `#e03131`
  - purple `#9c36b5`
  - brown `#a0522d`
  - pink `#e64980`

  Light fills that work with them: `#ffe3e3`, `#d0bfff`, `#fcc2d7`, `#e8c9a8`, `#99e9f2`.
- **Source sketch:** copy the meaning of the PDF's figure, not its exact look. Simplify hand-drawn sketches into clean shapes with the same labels.
