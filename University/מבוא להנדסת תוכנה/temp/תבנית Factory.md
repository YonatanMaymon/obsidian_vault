**תבנית Factory** היא [[#תבניות עיצוב|תבנית עיצוב]] שמאפשרת ליצור אובייקטים בלי לחשוף ללקוח את לוגיקת היצירה המדויקת: היצירה מואצלת לאובייקט factory שמממש [[ממשקים (Interfaces)|ממשק]].

### הבעיה
Rectangle צריכה לפעמים **ליצור** נקודות: בבנאי שמקבל קואורדינטות גולמיות, או ב‑query כמו `bottomRight()` שבונה פינה שלא נשמרת כשדה.
```java
public Rectangle(double x1, double y1, double x2, double y2) {
    topRight   = ???;   // which concrete class?
    bottomLeft = ???;
}
```
- כדי לקרוא ל‑`new CartesianPoint(…)` Rectangle צריכה לייבא את CartesianPoint: צימוד הדוק ומיותר.
- זה מפר את חוזה הממשק: Rectangle אמורה להיות תלויה רק ב‑IPoint.

### תבניות עיצוב
- **תבנית עיצוב** (design pattern) היא פתרון רב‑פעמי לבעיית תכנון נפוצה ב‑OOP.
- מתארת איך לבנות מחלקות כדי לעמוד בדרישה מסוימת, מרכזת ניסיון תכנוני ועוזרת למהנדסים לתקשר.
- **לא** אלגוריתם מסוים, וגם לא תיאור של כל המערכת.
- **הגדרת Gang of Four ל‑Factory:** "Define an interface for creating an object, but let subclasses decide which class to instantiate. The Factory method lets a class defer instantiation it uses to subclasses."

### המימוש
```java
//define a factory interface
public interface IPointFactory {
    IPoint createPoint(double x, double y);
}

//a concrete factory for CartesianPoints
public class CartesianPointFactory implements IPointFactory {
    public IPoint createPoint(double x, double y) {
        return new CartesianPoint(x, y);
    }
}

// a flexible factory that chooses type at runtime
public class SmartPointFactory implements IPointFactory {
    private boolean useCartesian;
    public SmartPointFactory(boolean c) { useCartesian=c;}
    public IPoint createPoint(double x, double y) {
        if (useCartesian)  return new CartesianPoint(x, y);
        return new PolarPoint(Math.sqrt(x*x+y*y), Math.atan2(y,x));
    }
}
```

```java
public class Rectangle {
    private IPoint topRight, bottomLeft;
    private IPointFactory factory;   // ← stored, not a concrete class name

    public Rectangle(double x1, double y1, double x2, double y2, IPointFactory factory) {
        this.factory    = factory;
        this.topRight   = factory.createPoint(x2, y2);
        this.bottomLeft = factory.createPoint(x1, y1);
    }
    public IPoint bottomRight() {
        return factory.createPoint(topRight.x(), bottomLeft.y());
    }
}

// Usage (caller decides the point type) – the client of the rectangle
IPointFactory f = new CartesianPointFactory();
Rectangle r = new Rectangle(0, 0, 5, 5, f);
```

### למה
- ל‑Rectangle אין שום תלות במחלקת נקודה קונקרטית. התלות עוברת ל‑factory, שבבעלות הקורא (ה‑client של המלבן).
- Rectangle היא מחלקת ספרייה כללית, והקורא יודע באיזה סוג נקודה להשתמש.
- **עקביות במערכות מורכבות:** factory אחד יוצר את כל הצורות (נקודות, קטעים, משולשים, מלבנים…), וכל האובייקטים ב"session" באים מאותה משפחה (קרטזית או קוטבית).

### בנאים עם שם (static factory methods)
אותו טריק בתוך מחלקה אחת, כדי להבחין בין העמסות: `SmartPoint.createCartesian(x,y)` מול `SmartPoint.createPolar(r,theta)`.
