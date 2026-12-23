**Generics** מאפשרים להגדיר מחלקה עם **משתנה טיפוס** `T`, כדי לכתוב קוד אחד שעובד עם כל טיפוס בלי לשכפל אותו.

### מוטיבציה
בלי Generics יש שתי דרכים לכתוב מבנה נתונים לכמה טיפוסים, ולשתיהן יש מחיר.

**שכפול קוד:** רשימה מקושרת של int (IntCell) מחזיקה ערך והפניה לתא הבא. רשימה של String או char הייתה משכפלת את כל הלוגיקה, ורק הטיפוס היה שונה.

![[IntCell linked list.excalidraw]]

**אחסון Object:** מחלקה אחת ששומרת `Object` לא יודעת מה הטיפוס. הלקוח חייב להמיר, והמרה שגויה נכשלת רק בזמן ריצה:
```java
Stack s = new FCStack(5);
s.push("hello");
s.push(new Integer(4));        // compiles!
String t = (String) s.top();   // ClassCastException at runtime
```

עם Generics הטיפוס הוא חלק מההצהרה, אין צורך בהמרה, וטיפוס שגוי נדחה כבר בזמן קומפילציה:
```java
Stack<String> s = new FCStack<>(5);
s.push(new Integer(4));        // compile error
String t = s.top();            // no cast needed
```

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
- הקומפיילר בודק את השימושים ב‑T מול הטיפוס הקונקרטי, ואז מוחק את T ומוסיף המרות: [[מחיקת טיפוסים (Type Erasure)]].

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

### חסם עליון
`T extends X` מגביל את T ל‑X או לתת-טיפוס שלו, וכך אפשר לקרוא בתוך המחלקה למתודות של X בלי המרה. כותבים `extends` גם כש‑X הוא ממשק.
```java
class MySortedSet<T extends Comparable<T>> {
    T elem1, elem2;
    boolean isOrdered() {
        return elem1.compareTo(elem2) <= 0;
    }
}
```

ראו גם [[מתודות גנריות]], [[ג'וקרים (Wildcards)]], [[וריאנטיות (Variance)]], [[טיפוסים גולמיים (Raw Types)]] ו‑[[הסקת טיפוסים (Type Inference)]].
