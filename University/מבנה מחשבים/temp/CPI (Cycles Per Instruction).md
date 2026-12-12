**CPI** (Cycles Per Instruction) הוא מספר מחזורי השעון הממוצע לפקודה בתוכנית נתונה; יחד עם מספר הפקודות ואורך המחזור הוא קובע את [[שיקולי תכנון - ביצועים, עלות והספק#ביצועים (Performance)|זמן הריצה]] של התוכנית.

### מושגים
- **מחזור שעון** (Clock cycle): נמדד בננו-שניות ($1\text{ ns}=10^{-9}\text{ s}$).
- **תדר השעון** (Clock frequency): $1/\text{clock cycle}$, נמדד ב‑GHz ($10^9$ מחזורים בשנייה).
- **IC** (Instruction Count): מספר הפקודות הכולל שמתבצעות בתוכנית.
- **CPI:** מספר המחזורים הממוצע לפקודה:

$$CPI=\frac{\#\text{cycles required to execute the program}}{IC}$$

- **IPC** (Instructions Per Cycle): $IPC=1/CPI$.
- הביצועים תלויים במספר הפקודות ובקצב שבו הן מתבצעות.
- CPI ו‑IPC משמעותיים רק בהשוואה על אותו ISA עם אותו קומפיילר (ראו [[מדידת ביצועים (Benchmarks)]]).

### חישוב CPI של תוכנית
- $IC_i$: מספר הפעמים שפקודה מסוג $i$ מתבצעת בתוכנית, ולכן $IC=\sum_i IC_i$.
- $F_i=IC_i/IC$: התדירות היחסית של פקודות מסוג $i$.
- $CPI_i$: מספר המחזורים (הממוצע) לביצוע פקודה מסוג $i$, למשל $CPI_{add}=1$, $CPI_{mul}=3$.

**טענה:** ה‑CPI של תוכנית הוא הממוצע של $CPI_i$, משוקלל לפי התדירויות:

$$CPI=\sum_i CPI_i\cdot F_i$$

**הוכחה:** מספר המחזורים לביצוע התוכנית הוא $\#cyc=\sum_i CPI_i\cdot IC_i=CPI\cdot IC$, ולכן

$$\begin{aligned}
CPI&=\frac{\#cyc}{IC}=\frac{\sum_i CPI_i\cdot IC_i}{IC}\\
&=\sum_i CPI_i\cdot\frac{IC_i}{IC}=\sum_i CPI_i\cdot F_i
\end{aligned}$$

∎

### זמן ריצה (CPU Time)
**זמן ריצה** (CPU Time, Execution Time) הוא הזמן שנדרש לביצוע תוכנית:

$$\text{CPU Time}=IC\times CPI\times\text{Clock cycle}$$

המטרה היא להקטין אותו:

| **מקטינים את** | **בעזרת** |
| --- | --- |
| Clock cycle | תדר גבוה יותר (תהליך ייצור, מעגלים, μArch) |
| CPI | μArch (למשל יותר יחידות ביצוע) |
| IC | ארכיטקטורה (למשל MMX/SSE/AVX) |

- יש גם מטרות אחרות, למשל הספק מינימלי לפעולה.

##### Speedup
השיפור בין שני מימושים נמדד ע"י

$$\text{Speedup}=\frac{\text{CPU Time}_{old}}{\text{CPU Time}_{new}}$$
