**תבנית Factory** היא [[#תבניות עיצוב|תבנית עיצוב]] שמאפשרת ליצור אובייקטים בלי שהקוד היוצר יהיה תלוי במחלקה הקונקרטית: היצירה מואצלת לאובייקט factory שמממש [[ממשקים (Interfaces)|ממשק]].

### תבניות עיצוב
**תבנית עיצוב** (design pattern) היא פתרון רב‑פעמי לבעיית תכנון נפוצה ב‑OOP: איך לבנות מחלקות כדי לעמוד בדרישה מסוימת. היא מרכזת ניסיון תכנוני ונותנת שפה משותפת, ואינה אלגוריתם או תיאור של מערכת שלמה. הקטלוג הקלאסי הוא של ה‑Gang of Four.

### הבעיה
Rectangle תלויה רק בממשק IPoint, אבל לפעמים צריכה **ליצור** נקודה. `new CartesianPoint(…)` קושר אותה למחלקה קונקרטית (צימוד הדוק), ושובר את התלות בממשק בלבד.

### הפתרון
```java
public interface IPointFactory {
    IPoint createPoint(double x, double y);
}
public class CartesianPointFactory implements IPointFactory {
    public IPoint createPoint(double x, double y) {
        return new CartesianPoint(x, y);
    }
}

public class Rectangle {
    private IPointFactory factory;   // not a concrete class name
    public Rectangle(double x1, double y1, double x2, double y2, IPointFactory factory) {
        this.factory  = factory;
        this.topRight = factory.createPoint(x2, y2);
        ...
    }
}

// The caller decides the point type
Rectangle r = new Rectangle(0, 0, 5, 5, new CartesianPointFactory());
```
- ל‑Rectangle אין תלות במחלקת נקודה קונקרטית. ההחלטה עוברת לקורא, שיודע איזה סוג נקודה הוא צריך.
- factory יכול גם לבחור את הטיפוס בזמן ריצה (למשל לפי פרמטר).
- **עקביות:** factory אחד יוצר את כל האובייקטים של מערכת (נקודות, קטעים, מצולעים), וכולם מאותה משפחה.

### Static factory methods
אותו רעיון בתוך מחלקה אחת: מתודות סטטיות עם שם במקום בנאים מועמסים, למשל `SmartPoint.createCartesian(x, y)` מול `SmartPoint.createPolar(r, theta)`.
