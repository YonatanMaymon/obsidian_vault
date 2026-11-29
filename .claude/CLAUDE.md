# Vault conventions

## Note style
- No frontmatter and no H1 title; start with a one-line definition that links key terms with [[wikilinks]].
- Use ### for sections and ##### for subsections.
- Keep notes short and uncluttered.
- Tables: bold headers, math in $...$.
- Pseudocode in plain ``` blocks, written in the procedure ... end procedure style.
- Join a Hebrew prefix to an English term with a non-breaking hyphen (U+2011), not a normal `-`: `ה‑MSB`, `ל‑carry`, `מה‑FA`. The abbreviations plugin counts a normal `-` as part of the word, so it wouldn't mark `ה-MSB`. Leave normal hyphens inside math, code, link targets and file names.

## Structure
- Each topic folder has a hub note (like Algorithms.md) with a "### Categories:" list linking its notes.
- When adding a new note, add it to the relevant hub.

## Diagrams
- Use Excalidraw; save drawings to Assets/Excalidraw/ and embed them with ![[name.excalidraw]].
- Drawings should look hand drawn but stay readable:
  - Use the hand-drawn font (fontFamily 1) and a light sketchy stroke (roughness 1), not perfectly straight lines (roughness 0) or very messy ones (roughness 2).
  - Keep strokes clear (strokeWidth 2), dark on a white background, with labels at fontSize 20 or larger.
  - Leave enough spacing between elements so labels and lines don't overlap.

## CSS snippets
- Snippets live in .obsidian/snippets/, one file per purpose:
  - hebrew-rtl.css: direction fixes for Hebrew notes.
  - math.css: formula layout and direction.
  - tables.css: how tables look.
  - layout.css: page width and embeds.
  - uni-pdf.css: PDF export.
- When asked for a new CSS rule, add it as a new `/* ===== Section ===== */` in the snippet whose purpose fits. Create a new file only when no existing one fits, and name it by its purpose.
- Obsidian rewrites appearance.json from memory while it is open, so edits there can be lost. When a new snippet file is created, tell the user to turn it on in Settings → Appearance → CSS snippets.
