**מטמון רב-רמתי** (multi-level cache) הוא שרשרת של כמה רמות [[זיכרון מטמון (Cache)|cache]]: החטאה ב‑L1 הולכת ל‑L2, ורק החטאה ב‑L2 הולכת לזיכרון הראשי.

### הרעיון
- L2 גדול יותר מ‑L1, ולכן מחטיא פחות, אבל איטי יותר.
- התפקיד של L2 הוא להקטין את ה‑miss penalty של L1.

### נוסחה
ה‑miss penalty של L1 הוא ה‑[[זמן גישה ממוצע לזיכרון (AMAT)|AMAT]] של L2:

$$
\begin{aligned}
\text{AMAT} &= \text{Hit Time}_{L1} + \text{Miss Rate}_{L1} \cdot \text{Miss Penalty}_{L1} \\
\text{Miss Penalty}_{L1} &= \text{Hit Time}_{L2} + \text{Miss Rate}_{L2} \cdot \text{Miss Penalty}_{L2}
\end{aligned}
$$

### דוגמה
| | **Hit Time** | **Miss Rate** | **Miss Penalty** |
|---|---|---|---|
| **L1** | 4 clk | 8% | ? |
| **L2** | 8 clk | 3% | 200 clk |

| | **Miss Penalty של L1** | **AMAT** |
|---|---|---|
| **בלי L2** | 200 clk | $4 + 0.08 \cdot 200 = 20$ clk |
| **עם L2** | $8 + 0.03 \cdot 200 = 14$ clk | $4 + 0.08 \cdot 14 = 5.12$ clk |

### ראו גם
- ארגון הרמות (L1 מפוצל, L2 ו‑L3 מאוחדים, LLC משותף): [[היררכיית זיכרון (Memory Hierarchy)#המבנה]].
- היחס בין התוכן של הרמות: [[מטמון Inclusive ו-Exclusive]].
