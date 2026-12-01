"""Check a folder of course notes and its hub before reporting back.

Usage:
  python -I check_notes.py --vault <vault> --folder "University/<course>/temp" --hub "University/<course>/שיעורים.md"

ERROR lines are real problems; WARN lines need a human look. Exit code 1 if any ERROR.
"""
import argparse
import glob
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

HEB = "\u0590-\u05FF"
# Exercise labels ("**תרגיל 3.**", "**פתרון:**") and imperative question verbs.
QUESTION_PATTERNS = (r"\*\*תרגיל", r"\*\*פתרון", rf"(?<![{HEB}])(מצאו|חשבו|הוכיחו)(?![{HEB}])")
# Wording that ties a note to the course ("בהמשך הקורס", "בהרצאה", "הטענה הקודמת").
COURSE_PATTERN = r"\w*(קורס|הרצא|כיתה|תרגול|בהמשך|ראינו|הקוד[םמ]|scope)\w*"
WIDE_ROW = 75  # rough visible-glyph budget for one display-math row


def visible_len(tex):
    """Very rough estimate of how wide a LaTeX row renders, in glyphs."""
    s = re.sub(r"\\(begin|end)\{[a-zA-Z*]+\}", "", tex)
    s = re.sub(r"\\(left|right|middle|[Bb]igg?|qquad|quad|displaystyle|mathbb|mathrm|mathcal|operatorname)\b", "", s)
    s = re.sub(r"\\[,;:! ]", "", s)
    for _ in range(3):  # a fraction is about as wide as its wider part
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", lambda m: max(m.group(1), m.group(2), key=len), s)
    s = re.sub(r"\\(sum|prod|bigcup|bigcap|bigsqcup|int|lim)_\{[^{}]*\}(\^\{[^{}]*\}|\^\S)?", "S", s)
    s = re.sub(r"[_^]\{([^{}]*)\}", lambda m: "x" * (len(m.group(1)) // 2), s)
    s = re.sub(r"\\[a-zA-Z]+", "x", s)
    s = re.sub(r"[{}&\s]", "", s)
    return len(s)


def headings(path):
    with open(path, encoding="utf-8") as f:
        return [re.sub(r"^#+\s*", "", l).strip() for l in f if l.startswith("#")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--vault", required=True)
    ap.add_argument("--folder", required=True)
    ap.add_argument("--hub", required=True)
    a = ap.parse_args()

    notes = {}
    for p in glob.glob(os.path.join(a.vault, "**", "*.md"), recursive=True):
        rel = os.path.relpath(p, a.vault)
        if rel.startswith((".obsidian", ".trash", ".claude")):
            continue
        name = os.path.splitext(os.path.basename(p))[0]
        notes.setdefault(name, []).append(p)

    folder_files = sorted(glob.glob(os.path.join(a.vault, a.folder, "*.md")))
    hub = os.path.join(a.vault, a.hub)
    files = folder_files + ([hub] if os.path.exists(hub) else [])
    errors = warns = 0

    def err(msg):
        nonlocal errors
        errors += 1
        print("ERROR", msg)

    def warn(msg):
        nonlocal warns
        warns += 1
        print("WARN ", msg)

    if not os.path.exists(hub):
        err(f"hub not found: {a.hub}")

    for f in files:
        name = os.path.basename(f)
        text = open(f, encoding="utf-8").read()
        body = re.sub(r"```.*?```", "", text, flags=re.S)
        if text.startswith("---"):
            err(f"{name}: has frontmatter")
        if re.search(r"^# ", body, re.M):
            err(f"{name}: has an H1 title")
        if len(re.findall(r"(?<!\\)\$", body)) % 2:
            err(f"{name}: odd number of $ signs (escape a literal dollar as \\$)")
        stem = os.path.splitext(name)[0]
        if f != hub and len(notes.get(stem, [])) > 1:
            err(f"{name}: another note in the vault has the same name: {notes[stem]}")

        for m in re.finditer(r"(!?)\[\[([^\]|#]+)(#[^\]|]+)?(\|[^\]]+)?\]\]", body):
            target, head = m.group(2).strip(), m.group(3)
            if target not in notes:
                if not os.path.exists(os.path.join(a.vault, target)) and \
                        not glob.glob(os.path.join(a.vault, "**", target), recursive=True):
                    err(f"{name}: link/embed target not found: {target}")
            elif head and head[1:] not in headings(notes[target][0]):
                err(f"{name}: heading not found: {target}{head}")

        lines = body.splitlines()
        for i, line in enumerate(lines):
            if line.lstrip().startswith("|"):
                math_parts = re.split(r"(?<!\\)\$", line)[1::2]
                if any("|" in part for part in math_parts):
                    err(f"{name}: '|' inside math in a table row splits the cell (use \\mid): {line[:60]}")
                is_header = i + 1 < len(lines) and re.match(r"\s*\|\s*:?-", lines[i + 1]) and \
                    not (i > 0 and lines[i - 1].lstrip().startswith("|"))
                if is_header and "ltr-table" not in line and not re.search(f"[{HEB}]", line):
                    warn(f"{name}: table header has no Hebrew and no ltr-table marker (rule 4): {line[:60]}")

        for pat in QUESTION_PATTERNS:
            m = re.search(pat, body)
            if m:
                warn(f"{name}: contains '{m.group(0)}' - make sure it is not an exercise/question")

        if f != hub:
            found = sorted({m.group(0) for m in re.finditer(COURSE_PATTERN, body)})
            if found:
                warn(f"{name}: course wording {found} - rewrite it to read outside the course (rule 5)")
            n_defs = len(re.findall(r"\*\*הגדרה", body))
            if n_defs > 1:
                warn(f"{name}: {n_defs} definitions - give each new term its own note unless they define the same term (rule 5)")

        for m in re.finditer(r"\$\$(.+?)\$\$", body, re.S):
            tex = m.group(1)
            if re.search(rf"\\text\{{[^}}]*[{HEB}]", tex):
                warn(f"{name}: Hebrew inside \\text{{}} renders badly")
            for row in re.split(r"\\\\", tex):
                n = visible_len(row)
                if n > WIDE_ROW:
                    warn(f"{name}: wide equation row (~{n} glyphs), consider breaking it: {row.strip()[:60]}")

    if os.path.exists(hub):
        hub_text = open(hub, encoding="utf-8").read()
        linked = set(re.findall(r"\[\[([^\]|#]+)", hub_text))
        for f in folder_files:
            stem = os.path.splitext(os.path.basename(f))[0]
            if stem not in linked:
                err(f"note not listed in the hub: {stem}")

    print(f"checked {len(files)} files: {errors} errors, {warns} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
