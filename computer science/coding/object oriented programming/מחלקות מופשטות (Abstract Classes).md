**מחלקה מופשטת** (abstract class) היא מחלקה שאי אפשר ליצור ממנה מופע ישירות, שיכולה להחזיק שדות ומימושים משותפים ולהצהיר על מתודות מופשטות שתתי‑המחלקות חייבות לממש. היא משלבת את היתרונות של [[ממשקים (Interfaces)|ממשק]] ושל [[ירושה (Inheritance)|ירושה]].

### מוטיבציה
בהיררכיית צורות לכל הצורות יש שדה color. ממשק לא יכול להחזיק שדות, ולכן הקוד היה משוכפל. מצד שני, אין perimeter() הגיוני ל"צורה כלשהי", אז מחלקת הבסיס לא יכולה לממש הכול.

![[Shape hierarchy.excalidraw]]

```java
public abstract class AbstractShape implements IShape {
    protected Color color;
    public AbstractShape(Color c) { this.color = c; }
    // shared by all subclasses
    public Color getColor() { return color; }
    // every concrete subclass must implement
    public abstract double perimeter();
}

public class Polygon extends AbstractShape {
    public Polygon(Color c, IPoint... vertices) { super(c); ... }
    public double perimeter() { ... }
}
```
- מחלקה מופשטת יכולה להחזיק שדות, לממש חלק מהמתודות ולהצהיר שהיא מממשת ממשק.
- מתודה **abstract** היא בלי גוף. תת‑מחלקה חייבת לממש את כולן, או להיות מופשטת בעצמה.
- `new AbstractShape(…)` הוא שגיאת קומפילציה, גם כשיש בנאי. הבנאי נקרא מתתי‑המחלקות דרך `super(...)`.

### ממשק מול מחלקה מופשטת
| **ממשקים** | **מחלקות מופשטות** |
| --- | --- |
| מחלקה יכולה לממש הרבה ממשקים | מחלקה יכולה להרחיב רק מחלקה אחת |
| אין שדות מופע | יכולים להיות שדות מופע ובנאים |
| מתודות public (ו‑default מ‑Java 8) | מתודות בכל רמת נראות |
| מתאימים להגדרת API | מתאימות לשיתוף קוד ומצב בין מחלקות קרובות |
| שני ממשקים עם אותה מתודת default: חייבים לדרוס | |
