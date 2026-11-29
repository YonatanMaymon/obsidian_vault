---
epoch: 1794053380254
mode: agent
backendId: claude
sessionId: "8b2a5d07-7647-4f71-bda5-5490520b1986"
topic: "similar to how it has been done in שיעורים i want you to tak…"
tags:
  - copilot-conversation
usage: '{"usedTokens":86138,"contextWindow":1000000,"inputTokens":2,"outputTokens":131,"cacheReadTokens":85199,"cacheWriteTokens":806,"updatedAt":1794053812847}'
---

**user**: similar to how it has been done in [[University/algorithms/שיעורים]] 
i want you to take this 3 lectures create summarized notes for each of the subject learned there, make sure you only include info from the lessons
do it in hebrew, if needed use english were appropriate
[[Lecture 1a - Intro.pdf]] [[Lecture 1b - Boolean.pdf]] [[Lecture 2b - Semiconductors.pdf]]
[Timestamp: 2026/11/07 14:09:40]

**ai**: 
[Timestamp: 2026/11/07 14:09:40]

**user**: similar to how it has been done in [[University/algorithms/שיעורים]] 
i want you to take this 3 lectures create summarized notes for each of the subject learned there, make sure you only include info from the lessons
do it in hebrew, if needed use english were appropriate
[[Lecture 1a - Intro.pdf]] [[Lecture 1b - Boolean.pdf]] [[Lecture 2b - Semiconductors.pdf]]
[[Lecture 2a - Combinational Circuits.pdf]] 
[[Lecture 3a - Sequential Circuits.pdf]] 
[[Lecture 3b - Timing Circuits.pdf]]
[Timestamp: 2026/11/07 14:10:43]

**ai**: I've read lectures 1a, 1b and 2a. Now reading the last three before I write the notes.Read all six lectures. Writing the notes now, one note per topic, in `University/מבנה מחשבים/`.Lectures 1a and 1b are done (6 notes). Now writing the lecture 2a notes.Now the hub note (it was empty).I wrote 20 Hebrew notes in `University/מבנה מחשבים/`, covering all six lectures, and filled in the hub [[University/algorithms/שיעורים]] (it was empty). The hub lists the notes by lecture under `### Categories:`, the same way the algorithms hub does. Technical terms stay in English where it makes sense (MUX, Flip-Flop, CMOS, setup/hold).

| **Lecture** | **Notes** |
| --- | --- |
| 1a – Intro | [[שכבות הפשטה]], [[ISA ומיקרו-ארכיטקטורה]], [[שיקולי תכנון - ביצועים, עלות והספק]] |
| 1b – Boolean | [[אלגברה בוליאנית]], [[צורות קנוניות - SoP ו-PoS]], [[מפות קרנו]] |
| 2a – Combinational | [[מעגלים צירופיים]], [[מפענח ומקודד]], [[מרבב (MUX)]], [[מחברים - Half Adder, Full Adder ו-Ripple-Carry]], [[ייצוג מספרים מסומנים]], [[מחסר, גלישה ומשווה]] |
| 2b – Semiconductors | [[מוליכים למחצה]], [[טרנזיסטורים ו-CMOS]], [[הספק ותזמון ב-CMOS]] |
| 3a – Sequential | [[מעגלים סדרתיים]], [[Latch ו-Flip-Flop]], [[רגיסטרים ומערכי זיכרון]] |
| 3b – Timing | [[תזמון מעגלים צירופיים]], [[תזמון מעגלים סדרתיים]] |

**Formulas to check against the slides:** the text pulled from the PDFs lost most math symbols, so I filled in some formulas myself. These are the standard formulas for what each slide shows:
- the performance equation
- $P_{dyn}\propto CV^2f$ and $t\propto RC$
- the timing limits $T_c\ge t_{pcq}+t_{pd}+t_{setup}$ and $t_{ccq}+t_{cd}\ge t_{hold}$
- the JK and T flip-flop equations

I worked out the examples (the Karnaugh map, the full adder, the priority encoder, the MUX function) from the slides' truth tables and checked them. For the timing example in 3b I only kept the conclusions (the max frequency is $1/34\text{ns}$, and the Out path needs extra delay). The slide's numbers came through garbled, so I didn't copy the per-path calculations.

**Not included:**
- **Diagrams:** none of the notes have any yet. The circuits (decoder, ripple-carry adder, CMOS NAND, latches) would be good candidates for Excalidraw drawings if you want them.
- **Off-topic material:** I left out the reading lists, video links, acknowledgements and the IoT course plug.
[Timestamp: 2026/11/07 14:10:43]

**user**: ok remove all you have done, reveret
[Timestamp: 2026/11/07 14:16:37]

**ai**: I reverted everything:
- **Notes:** I deleted the 20 notes I created.
- **Hub:** [[University/algorithms/שיעורים]] is empty again, the way it was before I started.
- **Temporary files:** I removed the text files I extracted from the PDFs. They were outside the vault.

The folder now has only `ex 1.md`, which I never touched, and the empty `שיעורים.md`.
[Timestamp: 2026/11/07 14:16:37]