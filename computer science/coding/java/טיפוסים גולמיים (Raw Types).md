**טיפוס גולמי** (raw type) הוא שימוש במחלקה [[Generics|גנרית]] בלי פרמטר טיפוס, למשל `List` במקום `List<String>`. הוא נשאר בשפה רק לתאימות עם קוד שנכתב לפני Generics.

טיפוס גולמי מכבה את בדיקות הקומפיילר. שגיאת טיפוס עוברת קומפילציה ומתגלה רק בזמן ריצה, במקום אחר מזה שבו נוצרה:
```java
public static void main(String[] args) {
    List<String> strLst = new ArrayList<>();
    appendNewObject(strLst);
    for (String s : strLst) {        // ClassCastException
        System.out.println(s);
    }
}

public static void appendNewObject(List lst) {
    lst.add(new Object());           // compiles: raw type, no checks
}
```
הלולאה ממירה כל איבר ל‑String, אבל ברשימה כבר יש Object.

### מה כותבים במקום
- **כלל:** לא משתמשים בטיפוסים גולמיים בקוד חדש, אלא בטיפוס המוכלל או ב‑[[ג'וקרים (Wildcards)|ג'וקר]].
- הקומפיילר מזהיר על טיפוס גולמי. כדי להחליף `List` בפונקציה שמקבלת רשימה מכל טיפוס, `List<Object>` לא מתאים, כי `List<String>` אינו `List<Object>` ([[וריאנטיות (Variance)]]). הטיפוס הנכון הוא `List<?>`.
