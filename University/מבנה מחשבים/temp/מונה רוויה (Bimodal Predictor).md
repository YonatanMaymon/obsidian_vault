**מונה רוויה** (saturating counter), או **מנבא bimodal**, הוא שיטה ל[[חיזוי קפיצות דינמי]]: [[מכונת מצבים סופית (FSM)|מכונת מצבים]] עם 4 מצבים לכל branch, שזזה צעד לכיוון taken כשה‑branch נלקח (T), וצעד לכיוון not taken כשהוא לא נלקח (NT).

![[Bimodal predictor FSM.excalidraw]]

- המצבים: Strongly not taken, Weakly not taken, Weakly taken, Strongly taken.
- בשני מצבי ה‑taken חוזים T, ובשני מצבי ה‑not taken חוזים NT.
- בקצוות המונה נשאר במקומו (רוויה): T ב‑Strongly taken ו‑NT ב‑Strongly not taken לא משנים אותו.

### יתרונות וחסרונות
- **יתרונות:**
	- קטן: רק 2 ביטים לכל שורה ב‑[[BTB (Branch Target Buffer)|BTB]].
	- חוזה היטב branches עם התנהגות יציבה.
- **חסרונות:** לא חוזה טוב branches שמשנים את התוצאה לעיתים קרובות, למשל T, NT, T, NT, T, NT, …

### למה זה עובד
- branches משמשים בעיקר בלולאות: ה‑BTB לומד באיטרציות הראשונות וחוזה נכון את הבאות.
- לולאות אינן אינסופיות, ולכן פעם אחת ה‑BTB יטעה (ביציאה מהלולאה). אבל זה לא ישפיע על האיטרציה הבאה של הלולאה החיצונית, כי NT בודד מוריד את המונה רק ל‑Weakly taken.

```
do {
    do {
        // ...
    } while (inner_cond)   // inner branch
} while (outer_cond)       // outer branch
```

- ההיסטוריה של ה‑branch הפנימי: T, T, T, T, T, T, NT, T, T, T, T, T, T, NT, …
