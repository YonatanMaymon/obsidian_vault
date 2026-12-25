---
name: course-pdf-notes
description: Turn university course PDFs in this Obsidian vault (lecture slides, הרצאה, תרגול/tirgul sheets, course summaries, any course) into short Hebrew notes, one per important term, plus a topic index hub (שיעורים.md) in University/<course>/. Use this whenever the user attaches or names course PDFs from Assets/pdfs and asks to summarize them, "make notes for each subject", "do it like שיעורים", add the next lecture or tirgul to a course, or turn slides into notes, even if they don't say "skill" or "notes".
---

# Course PDFs → Hebrew topic notes

The user is a university student who keeps course notes in this vault (so far: algorithms, computer architecture, probability). Each time, they hand over a batch of PDFs and want one short Hebrew note per important term, plus a hub that indexes the notes by topic. They use the notes as a lookup: when they forget what something is, possibly years later, they open its note. So each note is a concept of the field, not a summary of a lecture. The rules below come from their corrections across those courses, so following them should make the first draft right without another round of edits.

## Where things go
- **Notes:** `University/<course>/temp/`. This is a staging folder; the user later merges it into the main tree. An earlier attempt that wrote straight into the course folder was reverted.
  - Exception: when the course's notes already live in the main tree (the algorithms hub links notes under `computer science/CLRS/algorithms/...`; מבוא להנדסת תוכנה links notes under `computer science/coding/...`; probability notes live under `Math/הסתברות/<topic>/` with the topic hub `Math/הסתברות/הסתברות.md`), put new notes next to the notes on the same topic and add them to that folder's topic hub too (e.g. `computer science/coding/java/Java.md`). The user said "skip the temp folder, put them at their final place", and repeated it ("once again no need for temp folder"). So for such a course, never plan or mention `temp/`; name each note's final folder in the plan.
