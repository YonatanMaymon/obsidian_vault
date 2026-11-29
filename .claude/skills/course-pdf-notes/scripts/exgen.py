"""Generate Obsidian Excalidraw (.excalidraw.md) files from a simple spec.

Usage: python -I exgen.py <spec.py> <out.excalidraw.md>
The spec file defines NODES, EDGES, TEXTS, SHAPES (all optional).
"""
import json, math, random, sys
sys.stdout.reconfigure(encoding="utf-8")

DARK = "#1e1e1e"
random.seed(7)


def rid():
    return "".join(random.choice("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789") for _ in range(8))


def base(t, x, y, w, h, **kw):
    e = {
        "id": rid(), "type": t, "x": x, "y": y, "width": w, "height": h, "angle": 0,
        "strokeColor": kw.get("stroke", DARK), "backgroundColor": kw.get("bg", "transparent"),
        "fillStyle": kw.get("fill", "solid"), "strokeWidth": kw.get("sw", 2),
        "strokeStyle": kw.get("style", "solid"), "roughness": 1, "opacity": kw.get("opacity", 100),
        "groupIds": [], "frameId": None, "roundness": kw.get("roundness"),
        "seed": random.randint(1, 2**31 - 1), "version": 1, "versionNonce": random.randint(1, 2**31 - 1),
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False,
    }
    return e


def text_el(s, cx, cy, size=24, color=DARK, container=None, align="center"):
    lines = s.split("\n")
    w = max(len(l) for l in lines) * size * 0.6
    h = len(lines) * size * 1.25
    e = base("text", cx - w / 2, cy - h / 2, w, h, stroke=color)
    e.update({
        "text": s, "originalText": s, "fontSize": size, "fontFamily": 1, "textAlign": align,
        "verticalAlign": "middle", "containerId": container, "lineHeight": 1.25, "autoResize": True,
    })
    return e


