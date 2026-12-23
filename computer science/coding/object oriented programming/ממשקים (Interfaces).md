**ממשק** (interface) מגדיר טיפוס עם שם שמכיל חתימות של מתודות ציבוריות בלי מימוש: **חוזה** בין ה‑supplier ל‑client. הוא מאפשר [[פולימורפיזם]].

### Client ו‑Supplier
- **Supplier:** המחלקה שמממשת. אחראית לספק את ההתנהגות שהובטחה.
- **Client:** הקוד שקורא. אחראי לקיים את תנאי הקדם (ראו [[חוזים (Design by Contract)]]).
- קוד ה‑client תלוי רק בממשק ולא במימוש, וה‑supplier חופשי לממש איך שהוא רוצה. כך מתקבלת הפרדה (decoupling) בין מודולים, שהקומפיילר אוכף.

```java
public interface IPoint {
    double x();
    double y();
    double distance(IPoint other);
    void translate(double dx, double dy);
    default void log() { ... }   // Java 8+: has a body
}
public class CartesianPoint implements IPoint { ... }  // stores x, y
public class PolarPoint     implements IPoint { ... }  // stores r, theta
```
מחלקה שמחזיקה שדות מטיפוס IPoint עובדת עם כל מימוש, גם כזה שייכתב בעתיד.

| **ממשק יכול להכיל** | **ממשק לא יכול להכיל** |
| --- | --- |
| חתימות מופשטות (public) | שדות מופע |
| מתודות default ו‑static עם גוף (Java 8+) | בנאים |
| מתודות עזר private (Java 9+) | |
| קבועים public static final | |

### הפניות מטיפוס ממשק
```java
IPoint p = new PolarPoint(1.0, Math.PI/6);
p.translate(1.0, 1.0);    // OK: translate() is in IPoint
// p.toDegreeString();     // COMPILE ERROR: not in IPoint
```
- אפשר לקרוא רק למתודות של הטיפוס המוצהר (IPoint). איזה מימוש רץ נקבע בזמן ריצה.
- מחלקה ← ממשק: אוטומטי (upcast). ממשק ← מחלקה: רק עם [[המרת טיפוסים (Casting)|cast]].
- אי אפשר ליצור מופע של ממשק: `new IPoint()` לא חוקי.
- מחלקה יכולה לממש **כמה** ממשקים, למשל `implements IPoint, Comparable<CartesianPoint>`. מימוש `compareTo` של [[Comparable ו-Comparator|Comparable]] מאפשר ל‑`Arrays.sort` למיין את האובייקטים.

### ממשק סימון
**ממשק סימון** (marker interface) הוא ממשק בלי מתודות, שרק מסמן את המחלקות שמממשות אותו. למשל `Serializable` מודיע ל‑JVM שמותר לעשות למחלקה [[סריאליזציה (Serialization)|סריאליזציה]].

### ממשק פונקציונלי
ממשק עם מתודה מופשטת אחת בדיוק הוא [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]], ואפשר לממש אותו עם [[ביטוי Lambda|lambda]].

### ירושה בין ממשקים
- ממשק יכול לרשת (extends) מממשק אחר, ובניגוד למחלקות, **מכמה** ממשקים.
- מחלקה שמממשת ממשק חייבת לממש את כל המתודות שלו ושל כל אבותיו.

**Collection Interfaces (חלקי)**, מתוך [[Java Collections Framework]]:

![[Collection interfaces.excalidraw]]

להשוואה בין ממשק למחלקה מופשטת ראו [[מחלקות מופשטות (Abstract Classes)#ממשק מול מחלקה מופשטת]].
