**ממשק** (interface) הוא מבנה תחבירי שמגדיר טיפוס עם שם, ומכיל חתימות של מתודות ציבוריות בלי מימוש: **חוזה** בין ה‑supplier ל‑client. הוא מאפשר [[פולימורפיזם]].

### Client ו‑Supplier
- **Supplier:** המתודה או המחלקה שנקראת. אחראית לספק את ההתנהגות שהובטחה.
- **Client:** הקורא. אחראי לקיים את תנאי הקדם (ראו [[חוזים (Design by Contract)]]).
- הם יכולים להיכתב ע"י אנשים שונים בזמנים שונים, והחוזה מגשר ביניהם.

### מה ממשק נותן
- רשימת חתימות ציבוריות מופשטות (מאז Java 8 מותרות גם מתודות default ו‑static).
- הקומפיילר אוכף אותו, כך שהעקביות מובטחת בזמן קומפילציה.
- קוד ה‑client תלוי רק בממשק ולא במימוש. ה‑supplier חופשי לממש איך שהוא רוצה. כך מתקבלת הפרדה (decoupling) בין מודולים.

```java
public interface MyInterface {
    // Abstract methods (can be implicitly public abstract)
    void func1();
    public abstract float func2(int y);
    // Default method (Java 8+) — has implementation
    default void log() { ... }
}
```

| **ממשק יכול להכיל** | **ממשק לא יכול להכיל** |
| --- | --- |
| חתימות מופשטות (public) | שדות מופע |
| מתודות default עם גוף (Java 8+) | בנאים |
| מתודות static עם גוף (Java 8+) | שדות שאינם final או static |
| מתודות עזר private (Java 9+) | |
| קבועים public static final | |

### דוגמה: IPoint
המחלקה Rectangle שומרת שתי פינות. במקום CartesianPoint קונקרטי היא משתמשת בממשק, ולכן עובדת עם כל סוג של נקודה, גם כזה שלא ידוע מראש:
```java
public interface IPoint {
    double x();          // x-coordinate
    double y();          // y-coordinate
    double rho();        // distance from origin
    double theta();      // angle from x-axis
    double distance(IPoint other);
    IPoint reflect(Axis ax);   // reflection over X/Y axis  ← producer
    void translate(double dx, double dy);  // ← command
    String toString();
}
```
- **CartesianPoint implements IPoint** שומרת x, y ומחשבת rho ו‑theta.
- **PolarPoint implements IPoint** שומרת r, theta ומחשבת x, y. היא מוסיפה גם `toDegreeString()`, שאינה חלק מ‑IPoint.
- Rectangle עם שדות מטיפוס IPoint היא **client** של הממשק.

### הפניות מטיפוס ממשק
```java
// Variable type = IPoint  (interface)
// Object type  = PolarPoint  (concrete class)
IPoint p = new PolarPoint(Math.sqrt(2), Math.PI/6);
p.translate(1.0, 1.0);    // OK — translate() is in IPoint
// p.toDegreeString();     // COMPILE ERROR — not in IPoint
```
- אפשר לקרוא רק למתודות שמוגדרות בטיפוס המוצהר (IPoint). איזו מתודה רצה בפועל נקבע בזמן ריצה.
- מחלקה קונקרטית ← ממשק: ✔ (upcasting).
- ממשק ← מחלקה קונקרטית: ✘ בלי cast. `PolarPoint q = p;` לא מתקמפל.
- אי אפשר ליצור מופע של ממשק: `new IPoint(…)` לא חוקי.

### כמה ממשקים
מחלקה יכולה לממש כמה ממשקים. למשל הממשק המובנה `Comparable<T>` (עם `int compareTo(T other)`) משמש למיון:
```java
public class CartesianPoint implements IPoint, Comparable<CartesianPoint> {
    @Override
    public int compareTo(CartesianPoint other) {
        int cmp = Double.compare(this.rho(), other.rho());
        return cmp != 0 ? cmp : Double.compare(this.theta(), other.theta());
    }
}
Arrays.sort(points);   // works because CartesianPoint implements Comparable
```

### ירושה בין ממשקים
- ממשק יכול לרשת מממשק אחר, ובניגוד למחלקות, **מכמה** ממשקים.
- מחלקה שמממשת ממשק חייבת לממש את כל המתודות שלו ושל כל אבותיו.
- למשל IBoundedList, IUnBoundedList ו‑ISumList יורשים כולם מ‑IList.

**Collection Interfaces (חלקי):**

![[Collection interfaces.excalidraw]]

להשוואה בין ממשק למחלקה מופשטת ראו [[מחלקות מופשטות (Abstract Classes)#ממשק מול מחלקה מופשטת]].