def build(spec):
    els, texts, nodes = [], [], {}
    for name, n in spec.get("NODES", {}).items():
        cx, cy = n["pos"]
        r = n.get("r", 45)
        shape = n.get("shape", "ellipse")
        e = base(shape, cx - r, cy - r, 2 * r, 2 * r, stroke=n.get("stroke", DARK),
                 bg=n.get("bg", "transparent"),
                 roundness={"type": 2} if shape == "ellipse" else {"type": 3})
        els.append(e)
        nodes[name] = (e, cx, cy, r)
        if n.get("label", name):
            t = text_el(n.get("label", name), cx, cy, n.get("size", 24), n.get("color", DARK), container=e["id"])
            e["boundElements"].append({"type": "text", "id": t["id"]})
            els.append(t)
            texts.append(t)
    for ed in spec.get("EDGES", []):
        a, b = ed["from"], ed["to"]
        ea, ax, ay, ar = nodes[a]
        eb, bx, by, br = nodes[b]
        dx, dy = bx - ax, by - ay
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        gap = 6
        sx, sy = ax + ux * (ar + gap), ay + uy * (ar + gap)
        tx, ty = bx - ux * (br + gap), by - uy * (br + gap)
        pts = [[0, 0]]
        bend = ed.get("bend", 0)
        if bend:
            mx, my = (sx + tx) / 2 - uy * bend - sx, (sy + ty) / 2 + ux * bend - sy
            pts.append([mx, my])
        pts.append([tx - sx, ty - sy])
        xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
        e = base("line" if ed.get("undirected") else "arrow", sx, sy, max(xs) - min(xs), max(ys) - min(ys),
                 stroke=ed.get("stroke", DARK), style=ed.get("style", "solid"), roundness={"type": 2})
        e.update({
            "points": pts, "lastCommittedPoint": None,
            "startBinding": {"elementId": ea["id"], "focus": 0, "gap": gap},
            "endBinding": {"elementId": eb["id"], "focus": 0, "gap": gap},
            "startArrowhead": None, "endArrowhead": None if ed.get("undirected") else "arrow",
            "elbowed": False,
        })
        if ed.get("undirected"):
            e["startBinding"] = e["endBinding"] = None
            e["polygon"] = False
        else:
            ea["boundElements"].append({"type": "arrow", "id": e["id"]})
            eb["boundElements"].append({"type": "arrow", "id": e["id"]})
        els.append(e)
        if ed.get("label"):
            # label placed perpendicular to the edge midpoint
            off = ed.get("off", 28)
            mx, my = (sx + tx) / 2, (sy + ty) / 2
            if bend:
                mx, my = sx + pts[1][0], sy + pts[1][1]
            lx, ly = mx - uy * off, my + ux * off
            t = text_el(ed["label"], lx, ly, ed.get("size", 22), ed.get("lcolor", ed.get("stroke", DARK)))
            els.append(t)
            texts.append(t)
    for s in spec.get("SHAPES", []):
        kind = s["type"]
        if kind in ("line", "polyline"):
            pts = s["points"]
            x0, y0 = pts[0]
            rel = [[p[0] - x0, p[1] - y0] for p in pts]
            xs = [p[0] for p in rel]; ys = [p[1] for p in rel]
            e = base("arrow" if s.get("arrow") else "line", x0, y0, max(xs) - min(xs), max(ys) - min(ys),
                     stroke=s.get("stroke", DARK), style=s.get("style", "solid"), sw=s.get("sw", 2),
                     bg=s.get("bg", "transparent"), fill=s.get("fill", "solid"),
                     opacity=s.get("opacity", 100), roundness={"type": 2} if s.get("curved") else None)
            e.update({"points": rel, "lastCommittedPoint": None, "startBinding": None, "endBinding": None,
                      "startArrowhead": None, "endArrowhead": "arrow" if s.get("arrow") else None,
                      "elbowed": False})
            if not s.get("arrow"):
                e["polygon"] = bool(s.get("polygon"))
            els.append(e)
        elif kind in ("rectangle", "ellipse"):
            x, y, w, h = s["box"]
            e = base(kind, x, y, w, h, stroke=s.get("stroke", DARK), style=s.get("style", "solid"),
                     bg=s.get("bg", "transparent"), fill=s.get("fill", "solid"),
                     opacity=s.get("opacity", 100), roundness={"type": 3} if kind == "rectangle" else {"type": 2})
            els.append(e)
    for t in spec.get("TEXTS", []):
        e = text_el(t["text"], t["pos"][0], t["pos"][1], t.get("size", 22), t.get("color", DARK))
        els.append(e)
        texts.append(e)
    return els, texts


def render(spec):
    els, texts = build(spec)
    data = {
        "type": "excalidraw", "version": 2,
        "source": "https://github.com/zsviczian/obsidian-excalidraw-plugin",
        "elements": els,
        "appState": {"gridSize": None, "viewBackgroundColor": "#ffffff", "currentItemFontFamily": 1,
                     "currentItemRoughness": 1, "currentItemStrokeWidth": 2},
        "files": {},
    }
    out = ["---", "", "excalidraw-plugin: parsed", "tags: [excalidraw]", "", "---",
           "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== "
           "You can decompress Drawing data with the command palette: 'Decompress current Excalidraw file'. "
           "For more info check in plugin settings under 'Saving'", "", "", "# Excalidraw Data", "",
           "## Text Elements"]
    for t in texts:
        out.append(f"{t['text']} ^{t['id']}")
        out.append("")
    out += ["%%", "## Drawing", "```json", json.dumps(data, ensure_ascii=False, indent=1), "```", "%%", ""]
    return "\n".join(out)


if __name__ == "__main__":
    random.seed(sys.argv[2])
    spec = {}
    with open(sys.argv[1], encoding="utf-8") as f:
        exec(f.read(), spec)
    with open(sys.argv[2], "w", encoding="utf-8", newline="\n") as f:
        f.write(render(spec))
    print("wrote", sys.argv[2])
