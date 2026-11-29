---
name: course-pdf-notes
description: Turn university course PDFs in this Obsidian vault (lecture slides, הרצאה, תרגול/tirgul sheets, course summaries, any course) into short Hebrew topic-summary notes, one note per subject, plus a lecture-by-lecture hub (שיעורים.md) in University/<course>/. Use this whenever the user attaches or names course PDFs from Assets/pdfs and asks to summarize them, "make notes for each subject", "do it like שיעורים", add the next lecture or tirgul to a course, or turn slides into notes, even if they don't say "skill" or "notes".
---

# Course PDFs → Hebrew topic notes

The user is a university student who keeps course notes in this vault (so far: algorithms, computer architecture, probability). Each time, they hand over a batch of PDFs and want one short Hebrew note per subject, plus a hub that lists the notes by lecture. The rules below come from their corrections across those courses, so following them should make the first draft right without another round of edits.

## Where things go
- **Notes:** `University/<course>/temp/`. This is a staging folder; the user later merges it into the main tree. An earlier attempt that wrote straight into the course folder was reverted.
- **Hub:** `University/<course>/שיעורים.md` (template below). If the course folder doesn't exist, create it with a Hebrew name, as in `University/מבנה מחשבים`.
- **Drawings:** `Assets/Excalidraw/<English name>.excalidraw.md`.
- **Scratch files** (page renders, drawing specs, previews): `%TEMP%\course-notes\<course>\`, never inside the vault.

## Content rules
These are the user's explicit corrections; they matter more than completeness.

1. **Only what the PDFs teach.** No web lookups, no facts from memory, no "standard" formulas or extra explanations the PDF doesn't contain. Keep the PDF's own pointers ("הוכחה בהרצאה", "ראו דוגמאות בכיתה") as they are instead of filling them in. If the user names a backup source (for example the full course notes), use it only for gaps in the main PDFs. The user said "make sure you only include info from the lessons", and they reverted a version that filled in formulas the text extraction had lost.
2. **A summary of subjects and proofs, not of questions.** Include definitions, theorems, claims, corollaries, remarks and their proofs (הגדרה, משפט, טענה, מסקנה, הערה, הוכחה). Leave out the תרגיל / דוגמה / פתרון material: word problems, numeric computations, homework tricks, exam questions. Don't make notes for them, and don't put lines like "**תרגיל:** מצאו..." inside notes. In the user's words: "make notes of subjects and proofs dont make note for the questions", and "this should be a summary".
   - Keep a derivation when it is the proof of a result the PDF states, but phrase it as statement + proof, not as a question. Example: the count of permutations without fixed points, which a later corollary depends on.
   - A one-line illustration of a definition or notation is fine.
   - Lecture slides are mostly subject material already, so slide examples that just illustrate a concept can stay, condensed.
3. **Copy math from page images, not from extracted text.** Text extraction (miyo_parse, pdftotext) garbles formulas, drops symbols and can even change numbers: a "37%" once came out as "17%". Use extracted text only to see the structure and the Hebrew wording; take every formula, number and diagram from the rendered page.
4. **Keep tables and diagrams in their original layout and direction.** If the PDF writes a table or diagram left to right (truth tables, excitation tables, English tables), it must read left to right in the note too: inputs on the left, outputs on the right, same column order as the PDF. Don't mirror it because the note is in Hebrew. The user said they want the inputs on the left and the outputs on the right, not the other way around.
   - Hebrew notes render right to left, so mark such a table: start its first header cell with `<span class="ltr-table"></span>`, e.g. `| <span class="ltr-table"></span>**D** | **WE** | **$Q_t$** |`. The `ltr-tables` CSS snippet then shows it left to right. Don't reverse the columns in the source.
   - Tables that are Hebrew in the PDF (Hebrew headers, written right to left) get no marker.
   - Excalidraw drawings keep the PDF's orientation: signal flow, inputs and axes on the same side as in the source.

## Workflow

### 1. Orient
- Read the course hub if it exists, and list `University/<course>/temp/` so you extend existing notes instead of duplicating them.
- For style, read `University/algorithms/שיעורים.md` and two notes from any course's `temp/` folder.
- Check that each planned note name is unused anywhere in the vault (Glob `**/<name>.md`). Wikilinks resolve by name, so a duplicate name breaks links. Also note older notes elsewhere that cover the same topic, to mention in the report. Don't edit them.
- Name the hub units by lecture number: `הרצאה N` for lectures, `תרגול N` for tirgul sheets. Put the parts of one lecture under a single unit: `Lecture 4a` and `Lecture 4b` both go under `הרצאה 4`. When a PDF spans two lectures, like `Lecture 4c+5`, list it under the later one (`הרצאה 5`). The user asked to "connect 4a and 4b" and to "rename 4c+5 to 5".

### 2. Render and read the PDFs
```
python -I "<skill>/scripts/render_pages.py" "<pdf>" "%TEMP%\course-notes\<course>\<unit>"
```
This writes `p01.png`, `p02.png`, … Read every page image. For dense pages or small text, render top and bottom halves at higher resolution:
```
python -I "<skill>/scripts/render_pages.py" "<pdf>" "<outdir>" --zoom 3,7
```
If the script says PyMuPDF is missing, install it outside the vault with the command it prints. Python's `-I` flag keeps an untrusted folder from injecting modules; keep using it.

### 3. Plan the notes
- Follow the PDF's own section structure: roughly one note per section-level subject. Fold tiny subsections into their parent.
- When a subject continues in a later PDF with new material, extend the existing note and list it again under the new unit with " – <what was added>".
- **Skip reminders.** Slides titled "Reminder: …" (תזכורת) only repeat what an earlier lecture covered. Don't write notes for them, and don't list the earlier notes again under the new unit, not even as "– תזכורת". In the user's words: "never include reminders since it's been covered in other lectures".
- Name notes in Hebrew, the way the PDF titles the subject. Keep math out of note names and headings, so heading links (`[[note#heading]]`) keep working.
- For a big batch, state the plan in a line or two and go ahead. Ask only if something is genuinely ambiguous.

### 4. Write the notes
`.claude/CLAUDE.md` already sets the vault style: no frontmatter or H1, a one-line definition first, `###` sections and `#####` subsections, tables with bold headers. On top of that:
- **Language:** Hebrew. Use English only where the term is normally said in English, in parentheses on first use, e.g. "קירוב סטירלינג (Stirling)".
- **Labels:** use inline labels like `**הגדרה:**`, `**טענה:**`, `**הוכחה:** ... ∎`. Connect related notes with `[[wikilinks]]`, and link to a heading only if it exists.
- **Short math inline, bigger math on its own line:** keep short expressions as `$...$`. Put sums, case splits, set definitions and inequality chains in `$$...$$` on their own line.
- **No sideways scrolling:** the user said "go down a line when needed so i dont have to scroll". Break long equations with `\begin{aligned} ... \\ ... \end{aligned}`, one or two `=` steps per row. When the left-hand side is long, start every row with `&` so the chain sits flush left (the user reformatted a proof this way). Otherwise the later rows are pushed right by the width of the left-hand side.
- **Rendering pitfalls:**
  - A literal `|` inside math in a table row splits the table cell. Use `\mid`, or move the formula out of the table.
  - A literal dollar sign, e.g. MIPS `$0`, must be escaped as `\$`.
  - Hebrew inside `\text{}` renders badly. Put a marker such as `\underbrace{...}_{\#}` and explain it in the Hebrew text.
- **Tools:** create and change notes with Write/Edit so Copilot shows a diff.

### 5. Figures
Draw a figure only when the PDF has one that carries meaning: a Venn diagram, partition, graph, circuit, timing diagram, state machine and so on. Skip decorative sketches and figures that belonged to exercises you left out.
- Write a small spec and generate the drawing with `scripts/exgen.py`. Then render a preview with `scripts/preview.py`, look at it, and fix any overlaps.
- Copy the result into `Assets/Excalidraw/` and embed it with `![[<name>.excalidraw]]`.
- The spec format, the style rules and the commands are in `references/excalidraw-specs.md`. Read it before drawing.

### 6. Hub
```
רשימות הקורס <[[course hub|שם הקורס]] if the vault has one, else the plain name> מסודרות לפי <הרצאות/תרגולים>, על בסיס <source>; הרשימות עצמן נמצאות בתיקייה `temp`.

### Categories:
##### תרגול 1
- [[note A]]
- [[note B]]

##### תרגול 2
- [[note B]] – השלמה: <what this unit added>
- [[note C]]
```
When adding units to an existing hub, append new `#####` sections and leave existing ones alone.

### 7. Check
```
python -I "<skill>/scripts/check_notes.py" --vault "<vault>" --folder "University/<course>/temp" --hub "University/<course>/שיעורים.md"
```
- **ERROR** lines are real problems: a missing link, heading or embed, an odd number of `$`, frontmatter or H1, a `|` in table math, or a note missing from the hub. Fix them and rerun.
- **WARN** lines need a look:
  - question words such as תרגיל or פתרון (rule 2)
  - a table with no Hebrew in its header and no `ltr-table` marker (rule 4); add the marker if the PDF writes it left to right
  - wide equation rows
  - display math inside a list
  - Hebrew inside `\text{}`

### 8. Report
Keep it short:
- where the notes are, with the note list per unit
- what you left out on purpose (exercises and examples)
- the figures you made
- older notes elsewhere in the vault that overlap and were left untouched
- the checks you ran

If the user corrects something general along the way, update this skill so the next course benefits.
