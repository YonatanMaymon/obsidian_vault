**ירושה** (inheritance) היא יחס **is‑a** בין מחלקות: תת‑מחלקה מרחיבה (extends) מחלקת על, ומקבלת אוטומטית את כל השדות והמתודות שלה. משתמשים בה רק כשמתקיים גם [[עקרון ההחלפה וחוזים בירושה|עקרון ההחלפה]].

### סוגי יחסים בין מחלקות
- **Association:** יחס "משתמש ב‑" כללי, חד‑ או דו‑כיווני.
- **Aggregation (Has‑A):** מחלקה מכילה מחלקה אחרת, והחלקים יכולים להתקיים בלי המכיל.
- **Composition (Part‑Of):** צורה חזקה של aggregation: מחזור החיים של החלק תלוי בשלם.
- **Inheritance (Is‑A):** תת‑מחלקה מרחיבה מחלקת על.

### מוטיבציה: ColoredRectangle
רוצים ColoredRectangle על בסיס Rectangle. שלוש דרכים:
1. **העתק‑הדבק:** שכפול קוד, ידוע כרע.
2. **Aggregation:** שדה מטיפוס Rectangle ו‑delegation של כל קריאה אליו.
3. **ירושה:** `ColoredRectangle extends Rectangle` ✓.

##### Aggregation
```java
public class ColoredRectangle2 {
    private Rectangle rect;   // Has-A relationship
    private Color col;
    // Delegation: forward calls to the inner rect
    public IPoint bottomRight() { return rect.bottomRight(); }
    // ... all other Rectangle methods delegate similarly ...
}
```
- **יתרונות:** אין שכפול קוד, ושינויים ב‑Rectangle עוברים אוטומטית.
- **חסרונות:** צריך להעביר ידנית כל מתודה. מתודות חדשות של Rectangle (למשל stretch) לא מופיעות אוטומטית. אין יחס is‑a, ולכן אי אפשר להציב אותה במקום שמצפה ל‑Rectangle.

##### ירושה
```java
// ColoredRectangle is-a Rectangle
public class ColoredRectangle extends Rectangle {
    private Color col;
    public ColoredRectangle(IPoint bl, IPoint tr,
                            IPointFactory factory, Color col) {
        super(bl, tr, factory);   // parent constructor
        this.col = col;
    }
    // New method not in Rectangle
    public Color color() { return col; }
    public void setColor(Color c) { col = c; }
    // Override inherited toString()
    @Override
    public String toString() {
        return super.toString() + "\tColor: " + col;
    }
}
```
- יורשים עם extends.
- `super(...)` חייב להיות הפקודה הראשונה בבנאי.
- `@Override` מסמן מתודה דורסת (לא חובה לקומפילציה, אבל מונע אי‑התאמה בחתימה).
- `super.method()` קורא לגרסה של ההורה.

### מינוח
- **Parent / Superclass / Base class:** המחלקה הקיימת. **Child / Subclass / Derived class:** המחלקה שמרחיבה אותה.
- לכל מחלקה יש **בדיוק** מחלקת על אחת.
- **מה עובר בירושה:** כל השדות ומתודות המופע (כולל private, אבל בלי גישה ישירה אליהם). **לא** בנאים.
- **מה אפשר להוסיף:** שדות חדשים, מתודות חדשות, ומתודות דורסות (אותה חתימה).

### הרשאות גישה וירושה
| <span class="ltr-table"></span>**Modifier** | **Same Class** | **Same Package** | **Subclass** | **Other Classes** |
| --- | --- | --- | --- | --- |
| private | ✓ | ✗ | ✗ | ✗ |
| package (default) | ✓ | ✓ | ✗ (unless same pkg) | ✗ |
| protected | ✓ | ✓ | ✓ | ✗ |
| public | ✓ | ✓ | ✓ | ✓ |

### final
```java
// final class cannot be extended
public final class String { ... }
// final method cannot be overridden
public final void sensitiveMethod() { ... }
```

### היררכיית ירושה ו‑Object
- הרבה מחלקות במערכות OOP הן חלק מעצי ירושה: השורש הוא המושג הכללי ביותר, וכל ילד הוא מושג צר יותר ("סוג מיוחד של X").
- השורש של כל עץ ירושה של מחלקות הוא **Object**: אם לא כותבים extends, הקומפיילר מוסיף `extends java.lang.Object`.
- מתודות מרכזיות של Object:
	- `toString()`: ייצוג כמחרוזת (כדאי לדרוס).
	- `equals(Object o)`: ברירת המחדל היא השוואת הפניות (==).
	- `hashCode()`: ערך hash (int) לשימוש באוספים.
	- `clone()`: יוצר ומחזיר עותק (דורש `implements Cloneable`).
	- `getClass()`: מחזיר את המחלקה בזמן ריצה.
- תמיד דורסים equals ו‑hashCode **יחד**.
- צריך להחליט בין clone רדוד (מעתיק הפניות) לעמוק (משכפל תתי‑אובייקטים ברקורסיה).

לירושה בין ממשקים ראו [[ממשקים (Interfaces)#ירושה בין ממשקים]], ולמחלקות מופשטות ראו [[מחלקות מופשטות (Abstract Classes)]].
