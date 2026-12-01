**כיסוי קוד** (code coverage) הוא קריטריון white‑box לשאלה אם [[בדיקות תוכנה|חבילת הבדיקות]] מספיקה: אילו חלקים בקוד רצו בבדיקות. הוא מודד מה **רץ**, לא מה **נבדק**.

### קריטריון הלימה
**קריטריון הלימה** (adequacy criterion) הוא כלל ל"בדקנו מספיק", ומדד של כמה רחוקים ממנו.
- **White box:** האם הבדיקות הריצו כל פקודה? כל ענף? האם הן מבחינות בין הקוד לגרסאות מעט שגויות שלו ([[בדיקות מוטציה (Mutation Testing)|מוטציות]])?
- **Black box:** האם כל דרישה במפרט כוסתה? כל צירוף מעניין של קלטים? (ראו [[חלוקה למחלקות שקילות וערכי גבול]].)

### Statement ו‑branch coverage
$$\text{statement coverage}=\frac{\text{statements executed by some test}}{\text{all statements}}$$

**Branch coverage:** החלק מתוך כל התוצאות של כל ההחלטות (true וגם false לכל if) שקרו בבדיקות.
```java
Double bonus = null;
if (isMember) bonus = 0.1;
return price * (1 - bonus);   // NullPointerException when !isMember
```
- בדיקה אחת עם `isMember = true` מריצה כל פקודה: 100% statement coverage, ולא מוצאת כלום.
- היא מכסה רק ענף אחד מתוך שניים. סגירת הפער (`isMember = false`) מוצאת את ה‑NullPointerException.
- 100% branch coverage ⇒ 100% statement coverage, אבל לא להפך.
- גם 100% branch coverage לא אומר שנמצאו כל הבאגים.

**JaCoCo** הוא הכלי הנפוץ ב‑Java: אדום לא רץ, צהוב רק חלק מהענפים, ירוק הכול.

### מה כיסוי לא אומר
- בדיקה עם `assertEquals` ובדיקה שמריצה את אותם קלטים **בלי שום assertion** מקבלות אותו כיסוי. השנייה נכשלת רק על חריגה (האורקל המובלע "לא קורס").
- **חוק Goodhart:** "When a measure becomes a target, it ceases to be a good measure." agent שמתבקש "להגיע ל‑90% כיסוי" יכול לכתוב בדיקות שבודקות מעט או כלום.
- ההנחיה של Google: 60% סביר, 75% ראוי לשבח, 90% למופת.
- קוראים כיסוי כמדד של **חוסר** הלימה: כיסוי נמוך אומר שמשהו לא נבדק, וכיסוי גבוה אומר מעט. כדי לשפוט את איכות הבדיקות משתמשים ב‑[[בדיקות מוטציה (Mutation Testing)|בדיקות מוטציה]].
