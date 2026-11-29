**מחלקה מופשטת** (abstract class) היא מחלקה שאי אפשר ליצור ממנה מופע ישירות, שיכולה להחזיק שדות ומימושים משותפים ולהצהיר על מתודות מופשטות שתתי‑המחלקות חייבות לממש. היא משלבת את היתרונות של [[ממשקים (Interfaces)|ממשק]] ושל [[ירושה (Inheritance)|ירושה]].

### מוטיבציה
- בהיררכיית צורות, ל‑Polygon ול‑Ellipse יש שדה color.
- ממשק לא יכול להחזיק שדות מופע, ולכן הקוד משוכפל.
- רוצים מחלקת בסיס משותפת, אבל אין perimeter() הגיוני ל"צורה כלשהי".

![[Shape hierarchy.excalidraw]]

### מה מחלקה מופשטת יכולה
- לממש חלק מהמתודות (למשל getColor / setColor).
- להחזיק שדות מופע (למשל color).
- להצהיר על מתודות **abstract** (בלי גוף), שכל תת‑מחלקה לא מופשטת חייבת לממש.
- להצהיר שהיא מממשת (implements) ממשק.
- **לא** ניתן ליצור ממנה מופע ישירות.
- בנאים עדיין שימושיים: נקראים דרך `super()` כדי לא לשכפל קוד.

```java
public abstract class AbstractShape implements IShape {
    protected Color color;
    // Constructor
    public AbstractShape(Color c) { this.color = c; }
    // Implemented here, shared by all subclasses
    public Color getColor() { return color; }
    public void setColor(Color c) { color = c; }
    // All other interface methods must be implemented by each concrete subclass
    public abstract double perimeter();
    public abstract void display();
    public abstract void rotate(IPoint center, double angle);
    public abstract void translate(IPoint p);
}
```
- למתודות מופשטות אין גוף. תתי‑מחלקות חייבות לממש כל מתודה מופשטת, או להיות מופשטות בעצמן.
- `new AbstractShape(…)` הוא שגיאת קומפילציה גם כשיש בנאי, כי לא לכל המתודות יש מימוש.

```java
public class Polygon extends AbstractShape {
    public Polygon(Color c, IPoint … vertices) {
        super(c); //calls the constructor of the abstract class
        // add vertices to this.vertices...
    }
    //implements unimplemented methods
    public double perimeter() {...}
    public void display() {...}
    public void rotate(IPoint center, double angle) {...}
    public void translate(IPoint p) {...}
    //adds methods
    public int count() { return vertices.size(); }
    private List<IPoint> vertices;
}
```

### ממשק מול מחלקה מופשטת
(Java 8+)

| **ממשקים** | **מחלקות מופשטות** |
| --- | --- |
| מחלקה יכולה לממש הרבה ממשקים | מחלקה יכולה להרחיב רק מחלקה מופשטת אחת |
| אין שדות מופע | יכולים להיות שדות מופע |
| אפשר מתודות default (Java 8+) | מתודות בכל רמת נראות |
| הכי מתאימים להגדרת API (Application Programming Interface) | הכי מתאימות לשיתוף קוד בין מחלקות קרובות |
| כששני ממשקים נותנים אותה מתודת default, יש התנגשות וחייבים לדרוס | כשצריך לוגיקת בנאי או מצב משותף |
