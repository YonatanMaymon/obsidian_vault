**העמסה** (overloading) היא הגדרה של כמה מתודות (או בנאים) באותה מחלקה עם אותו שם וחתימות שונות: מספר או טיפוסי פרמטרים שונים, אבל **לא** טיפוס החזרה שונה.

### למה
- **נוחות:** שם אחד אינטואיטיבי לאותה פעולה על טיפוסים שונים, במקום max_double, max_long…
- **ערכי ברירת מחדל:** כמו `def func(x, y=1)` ב‑Python: מעמיסים `func(int x)` שקוראת ל‑`func(x, 1)`.
- **תאימות לאחור:** מוסיפים חתימה חדשה בלי לשבור קוראים של הישנה.

### איך הקומפיילר בוחר
```java
public static double max(double x, double y) { ... }
public static long   max(long   x, long   y) { ... }

max(1L,   1L)    → max(long,   long)    ✓exact
max(1.0,  1.0)   → max(double, double)  ✓exact
max(1L,   1.0)   → max(double, double)  widening: long→double
max(1,    1)     → max(long,   long)    widening: int→long
```
- הקומפיילר בוחר את החתימה **הספציפית ביותר** שמתאימה.
- אם אין התאמה מדויקת, הוא מנסה המרות הרחבה (widening, כמעט בלי איבוד מידע).
- שתי התאמות טובות באותה מידה (עמימות) הן שגיאת קומפילציה.
- טיפוס ההחזרה אינו חלק מהחתימה.

### העמסה בלי שכפול קוד
שכפול קוד הוא אחד הדברים הגרועים בתוכנה: כל תיקון עתידי צריך להיעשות בכמה מקומות. לכן הגרסה הפשוטה מאצילה לגרסה המלאה:
```java
// Full version.  all logic lives here
public static int compute(int x, int base) { ... }

// Backward-compatible shorthand. Zero duplication!
public static int compute(int x) {
    return compute(x, 10);   // default base = 10
}
```

### Varargs
`...` מאפשר מספר משתנה של ארגומנטים. Java יוצרת מערך מאחורי הקלעים:
```java
public static double average(double... args) {
    double sum = 0.0;
    for (double d : args) sum += d;
    return sum / args.length;
}
average(1.0, 2.0, 3.0);            // 3 separate arguments
average(new double[]{1.0, 2.0});   // explicit array
```
- פרמטר vararg חייב להיות **האחרון** ברשימה.
- בתוך המתודה, args הוא מערך רגיל.

### העמסה וירושה
כשהפרמטרים הם טיפוסים מהיררכיית [[ירושה (Inheritance)|ירושה]], הבחירה נעשית לפי ה**טיפוס הסטטי** של הארגומנטים, בזמן קומפילציה:
```java
overloaded(Rectangle        x) {…}
overloaded(ColoredRectangle x) {…}

Rectangle         r = new ColoredRectangle ();
ColoredRectangle cr = new ColoredRectangle ();
overloaded(r);  // we must use the more general method
overloaded(cr); // The more specific method applies
```

- **עמימות:** עם `overTheTop(Rectangle x, ColoredRectangle y)` ו‑`overTheTop(ColoredRectangle x, Rectangle y)`, הקריאה `overTheTop(a, b)` כששניהם ColoredRectangle מתאימה לשתי החתימות באותה מידה, והקומפיילר לא יכול להכריע.

##### המלכודת של B ו‑S
```java
class B {
    overloaded(Rectangle        x) {…}
}
class S extends B {
    overloaded(Rectangle        x) {…} // override
    overloaded(ColoredRectangle x) {…} // overload but no override!
}

S o = new S();
ColoredRectangle cr = ...
o.overloaded( cr );   // S.overloaded(ColoredRectangle)
B p = o; //upcast
p.overloaded( cr );   // S.overloaded(Rectangle)
```
- הקומפיילר בוחר חתימה לפי הטיפוס הסטטי של ההפניה. הטיפוס הסטטי של p הוא B, וב‑B יש רק חתימה אחת שמתאימה: `overloaded(Rectangle)`.
- בזמן ריצה ה‑JVM מחפש את `overloaded(Rectangle)` ב‑[[פולימורפיזם#VTable|VTable]] של S, ולכן נקראת `S.overloaded(Rectangle x)`. גם `((B) o).overloaded(cr)` מתנהג כך.

**דריסה** (overriding) נפתרת לפי הטיפוס האמיתי של האובייקט בזמן ריצה, ו**העמסה** לפי טיפוס ההפניה בזמן קומפילציה. בלבול בין השתיים מוביל להתנהגות לא צפויה. לכן העמסה על טיפוסים מהיררכיה שבירה, ועדיף פולימורפיזם.
