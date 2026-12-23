**תבנית Strategy** היא [[תבנית Factory#תבניות עיצוב|תבנית עיצוב]] שמגדירה **משפחה של אלגוריתמים**, עוטפת כל אחד מהם במחלקה והופכת אותם לניתנים להחלפה. כך האלגוריתם יכול להשתנות בלי תלות בלקוחות שמשתמשים בו (Gang of Four).

### תפקידים
![[Strategy navigator.excalidraw]]

- **Context:** מחזיק הפניה לאסטרטגיה ומאציל אליה את העבודה.
- **Strategy interface:** חתימה משותפת אחת לכל משפחת האלגוריתמים.
- **Concrete strategies:** מחלקה לכל אלגוריתם. מחליפים ביניהן בהשמה רגילה.

### דוגמה: ניווט
`Navigator.buildRoute(from, to)` טיפלה בהתחלה רק במסלולי רכב. אחר כך נוספו הליכה, תחבורה ציבורית ואופניים, כולם באותה מחלקה, והיא גדלה עד שכל שינוי נגע בכולה. הפתרון: ממשק RouteStrategy עם מתודה אחת, וכל אלגוריתם במחלקה משלו.
```java
interface RouteStrategy {
    Route buildRoute(Point from, Point to);
}
class RoadStrategy implements RouteStrategy {
    public Route buildRoute(Point a, Point b) { ... }   // roads, traffic
}
class TransitStrategy implements RouteStrategy {
    public Route buildRoute(Point a, Point b) { ... }   // buses, trains
}

class Navigator {
    private RouteStrategy strategy;

    void setStrategy(RouteStrategy s) { strategy = s; }
    Route buildRoute(Point a, Point b) {
        return strategy.buildRoute(a, b);
    }
}

Navigator nav = new Navigator();
nav.setStrategy(new TransitStrategy());   // can be swapped at runtime
```
אלגוריתם חדש הוא מחלקה חדשה, ו‑Navigator לא משתנה.

### סימן לבעיה
if/else שבוחר בין אלגוריתמים בתוך מחלקה אחת, כולל דגל boolean כמו `sumValues(boolean isLeft)`, הוא הסימן שצריך Strategy. כשהאלגוריתם נכנס במתודה אחת, ממשק האסטרטגיה הוא [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]], ומעבירים אותה כ‑[[ביטוי Lambda|lambda]].

### Strategy מול Bridge
| <span class="ltr-table"></span> | **Bridge** | **Strategy** |
| --- | --- | --- |
| **Purpose** | Avoid a huge, tangled inheritance hierarchy | Choose one way of doing something from several |
| **Use when** | Two or more independent dimensions vary (e.g. behavior and representation) | A single aspect, one algorithm, varies |
| **Concerns** | Architecture: structural design | Behavior at runtime |
| **Typical swap** | Chosen once, when the object is built | Often changed while the program runs |

ראו [[תבנית Bridge]].
