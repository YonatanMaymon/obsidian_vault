**התנהגות חריגה** (exceptional behavior) היא חלק אינטגרלי מהפונקציונליות של המערכת. לכן [[בדיקות תוכנה|בדיקות]] צריכות לבדוק במפורש לא רק את ה‑happy path, אלא גם שהקוד זורק את ה‑[[חריגות (Exceptions)|חריגה]] הנכונה. ב‑JUnit עושים את זה עם `assertThrows`.

### assertThrows
```java
@Test
void divisionByZeroThrowsException() {
    Calculator calc = new Calculator();
    ArithmeticException ex = assertThrows(
        ArithmeticException.class,
        () -> calc.divide(10, 0)
    );
    assertEquals("/ by zero", ex.getMessage());
}
```
- הפרמטר הראשון הוא טיפוס החריגה הצפויה, והשני הוא הקוד להרצה, כ[[ביטוי Lambda|ביטוי lambda]] (`() -> ...`).
- `assertThrows` מוודאת שהקוד זורק חריגה מהטיפוס הזה ומחזירה אותה, וכך אפשר לבדוק גם את ההודעה שלה.
- **יתרונות:** קצר יותר, כוונה ברורה יותר, פחות מועד לטעויות, אבחון טוב יותר ותחזוקה קלה יותר. הרעיון: להשתמש ביכולות של JUnit כדי לבטא את ההתנהגות ישירות.

### תפיסת חריגה ידנית
```java
@Test
void divisionByZeroTest() {
    Calculator calc = new Calculator();
    try {
        calc.divide(10, 0);
        fail("Expected exception");
    } catch (ArithmeticException e) {
        assertEquals("/ by zero", e.getMessage());
    }
}
```
זה **test smell**: הקוד ארוך ועמוס, הכוונה קשה לקריאה, קל לממש אותו לא נכון, ולוגיקת הבדיקה מתערבבת עם בקרת זרימה. הבדיקה נעשית פחות אמינה וקשה יותר לתחזוקה. שתי טעויות נפוצות:
- **שכחת `fail()`:** הבדיקה עוברת גם אם לא נזרקה חריגה.
- **catch רחב מדי** (`catch (Exception e)`): עלול להסתיר בטעות באגים שאינם קשורים.
