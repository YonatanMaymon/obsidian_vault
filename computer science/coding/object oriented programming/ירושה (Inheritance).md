**ירושה** (inheritance) היא יחס **is‑a** בין מחלקות: תת‑מחלקה מרחיבה (extends) מחלקת על, ומקבלת אוטומטית את כל השדות והמתודות שלה. משתמשים בה רק כשמתקיים גם [[עקרון ההחלפה וחוזים בירושה|עקרון ההחלפה]].

### סוגי יחסים בין מחלקות
- **Association:** יחס "משתמש ב‑" כללי.
- **Aggregation (Has‑A):** מחלקה מכילה מחלקה אחרת, והחלקים יכולים להתקיים בלי המכיל.
- **Composition (Part‑Of):** aggregation חזק: מחזור החיים של החלק תלוי בשלם.
- **Inheritance (Is‑A):** תת‑מחלקה מרחיבה מחלקת על.

### ירושה מול aggregation
כדי לבנות ColoredRectangle על בסיס Rectangle בלי להעתיק קוד:
- **Aggregation:** שדה מטיפוס Rectangle, וכל קריאה מועברת אליו (delegation). אין שכפול, אבל צריך להעביר ידנית כל מתודה, מתודות חדשות של Rectangle לא מופיעות אוטומטית, ואין יחס is‑a, אז אי אפשר להעביר אותה במקום Rectangle.
- **ירושה:** מקבלים הכול אוטומטית, וגם יחס is‑a.

```java
public class ColoredRectangle extends Rectangle {
    private Color col;
    public ColoredRectangle(IPoint bl, IPoint tr, Color col) {
        super(bl, tr);            // parent constructor, must be first
        this.col = col;
    }
    public Color color() { return col; }     // new method
    @Override
    public String toString() {               // overrides the parent's
        return super.toString() + "\tColor: " + col;
    }
}
```
- `@Override` לא חובה, אבל הקומפיילר מתריע אם החתימה לא באמת דורסת.
- `super.method()` קורא לגרסה של ההורה.

### מינוח
- **Parent / Superclass / Base class** מול **Child / Subclass / Derived class**.
- לכל מחלקה יש **בדיוק** מחלקת על אחת.
- **עובר בירושה:** כל השדות ומתודות המופע (גם private, אבל בלי גישה ישירה). **לא** בנאים.
- **אפשר להוסיף:** שדות, מתודות, ומתודות דורסות (אותה חתימה).

### הרשאות גישה
| <span class="ltr-table"></span>**Modifier** | **Same Class** | **Same Package** | **Subclass** | **Other Classes** |
| --- | --- | --- | --- | --- |
| private | ✓ | ✗ | ✗ | ✗ |
| package (default) | ✓ | ✓ | ✗ (unless same pkg) | ✗ |
| protected | ✓ | ✓ | ✓ | ✗ |
| public | ✓ | ✓ | ✓ | ✓ |

### final
- מחלקה final אי אפשר להרחיב (למשל String).
- מתודה final אי אפשר לדרוס.

### Object
השורש של כל היררכיית מחלקות הוא **Object**: בלי extends, הקומפיילר מוסיף `extends java.lang.Object`. מתודות מרכזיות:
- `toString()`: ייצוג כמחרוזת (כדאי לדרוס).
- `equals(Object o)`: ברירת המחדל משווה הפניות (==).
- `hashCode()`: ערך hash לאוספים (ראו [[hashCode]]). תמיד דורסים equals ו‑hashCode **יחד**.
- `clone()`: עותק (דורש `implements Cloneable`). צריך להחליט בין עותק רדוד (מעתיק הפניות) לעמוק (משכפל גם את תתי‑האובייקטים).
- `getClass()`: המחלקה בזמן ריצה.

ראו גם [[ממשקים (Interfaces)#ירושה בין ממשקים]] ו‑[[מחלקות מופשטות (Abstract Classes)]].
