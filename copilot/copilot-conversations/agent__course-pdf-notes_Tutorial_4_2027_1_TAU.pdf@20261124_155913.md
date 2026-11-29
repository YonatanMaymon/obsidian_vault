---
epoch: 1795528753273
mode: agent
backendId: claude
sessionId: "0ff81300-bb57-4c60-bb04-d757a2a8cb2d"
topic: "/course-pdf-notes Tutorial_4_2027_1_TAU.pdf"
tags:
  - copilot-conversation
usage: '{"usedTokens":190034,"contextWindow":1000000,"inputTokens":2,"outputTokens":3,"cacheReadTokens":189800,"cacheWriteTokens":229,"updatedAt":1795537287062}'
---

**user**: /course-pdf-notes [[Tutorial_4_2027_1_TAU.pdf]]
[Timestamp: 2026/11/24 15:59:13]

**ai**: Rendered the 64 tutorial pages; now reading them and the related existing notes before planning.Now reading the page images.Still reading the slides — on the synthesis section now (pages 57–64).Writing the drawing specs now (6 small Excalidraw figures), then the notes.

**Error:** Claude stopped responding — the response stream stalled mid-reply (no output for 60s) and the turn was ended. Send your message again to continue.
[Timestamp: 2026/11/24 15:59:13]

**ai**: **Error:** [ede_diagnostic] result_type=user last_content_type=n/a stop_reason=stop_sequence
[Timestamp: 2026/11/24 16:12:29]

**user**: continue
[Timestamp: 2026/11/24 16:12:44]

**ai**: Drawings almost clean; fixing one wire crossing, then writing the notes.Writing the notes now.I've turned Tutorial 4 into notes in `University/מבנה מחשבים/temp/` and added a new `##### תרגול 4` section to [[שיעורים]]. The checker found no errors or warnings across the temp folder and the hub.

