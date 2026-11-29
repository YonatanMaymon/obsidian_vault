---
epoch: 1795433283426
mode: agent
backendId: claude
sessionId: "ff33901d-1242-4609-b7ee-bab1a46df255"
topic: "/course-pdf-notes to all the notes in Assets/pdfs keep in mi…"
tags:
  - copilot-conversation
usage: '{"usedTokens":243131,"contextWindow":1000000,"inputTokens":2,"outputTokens":862,"cacheReadTokens":241185,"cacheWriteTokens":1082,"updatedAt":1795434170267}'
---

**user**: /course-pdf-notes to all the notes in Assets/pdfs
keep in mind i already know basic java pretty well, so the obvious state only lightly
[Timestamp: 2026/11/23 13:28:03]

**ai**: Now render all PDFs.Still working: I've extracted the text of lectures 1–3 and am reading lectures 4–6 next, then I'll check the slide images and write the notes.Checking the remaining figure slides (lectures 2–6) before writing.Slides read. Now checking that the planned note names are free and looking for overlapping older notes.Names are free and no older notes overlap. Writing the lecture 1–2 notes now (kept light, since you know basic Java).Lectures 1–2 done. Now lecture 3 (interfaces, polymorphism, enums, immutability, factory).Lecture 3 done. Writing lecture 4 (contracts, inheritance, substitution, abstract classes, casting, static binding).Lecture 4 done. Before writing the testing notes, checking a few table slides whose layout the text extraction lost.Writing the lecture 5 (testing) notes.Testing notes done. Now the lecture 6 Generics note, then the drawings.Now the 8 drawings. Checking the generator's node options first.Drawings look clean except the linked‑list one, where the last arrow overlaps "null". Fixing that and copying them into the vault.Hub written. Running the checker and scanning for normal hyphens between Hebrew prefixes and English terms.I've written 28 Hebrew topic notes for lectures 1–6 in `University/מבוא להנדסת תוכנה/temp/` and filled the hub [[שיעורים]], which lists them by lecture. Lectures 1–2 are short because you know basic Java; the detail goes to contracts, OOP design and testing. The note checker found no errors or warnings.

**Notes by lecture**
- **Lecture 1:** [[הידור והרצה ב-Java]], [[טיפוסים והפניות ב-Java]], [[Git ו-GitHub Copilot]]
- **Lecture 2:** [[מתודות סטטיות ומתודות מופע]], [[מחלקות ואובייקטים]], [[העמסה (Overloading)]], [[מודל הזיכרון והעברת פרמטרים]]
- **Lecture 3:** [[ממשקים (Interfaces)]], [[פולימורפיזם]], [[Enum]], [[אי-שינוי (Immutability)]], [[תבנית Factory]]
- **Lecture 4:** [[חוזים (Design by Contract)]], [[חבילות, import ו-Javadoc]], [[ירושה (Inheritance)]], [[עקרון ההחלפה וחוזים בירושה]], [[מחלקות מופשטות (Abstract Classes)]], [[המרת טיפוסים (Casting)]], [[קישור סטטי]]. It also adds to the interfaces note (interface inheritance) and the polymorphism note (static vs. dynamic type).
- **Lecture 5 (testing):** [[בדיקות תוכנה]], [[אימות ותיקוף]], [[רמות בדיקה]], [[כיסוי קוד (Code Coverage)]], [[בדיקות מוטציה (Mutation Testing)]], [[חלוקה למחלקות שקילות וערכי גבול]], [[בדיקות קומבינטוריות (Pairwise)]], [[בדיקות מטמורפיות]]. The grading example (`05_running_example`) is in [[בדיקות תוכנה]].
- **Lecture 6:** [[Generics]], plus additions to [[פולימורפיזם]] (VTable), [[קישור סטטי]] (static hiding, private methods and `this`, fields, devirtualization) and [[העמסה (Overloading)]] (overloading with inheritance).

**What I left out on purpose**
- `00_admin.pdf` is grading and logistics only, so it has no note.
- The "Quick check‑up" and quiz questions aren't included as questions. Where an answer teaches something (for example, "branch coverage implies statement coverage, but not the reverse"), I wrote it as a plain statement.
- Lecture 6 repeats lecture 4's slides on casting, override rules and static vs. dynamic type. I treated them as reminders and didn't list those notes again under lecture 6.

**One change from the slides:** in the "fields are statically bound" example, lecture 6 slide 21 declares `public String getI()` in `Sub`. That wouldn't compile, so the note uses `int getI()`, which matches the slide's stated output (5, then 20).

**Drawings** (in `Assets/Excalidraw/`): Java primitive vs reference, Git workflow, Collection interfaces, Shape hierarchy, Subcontracting client, Verification vs validation, Testing pyramid, IntCell linked list.

No older notes in the vault cover these topics, so nothing else was touched.
[Timestamp: 2026/11/23 13:28:03]