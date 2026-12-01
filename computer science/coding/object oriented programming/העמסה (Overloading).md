**העמסה** (overloading) היא הגדרה של כמה מתודות (או בנאים) באותה מחלקה עם אותו שם וחתימות שונות: מספר או טיפוסי פרמטרים שונים, אבל **לא** טיפוס החזרה שונה.

### למה
- **נוחות:** שם אחד לאותה פעולה על טיפוסים שונים, במקום max_double, max_long…
- **ערכי ברירת מחדל:** במקום `def f(x, y=1)` של Python, מעמיסים `f(int x)` שקוראת ל‑`f(x, 1)`.
- **תאימות לאחור:** מוסיפים חתימה חדשה בלי לשבור קוראים של הישנה.

הגרסה הקצרה תמיד **מאצילה** לגרסה המלאה, כדי שהלוגיקה תהיה במקום אחד.

### איך הקומפיילר בוחר
```java
public static double max(double x, double y) { ... }
public static long   max(long   x, long   y) { ... }

max(1L,  1.0)   → max(double, double)  widening: long→double
max(1,   1)     → max(long,   long)    widening: int→long
```
- הבחירה נעשית **בזמן קומפילציה**: החתימה **הספציפית ביותר** שמתאימה.
- אם אין התאמה מדויקת, הקומפיילר מנסה המרות הרחבה (widening).
- שתי התאמות טובות באותה מידה (עמימות) הן שגיאת קומפילציה.

### Varargs
`...` מאפשר מספר משתנה של ארגומנטים, ו‑Java יוצרת מהם מערך:
```java
public static double average(double... args) { ... }
average(1.0, 2.0, 3.0);
```
פרמטר vararg חייב להיות **האחרון** ברשימה.

### העמסה וירושה
הבחירה בין העמסות נעשית לפי ה**טיפוס הסטטי** של הארגומנטים ושל ההפניה, ולא לפי הטיפוס האמיתי:
```java
class B {
    void f(Rectangle x)        {…}
}
class S extends B {
    void f(Rectangle x)        {…} // override
    void f(ColoredRectangle x) {…} // overload, not override!
}

ColoredRectangle cr = ...;
S o = new S();
o.f(cr);   // S.f(ColoredRectangle)
B p = o;
p.f(cr);   // S.f(Rectangle)
```
- הטיפוס הסטטי של p הוא B, וב‑B יש רק `f(Rectangle)`, ולכן הקומפיילר בוחר את החתימה הזו.
- בזמן ריצה ה‑JVM מחפש את `f(Rectangle)` ב‑[[פולימורפיזם#VTable|VTable]] של S, ולכן רצה `S.f(Rectangle)`.

**דריסה** (overriding) נפתרת לפי הטיפוס האמיתי בזמן ריצה, ו**העמסה** לפי הטיפוס הסטטי בזמן קומפילציה. לכן העמסה על טיפוסים מאותה היררכיה שבירה, ועדיף [[פולימורפיזם]].
