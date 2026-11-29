**מחברים מהירים** מקצרים את זמן החישוב של [[חיבור וחיסור - Ripple-Carry|מחבר Ripple-Carry]], שבו ה-carry של כל ספרה תלוי ב-carry של הספרה הקודמת ולכן הזמן הוא $O(n)$.

### השהיית ה-carry
- חישוב ה-carry ב[[חצי מחבר ומחבר מלא|מחבר מלא]] דורש מעבר של 2 שערים במקרה הגרוע (AND ואחריו OR).
- ההשהיה של מחבר ripple בן $n$ ספרות היא $T\approx 2t\cdot n$, כאשר $t$ הוא ההשהיה של שער בודד.
- פתרונות: Carry-Lookahead Adder, Carry-Save Adder, Carry-Select Adder, Carry-Skip Adder, …

### Carry-Select Adder
- הבלוק הבסיסי: שני מחברי ripple-carry ו-[[מרבב (MUX)|MUX]].
- מחשבים את הסכום **באופן ספקולטיבי** פעמיים: פעם עם carry-in 0 ופעם עם carry-in 1.
- כשה-carry-in הנכון ידוע, ה-MUX בוחר את הסכום וה-carry-out הנכונים.

![[Carry-select block.excalidraw]]

- ההשהיה האופטימלית מתקבלת בגודל בלוק של $\lfloor\sqrt{N}\rfloor$.
- מחבר של 16 ביט מארבעה בלוקים של 4 ביט: הבלוק הנמוך (ביטים 0–3) הוא RCA רגיל, וה-carry-out של כל בלוק בוחר ב-MUX של הבלוק הבא. ההשהיה: 4 השהיות FA ועוד 3 השהיות MUX.

### Carry-Lookahead Adder
אפשר לחשב את ה-carry מהר יותר בעזרת פונקציות **generate** ו-**propagate**:

$$g_i=x_iy_i\qquad p_i=x_i+y_i\qquad c_{i+1}=g_i+p_ic_i$$

| <span class="ltr-table"></span>**$x_i$** | **$y_i$** | **$c_i$** | **$c_{i+1}$** | **Carry status** |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | kill |
| 0 | 0 | 1 | 0 | kill |
| 0 | 1 | 0 | 0 | propagate |
| 0 | 1 | 1 | 1 | propagate |
| 1 | 0 | 0 | 0 | propagate |
| 1 | 0 | 1 | 1 | propagate |
| 1 | 1 | 0 | 1 | generate |
| 1 | 1 | 1 | 1 | generate |

##### CLA בן 4 ספרות
פותחים את הנוסחה עד שכל $c_i$ תלוי רק ב-$g$, ב-$p$ וב-$c_0$:

$$\begin{aligned}
c_1&=g_0+p_0c_0\\
c_2&=g_1+p_1c_1\\
&=g_1+p_1g_0+p_1p_0c_0\\
c_3&=g_2+p_2c_2\\
&=g_2+p_2g_1+p_2p_1g_0+p_2p_1p_0c_0\\
c_4&=g_3+p_3c_3\\
&=g_3+p_3g_2+p_3p_2g_1\\
&\quad+p_3p_2p_1g_0+p_3p_2p_1p_0c_0
\end{aligned}$$

- כל ה-$g_i,p_i$ מחושבים במקביל בשכבה אחת של שערי AND ו-OR, ואז כל $c_i$ הוא שכבת AND ואחריה OR.
- ביט הסכום: $sum_i=x_i\oplus y_i\oplus c_i$, כאשר $c_i$ מגיע ממעגל ה-Carry-lookahead שמקבל את $x_0\dots x_{i-1}$ ו-$y_0\dots y_{i-1}$.
- שער עם הרבה כניסות ממומש כעץ של שערים עם 2 כניסות, ולכן:

$$T_{CLA}=t+2t\cdot\log_2(n+1)\approx 2t\cdot\log_2 n\qquad(\text{vs. }T_{RCA}\approx 2t\cdot n)$$