**Notes under תרגול 4**
- [[פונקציות שלמות]] (new): the definition, the theorem that {+,·,'} is complete, the corollary via De Morgan, the claim that Nand is complete, and the claim about f(x,y,z)=x'+yz plus the constants. Each comes with its proof.
- [[סוגי Flip-Flops]] (new): positive- and negative-edge symbols, and the two tables (טבלת עירור and טבלת מעברים) for D, JK and T. Also the negative-edge D flip-flop built from two D latches.
- [[מכונות Moore ו-Mealy]] (existing lecture 4 note): I added a section on how each is built, how they're labelled, and their pros and cons. It's listed in the hub as "– השלמה".
- [[אנליזה של מעגלים סינכרוניים]] (new): analysis vs. synthesis for combinational and synchronous circuits, and the 5 analysis steps.
- [[סינתזה של מעגלים סינכרוניים]] (new): the 6 synthesis steps.

**Worth checking:** the analysis and synthesis notes each include one shortened worked example, which goes against the usual "no examples" rule:
- the circuit with two D flip-flops and a NOR, which outputs 1 after two zeros in a row
- the serial adder, which turns out to be a Full Adder plus one D flip-flop

Without them, the slides only give the step names. They're the last section of each note, so they're easy to delete if you'd rather not have them.

**Left out on purpose**
- Analysis example 2 (the Mealy machine that detects "1101")
- The kindergarten-teacher (גננת) slides and the "what does this machine do?" sequence puzzles
- The homework question
- The JK and T gate diagrams built from NAND gates (not redrawn)

**New drawings** in `Assets/Excalidraw/`:
- Edge-triggered FF symbols
- Negative-edge D flip-flop
- Synchronous analysis example circuit
- Synchronous analysis example Moore
- Serial adder Mealy
- Serial adder circuit

The Moore/Mealy note keeps using its existing drawing.

**Older notes that overlap, left unchanged**
- `computer science/computer structure/sequential circuits/פליפ-פלופ (Flip-Flop).md` also covers T and JK flip-flops.
- `boolean logic/שערים לוגיים.md` calls NAND and NOR universal gates.
[Timestamp: 2026/11/24 16:12:44]

**user**: איך שוללים שלמות של פונקציה
[Timestamp: 2026/11/24 17:21:30]

**ai**: # איך מוכיחים שקבוצה **אינה** שלמה

התרגול ושאר הכספת לא מכסים את זה. ההסבר כאן הוא מידע כללי, לא מהשקפים.

### הרעיון: למצוא תכונה שנשמרת
1. מוצאים תכונה $P$ שכל הפונקציות בקבוצה מקיימות.
2. מראים שהתכונה **נשמרת בהרכבה**: אם כל הפונקציות בקבוצה מקיימות את $P$, גם כל מעגל שבנוי מהן מקיים אותה. מוכיחים את זה באינדוקציה על מבנה המעגל. הבסיס הוא משתנה בודד $x$, שמקיים את $P$ בעצמו.
3. מראים פונקציה אחת שלא מקיימת את $P$, בדרך כלל Not. לכן אי אפשר לממש אותה, והקבוצה לא שלמה.

### התכונות הנפוצות (משפט Post)
יש חמש תכונות כאלה. **קבוצה היא שלמה אם ורק אם לכל אחת מחמש התכונות יש בקבוצה פונקציה שלא מקיימת אותה.** לכן מספיק למצוא תכונה אחת שכל הפונקציות בקבוצה מקיימות, ומכאן שהקבוצה לא שלמה.

| **תכונה** | **הגדרה** | **למשל** |
| --- | --- | --- |
| שומרת 0 | $f(0,\dots,0)=0$ | And, Or, Xor |
| שומרת 1 | $f(1,\dots,1)=1$ | And, Or |
| מונוטונית | אם $a\le b$ (בכל קואורדינטה) אז $f(a)\le f(b)$ | And, Or |
| לינארית | $f=c_0\oplus c_1x_1\oplus\dots\oplus c_nx_n$ | Xor, Not |
| דואלית לעצמה | $f(x_1',\dots,x_n')=f(x_1,\dots,x_n)'$ | Not, Majority |

Not לא שומרת 0, לא שומרת 1 ולא מונוטונית. And לא לינארית.

### דוגמאות
- **$\{+,\cdot\}$ לא שלמה:** And ו‑Or מונוטוניות, ולכן כל מעגל שבנוי מהן מונוטוני. Not לא מונוטונית ($0\le1$ אבל $1>0$), ולכן אי אפשר לממש אותה.
- **$\{\oplus\}$ לא שלמה:** Xor שומרת 0, ולכן כל מעגל מ‑Xor נותן 0 על הקלט $0,\dots,0$. Not נותנת שם 1.
- **$\{\oplus,{}'\}$ לא שלמה:** שתיהן לינאריות, ו‑And לא לינארית.
- **הקשר לתרגול:** בטענה על $f(x,y,z)=x'+y\cdot z$ התרגול הוסיף את הקבועים $0,1$. בלעדיהם $f$ לא מספיקה, כי היא שומרת 1:
  $$f(1,1,1)=1'+1\cdot1=1$$
  לכן כל מעגל שבנוי רק מ‑$f$ ומשתנים מחזיר 1 כשכל הכניסות הן 1, ו‑Not לא ניתנת למימוש.

רוצה שאוסיף את זה כסעיף ל‑[[פונקציות שלמות]], עם סימון שזה לא מהתרגול?
[Timestamp: 2026/11/24 17:21:30]

**user**: תסביר את כלל האצבע פה למטה

<!-- copilot-image:121ef686baed7ab3386d18230ba0a752329f0ae05b48ee69ee251474e105e60d -->
![[copilot-image-121ef686baed7ab3386d18230ba0a752329f0ae05b48ee69ee251474e105e60d.png]]
<!-- /copilot-image -->
[Timestamp: 2026/11/24 18:12:50]

**ai**: # כלל האצבע: הצבת אותו משתנה בכל הכניסות

### מה עושים
מגדירים פונקציה של משתנה אחד: מציבים את אותו משתנה $x$ בכל הכניסות של $f$.
$$g(x)=f(x,x,\dots,x)$$
יש רק 4 פונקציות של משתנה אחד: $0$, $1$, $x$, $x'$. אם $g$ יצאה משהו שאינו $x'$, אז $f$ **אינה שלמה** (בלי קבועים).

### למה זה עובד
$g(x)=x'$ פירושו בדיוק $g(0)=1$ **וגם** $g(1)=0$. לכן אם $g\ne x'$, מתקיים לפחות אחד מהשניים:
- $f(0,\dots,0)=0$, כלומר $f$ **שומרת 0**.
- $f(1,\dots,1)=1$, כלומר $f$ **שומרת 1**.

נניח ש‑$f$ שומרת 0. אז **כל** מעגל שבנוי רק מ‑$f$ ומהמשתנים שומר 0. מוכיחים את זה באינדוקציה על מבנה המעגל:
- **בסיס:** משתנה בודד $x$ שווה 0 כשכל הכניסות הן 0.
- **צעד:** אם כל הכניסות של שער $f$ הן מעגלים שמחזירים 0 על הקלט $0,\dots,0$, אז השער מקבל $f(0,\dots,0)=0$.

לעומת זאת Not לא שומרת 0, כי $0'=1$. לכן אי אפשר לבנות Not, ו‑$f$ אינה שלמה. המקרה של שמירת 1 זהה.

### "ללא עזר של קבועים"
הכלל מניח שיש רק משתנים. אם מותר להציב קבוע, האינדוקציה נשברת: קבוע 1 הוא מעגל שלא שומר 0. מכאן גם התשובה לשאלה איזה קבוע להוסיף: קבוע ששובר את התכונש ש‑$f$ שומרת.
- אם $f$ שומרת 0, צריך את הקבוע $1$.
- אם $f$ שומרת 1, צריך את הקבוע $0$.

### זה כלל בכיוון אחד בלבד
- אם $g\ne x'$, אז בוודאות $f$ לא שלמה.
- אם $g=x'$, הכלל **לא אומר כלום**. למשל ל‑$f(x,y)=x'$ יש $f(x,x)=x'$, והיא בכל זאת לא שלמה: אפשר לבנות ממנה רק $x$ ו‑$x'$, אף פעם לא And. במקרה כזה צריך לבדוק אחרת, למשל לנסות לבנות Not ו‑And בעזרת הצבות של משתנים.

### הפעלת הכלל על סעיפים ב׳ ו‑ג׳ (רק ההצבה)
- **ב׳:** $f(x,x,x)=x'+x\cdot x'=x'$. הכלל לא שולל שלמות, וצריך לבדוק בדרך אחרת.
- **ג׳:** $f(x,x)=(x+x')'=1'=0$. זה לא $x'$, ולכן $f$ אינה שלמה לבד. היא שומרת 0, כי $f(0,0)=0$, ולכן הקבוע שכדאי לנסות להוסיף הוא $1$.

עצרתי בהצבה עצמה. אם תרצה, אפשר לעבור יחד על ההשלמה של ב׳ ו‑ג׳: למצוא בעזרת קבוע איך לבנות Not ו‑And.
[Timestamp: 2026/11/24 18:12:50]

**user**: why the {} dont show
[Timestamp: 2026/11/24 18:21:09]

**ai**: Inside `$...$`, the braces `{` and `}` don't print. LaTeX uses them only to group things, like `x^{10}`. So `${+,'}$` showed just `+,'`. To print a brace you escape it with a backslash: `\{` and `\}`.

I changed line 3 of [[ex 4]] to:

```
$\{+,{}'\}$
```

The `{}` before `'` gives the prime an empty base to attach to. Without it, the `'` sticks to the comma and the spacing looks odd.
[Timestamp: 2026/11/24 18:21:09]