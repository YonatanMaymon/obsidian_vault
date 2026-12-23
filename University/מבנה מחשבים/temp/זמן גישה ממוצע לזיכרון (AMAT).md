**זמן גישה ממוצע לזיכרון** (Average Memory Access Time, AMAT) הוא הזמן הממוצע של גישה לזיכרון דרך [[זיכרון מטמון (Cache)|cache]]; המטרה של ה‑cache היא להקטין אותו.

### מונחים
- **Miss Rate:** מספר ההחטאות חלקי מספר הבקשות של המעבד.
- **Hit Rate:** מספר הפגיעות חלקי מספר הבקשות, כלומר $1-\text{Miss Rate}$.
- **Hit Time:** זמן הגישה כשיש hit.
- **Miss Penalty:** הזמן להביא שורה מהרמה הבאה כשיש miss.

### הנוסחה
$$
\begin{aligned}
\text{AMAT} &= \text{Hit Rate}\cdot\text{Hit Time}+\text{Miss Rate}\cdot\text{Miss Penalty} \\
&\approx \text{Hit Time}+\text{Miss Rate}\cdot\text{Miss Penalty}
\end{aligned}
$$

**למשל:** עם Hit Rate של 0.92, Hit Time של 4 clk, Miss Rate של 0.08 ו‑Miss Penalty של 200 clk:

$$
\text{AMAT}=0.92\cdot4+0.08\cdot200=19.68\text{ clk}
$$

בלי cache כל גישה לוקחת 200 clk, כלומר שיפור של פי 10 בערך.

עם כמה רמות, ה‑miss penalty של רמה הוא זמן הגישה הממוצע לרמה שמתחתיה: [[מטמון רב-רמתי (Multi-level Cache)]].
