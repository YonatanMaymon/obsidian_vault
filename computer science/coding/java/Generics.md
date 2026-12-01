**Generics** מאפשרים להגדיר מחלקה עם **משתנה טיפוס** `T`, כדי לכתוב קוד אחד שעובד עם כל טיפוס בלי לשכפל אותו.

### מוטיבציה
רשימה מקושרת של int (IntCell) מחזיקה ערך והפניה לתא הבא. רשימה של String או char הייתה משכפלת את כל הלוגיקה, ורק הטיפוס היה שונה.

![[IntCell linked list.excalidraw]]

### הרעיון
1. **הגדרה:** מצהירים על משתנה טיפוס בכותרת המחלקה: `class Cell<T>`.
2. **שימוש:** כותבים T בכל מקום שהיה int: `private T cont;`.
3. **יצירת מופע:** נותנים טיפוס קונקרטי: `new Cell<String>("hi", null)`.

```java
public class Cell<T> {
    private T cont;
    private Cell<T> next;
    public Cell(T cont, Cell<T> next) { this.cont = cont; this.next = next; }
    public T getCont() { return cont; }
    public Cell<T> getNext() { return next; }
}
```
- משתנה הטיפוס הוא כמו פרמטר פורמלי, והטיפוס הקונקרטי (String) הוא הארגומנט.
- נהוג לקרוא למשתני טיפוס באות גדולה אחת: T, E, K, V.
- **Type erasure:** הקומפיילר בודק את הטיפוסים ואז מוחק אותם: T הופך ל‑Object ומוכנסות המרות. לכן בזמן ריצה אין מידע על T.

### טיפוסי עטיפה ו‑Autoboxing
משתנה טיפוס חייב להיות טיפוס הפניה: לא `Cell<int>` אלא `Cell<Integer>`. לכל פרימיטיבי יש **מחלקת עטיפה** (wrapper): Integer ל‑int, Character ל‑char, Double ל‑double, Boolean ל‑boolean.

**Autoboxing:** Java ממירה אוטומטית בין פרימיטיבי לעטיפה.
```java
Integer i = 0;   // autoboxing:   int → Integer
int n = i;       // unboxing:     Integer → int
Cell<Integer> x = new Cell<>(5, null);
```

### הסתרת המימוש
Cell הוא פרט מימוש. את הרשימה חושפים דרך מחלקה ציבורית `MyList<T>` שמחזיקה `Cell<T> head`, כך שלקוחות לא נוגעים בתאים ישירות. אפשר גם להגדיר את Cell כמחלקה מקוננת private בתוך MyList.
