**חלוקת הכתובת במטמון** היא הפירוק של כתובת ל‑tag, set ו‑offset, שקובע באיזה set ב‑[[זיכרון מטמון (Cache)|cache]] שורה נמצאת ואיך מזהים אותה שם.

### השדות
| <span class="ltr-table"></span>**Tag** | **Set** | **Offset** |
| --- | --- | --- |
| ביטים $[31:Y]$ | ביטים $[Y-1:X]$ | ביטים $[X-1:0]$ |
| מזהה את השורה | מספר ה‑set | מספר הבית בשורה |

$$
\begin{aligned}
X &= \log_2(\text{block size}) \\
Y &= \log_2(\text{cache size}/N)
\end{aligned}
$$

- $N$ הוא מספר ה‑ways ([[מטמון אסוציאטיבי לקבוצות (Set Associative Cache)|cache אסוציאטיבי לקבוצות]]).
- ב‑[[מטמון במיפוי ישיר (Direct Mapped Cache)|מיפוי ישיר]] $N=1$.
- ב‑[[מטמון אסוציאטיבי מלא (Fully Associative Cache)|cache אסוציאטיבי מלא]] $Y=X$: אין set, והכול מעל ה‑offset הוא tag.

### פריסת הזיכרון
![[Cache memory slices.excalidraw]]

- הזיכרון מחולק ל‑**פרוסות** בגודל way, כלומר $\text{cache size}/N$.
- ה‑tag הוא מספר הפרוסה, וה‑set הוא מספר השורה בתוך הפרוסה.
- שורות באותו מקום בפרוסות שונות ממופות לאותו set ולכן מתנגשות ([[סוגי החטאות במטמון#Conflict|conflict]]).

### דוגמה
cache של 32KB, 8 ways ושורה של 64B:

| **שדה** | **חישוב** | **ביטים** |
| --- | --- | --- |
| Offset | $\log_2 64 = 6$ | $[5:0]$ |
| Set | $32\text{KB}/8/64\text{B} = 64$ sets | $[11:6]$ |
| Tag | השאר | $[31:12]$ |

כשה‑set וה‑offset בתוך ה‑page offset, אפשר לגשת ל‑cache במקביל ל‑TLB: [[גישה חופפת ל-TLB ולמטמון]].
