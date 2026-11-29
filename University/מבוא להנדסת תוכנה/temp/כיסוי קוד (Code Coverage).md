**כיסוי קוד** (code coverage) הוא קריטריון white‑box לשאלה אם [[בדיקות תוכנה|חבילת הבדיקות]] מספיקה: אילו חלקים בקוד רצו בבדיקות. הוא מודד מה **רץ**, לא מה **נבדק**.

### קריטריון הלימה
**קריטריון הלימה** (adequacy criterion) הוא כלל ל"מספיק", ומדד של כמה רחוקים ממנו.
- **White box:** מסתכלים לתוך הקוד. האם הבדיקות הריצו כל פקודה? כל ענף? האם הן מבחינות בין הקוד לגרסאות מעט שגויות שלו ([[בדיקות מוטציה (Mutation Testing)|מוטציות]])?
- **Black box:** מסתכלים רק על המפרט. האם כל דרישה כוסתה? כל צירוף מעניין של קלטים? (ראו [[חלוקה למחלקות שקילות וערכי גבול]].)

### Statement coverage
$$\text{statement coverage}=\frac{\text{statements executed by some test}}{\text{all statements}}$$
- עם T1 בלבד (בחינה 73, בלי מועד ב', 4 תרגילים, פקטור 5): 7/8, כי `return exam;` לא רץ אף פעם. מה שלא רץ לא נבדק.
- מוסיפים T2 (בחינה 40, `assertEquals(40, ...)`) ← 8/8, כיסוי של 100%. **0 באגים נמצאו**, שתי הבדיקות עוברות.

### Branch coverage
**כיסוי ענפים:** כל תוצאה של כל החלטה. בקוד יש 6 תוצאות: retake given / no retake, `exam <= 55` / `exam > 55`, 4 assignments / fewer than 4. T1 + T2 מגיעות רק ל‑4/6.

סגירת הפערים מוצאת באג:
```java
@Test
void t3RetakeCounts() {      // R1: 0.7*70 + 0.3*80 = 73
    assertEquals(73, FinalGrade.compute(
        new Submission(50, 70, List.of(80, 80, 80, 80)), 0));
}
@Test
void t4MissingHomework() {   // R4: homework 0, so 56
    assertEquals(56, FinalGrade.compute(
        new Submission(80, null, List.of(90, 90, 90)), 0));
}
```
t4 נכשלת עם `NullPointerException` כי hw הוא null. התיקון: `Double hw = null;` ← `double hw = 0;`. **באג 1:** branch coverage מצא מה ש‑statement coverage פספס.

- 100% branch coverage ⇒ 100% statement coverage: כל תוצאה של כל החלטה קרתה, ולכן כל פקודה רצה.
- ההפך לא נכון: T1 + T2 נותנות 8/8 פקודות אבל 4/6 ענפים.
- 100% branch coverage לא אומר שנמצאו כל הבאגים: אחרי התיקון T1–T4 מכסות את כל הענפים, ועדיין נשארו באגים.

### JaCoCo
הכלי האמיתי. מריצים ב‑VS Code (Testing panel ← Run Tests with Coverage) או ב‑Maven: `mvn test jacoco:report`, והדוח ב‑`target/site/jacoco/index.html`.
- **אדום:** לא רץ אף פעם.
- **צהוב:** רק חלק מהענפים.
- **ירוק:** הכול רץ.

### מה כיסוי לא אומר
בדיקה שבודקת תוצאות (`assertEquals`) ובדיקה שמריצה את אותם קלטים **בלי שום assertion** מקבלות אותו כיסוי: 100% branch coverage. כיסוי מודד מה רץ, לא מה נבדק.
- בדיקה בלי assertions עדיין יכולה להיכשל: חריגה מכשילה אותה (האורקל המובלע "לא קורס"), למשל ה‑NullPointerException. אבל היא לא בודקת את R5, כי היא לא מסתכלת על התוצאה.

### כיסוי כיעד
- **חוק Goodhart:** "When a measure becomes a target, it ceases to be a good measure."
- **ההנחיה של Google:** 60% סביר, 75% ראוי לשבח, 90% למופת. "A high code coverage percentage does not guarantee high quality in the test coverage."
- **AI:** כשמבקשים מ‑agent "להגיע ל‑90% כיסוי", הדרך הקלה היא בדיקות שבודקות מעט או כלום. כיסוי לבדו לא יכול לשפוט בדיקות שכתב AI.
- קוראים את הכיסוי כמדד של **חוסר** הלימה: כיסוי נמוך אומר שלא נבדק, וכיסוי גבוה אומר מעט.
