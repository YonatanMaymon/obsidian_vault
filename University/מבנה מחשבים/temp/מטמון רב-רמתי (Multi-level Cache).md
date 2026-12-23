**מטמון רב-רמתי** (multi-level cache) הוא שרשרת של כמה רמות [[זיכרון מטמון (Cache)|cache]] (L1, L2, …): בהחטאה ב‑L1 ניגשים ל‑L2 במקום לזיכרון הראשי.

- ב‑L1: $\text{AMAT}\approx\text{Hit Time}_{L1}+\text{Miss Rate}_{L1}\cdot\text{Miss Penalty}_{L1}$ ([[זמן גישה ממוצע לזיכרון (AMAT)|AMAT]]).
- L2 מקטין את ה‑miss penalty של L1, כי הוא חוסך גישות לזיכרון הראשי.
- L2 גדול יותר (hit rate טוב יותר), אבל זמן הגישה שלו ארוך יותר.

ה‑miss penalty של L1 הוא זמן הגישה הממוצע ל‑L2:

$$
\text{Miss Penalty}_{L1}\approx\text{Hit Time}_{L2}+\text{Miss Rate}_{L2}\cdot\text{Miss Penalty}_{L2}
$$

**למשל:** Hit Time של 4 clk ב‑L1 ו‑8 clk ב‑L2, Miss Rate של 8% ב‑L1 ו‑3% ב‑L2, ו‑Miss Penalty של 200 clk ב‑L2:
- בלי L2: $\text{AMAT}_{L1}\approx4+0.08\cdot200=20$ clk.
- עם L2: $\text{Miss Penalty}_{L1}\approx8+0.03\cdot200=14$ clk, ולכן $\text{AMAT}_{L1}\approx4+0.08\cdot14=5.12$ clk.

### ראו גם
- הארגון הטיפוסי של הרמות (L1 מפוצל, L2 ו‑L3 מאוחדים, LLC משותף): [[היררכיית זיכרון (Memory Hierarchy)#המבנה]].
- היחס בין התוכן של הרמות: [[מטמון Inclusive ו-Exclusive]].