- **Hub:** `University/<course>/שיעורים.md` (template below). If the course folder doesn't exist, create it with a Hebrew name, as in `University/מבנה מחשבים`.
- **Drawings:** `Assets/Excalidraw/<English name>.excalidraw.md`.
- **Scratch files** (page renders, drawing specs, previews): `%TEMP%\course-notes\<course>\`, never inside the vault.

## Content rules
These are the user's explicit corrections; they matter more than completeness.

1. **Only what the PDFs teach.** No web lookups, no facts from memory, no "standard" formulas or extra explanations the PDF doesn't contain. When the PDF only points elsewhere for a proof, state the result without a proof. If the user names a backup source (for example the full course notes), use it only for gaps in the main PDFs. The user said "make sure you only include info from the lessons", and they reverted a version that filled in formulas the text extraction had lost.
2. **A summary of subjects and proofs, not of questions.** Include definitions, theorems, claims, corollaries, remarks and their proofs (הגדרה, משפט, טענה, מסקנה, הערה, הוכחה). Leave out the תרגיל / דוגמה / פתרון material: word problems, numeric computations, homework tricks, exam questions. Don't make notes for them, and don't put lines like "**תרגיל:** מצאו..." inside notes. In the user's words: "make notes of subjects and proofs dont make note for the questions", and "this should be a summary".
   - Keep a derivation when it is the proof of a result the PDF states, but phrase it as statement + proof, not as a question. Example: the count of permutations without fixed points, which a later corollary depends on.
   - A tirgul deck made only of questions adds little. Take from it just the facts worth remembering on a reread: a newly defined term or notation, a claim with its proof, a remark about an algorithm (such as a bound being tight). Write them lean, with no problem statement or solution walkthrough, and leave the rest of the question out. The user said "leave out the exercises, add in only the extra information that i need to remember whenever i reread these notes".
   - A one-line illustration of a definition or notation is fine.
   - Lecture slides are mostly subject material already, so slide examples that just illustrate a concept can stay, condensed.
   - A running case study that the lectures thread through (its own rule names like R1–R5, numbered bugs found along the way) belongs to the course. Keep the concept each step of it taught, and illustrate it with the smallest piece of the slide example that still shows it, or a one-line generic illustration when the slide example only makes sense inside the case study.
3. **Copy math from page images, not from extracted text.** Text extraction (miyo_parse, pdftotext) garbles formulas, drops symbols and can even change numbers: a "37%" once came out as "17%". Use extracted text only to see the structure and the Hebrew wording; take every formula, number and diagram from the rendered page.
4. **Keep tables and diagrams in their original layout and direction.** If the PDF writes a table or diagram left to right (truth tables, excitation tables, English tables), it must read left to right in the note too: inputs on the left, outputs on the right, same column order as the PDF. Don't mirror it because the note is in Hebrew. The user said they want the inputs on the left and the outputs on the right, not the other way around.
   - Hebrew notes render right to left, so mark such a table: start its first header cell with `<span class="ltr-table"></span>`, e.g. `| <span class="ltr-table"></span>**D** | **WE** | **$Q_t$** |`. The `ltr-tables` CSS snippet then shows it left to right. Don't reverse the columns in the source.
   - Tables that are Hebrew in the PDF (Hebrew headers, written right to left) get no marker.
   - Excalidraw drawings keep the PDF's orientation: signal flow, inputs and axes on the same side as in the source.
5. **Each note is a short encyclopedia entry for one term.**
   - Every term the PDF defines (a הגדרה or a bolded new term), every named theorem or claim, and every notation worth looking up gets its own note, named by the term. Remarks and small claims about a term go in that term's note.
   - A definition that shows up in the middle of other material still gets its own entry. For example, the indicator variable defined in the Bernoulli section gets a note `[[משתנה מציין]]`, and the Bernoulli note links to it. A subject that only groups terms (like התפלגויות נפוצות) can be a short overview note that links its entries. The user said "dont hide important definitions inside other notes".
   - Write each entry so it stands on its own and stays true outside the course. State scope as a property of the definition ("ההגדרה היא למרחבים בדידים; מרחבים רציפים דורשים תורת המידה"). Point to other results by linking their note (`[[הסתברות לקבל ערך בקבוצה]]`), not by their place in the lectures. Leave out mentions of the course, lecture or tirgul, and of what comes "later" or "before". The user wants to use the notes "in a couple of years when i need to remember something i learned".
   - An entry holds the concept: what it is, how it works, when to use it. Motivating anecdotes, statistics and product UI details (incident stories, adoption numbers, an IDE assistant's modes) date quickly, so they stay out; a tool gets one line naming what it does. The user wants notes on "מושגים בעולם" of the field, "ולא דברים שהם רק course specific".

## Workflow

### 1. Orient
- Read the course hub if it exists. Its links, plus `University/<course>/temp/`, show which terms already have notes, so you extend those notes instead of duplicating them.
- For style, read `University/מבוא להנדסת תוכנה/שיעורים.md` (hub) and two of the notes it links.
- Check that each planned note name is unused anywhere in the vault (Glob `**/<name>.md`). Wikilinks resolve by name, so a duplicate name breaks links. Also find older notes elsewhere that cover a planned term and list them in the plan (step 3). Where the new material fits an older note, give it a short addition or a cross-link to the new note; the user said "you can eddit older notes if it fits". Don't restructure or rewrite older notes beyond that.

### 2. Render and read the PDFs
```
python -I "<skill>/scripts/render_pages.py" "<pdf>" "%TEMP%\course-notes\<course>\<unit>"
```
This writes `p01.png`, `p02.png`, … Read every page image. For dense pages or small text, render top and bottom halves at higher resolution:
```
python -I "<skill>/scripts/render_pages.py" "<pdf>" "<outdir>" --zoom 3,7
```
If the script says PyMuPDF is missing, install it outside the vault with the command it prints. Python's `-I` flag keeps an untrusted folder from injecting modules; keep using it.

### 3. Plan the notes and get approval
- Plan one entry per important term (rule 5), and give each one the hub topic it belongs under (step 6).
- When a term continues in a later PDF with new material, extend its existing note; the hub already lists it.
- **Skip reminders.** Slides titled "Reminder: …" (תזכורת) only repeat what an earlier lecture covered, so they add no notes and no content. In the user's words: "never include reminders since it's been covered in other lectures".
- Name each note by its term in Hebrew, the way the PDF writes it. Keep math out of note names and headings, so heading links (`[[note#heading]]`) keep working.
- **Show the full plan and wait.** Before writing any note, list every planned note in chat, grouped by hub topic. For each one, give its name, one line on what it holds, and whether it is new or extends an existing note (with that note's path). Then stop. Write the notes only after the user approves, including any changes they make to the list. The user asked to see "the list of all of the notes you want to create" and approve it first.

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
The hub is an index of the course's notes by topic. The user said it should "רק להיות אינדקס לפתקים שיצרנו בזמן הקורס על דברים שלמדנו, לא סיכום של ההרצאות".
```
אינדקס של המושגים מהקורס <[[course hub|שם הקורס]] if the vault has one, else the plain name>, מסודר לפי נושא.

### Categories:
##### <topic>
- [[note A]]
- [[note B]]

##### <topic>
- [[note C]]
```
- List each note once, under the subject it belongs to (`ירושה ופולימורפיזם`, `בדיקות`). Sections are named by subject, not by lecture or tirgul number.
- The first line is the index line alone: lecturers, semester, sources and folder paths stay out.
- When adding notes, put each one under the matching section, and open a new section only when none fits.
- An older hub still organized by lecture or tirgul gets regrouped by topic the first time you add to it. Mention that in the report.

### 7. Check
```
python -I "<skill>/scripts/check_notes.py" --vault "<vault>" --folder "University/<course>/temp" --hub "University/<course>/שיעורים.md"
```
- `--folder` is not recursive: for notes in the main tree, run it once per topic folder you wrote to.
- **ERROR** lines are real problems: a missing link, heading or embed, an odd number of `$`, frontmatter or H1, a `|` in table math, or a note missing from the hub. Fix them and rerun.
- **WARN** lines need a look:
  - question words such as תרגיל or פתרון (rule 2)
  - course wording such as קורס, הרצאה, תרגול, בהמשך or הקודמת (rule 5); rewrite the sentence so it reads outside the course
  - several הגדרה labels in one note (rule 5); split them into entries unless they all define the same term
  - a table with no Hebrew in its header and no `ltr-table` marker (rule 4); add the marker if the PDF writes it left to right
  - wide equation rows
  - display math inside a list
  - Hebrew inside `\text{}`

### 8. Report
Keep it short:
- where the notes are, with the note list per hub topic
- what you left out on purpose (exercises and examples)
- the figures you made
- older notes you added to or cross-linked, and overlapping ones left untouched
- the checks you ran

If the user corrects something general along the way, update this skill so the next course benefits.
