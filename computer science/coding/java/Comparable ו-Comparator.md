**Comparable** ו‑**Comparator** הם שני [[ממשקים (Interfaces)|ממשקים]] [[Generics|גנריים]] שמגדירים סדר על אובייקטים, כדי שאפשר יהיה למיין אותם (`Collections.sort`, ראו [[Java Collections Framework#אלגוריתמים]]) או לשמור אותם ב‑[[TreeSet]].

### Comparable: סדר טבעי
```java
public interface Comparable<T> {
    // ret < 0 if this < other
    // ret = 0 if this.equals(other)
    // ret > 0 if this > other
    public int compareTo(T other);
}
```
- המחלקה עצמה מממשת `Comparable<T>`, וכך מגדירה את **הסדר הטבעי** (natural order) של האובייקטים שלה.
- ממיינים עם `Collections.sort(myList)`.
- הסדר קשור למחלקה לתמיד, ויש לה רק סדר טבעי אחד.

### Comparator: סדר מותאם
```java
public interface Comparator<T> {
    // ret < 0 if o1 < o2
    // ret = 0 if o1.equals(o2)
    // ret > 0 if o1 > o2
    public int compare(T o1, T o2);
}
```
- מממשים `Comparator<T>` במחלקה **נפרדת**, ולכן אפשר להגדיר כמה סדרים לאותו טיפוס.
- ממיינים עם `Collections.sort(myList, myComparator)`.
- גמיש: מתאים גם למחלקות קיימות, למשל סדר מיוחד למיון מחרוזות.

### דוגמה
```java
public class MyPoint implements Comparable<MyPoint> {
    private int x, y;
    ...
    public int compareTo(MyPoint other) {
        return Integer.compare(this.x, other.x);
    }
}

public class YAxisComparator implements Comparator<MyPoint> {
    public int compare(MyPoint p1, MyPoint p2) {
        return Integer.compare(p1.getY(), p2.getY());
    }
}

Collections.sort(pointList);                         // sorted by x ascending
Collections.sort(pointList, new YAxisComparator());  // sorted by y ascending
```

### Comparator כביטוי lambda
Comparator הוא [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]], ולכן אפשר לכתוב אותו כ‑[[ביטוי Lambda#מול מחלקה אנונימית|lambda]] במקום מחלקה נפרדת או אנונימית, או כ‑[[הפניה למתודה (Method Reference)|הפניה למתודה]] כמו `Integer::compare`:
```java
lst.sort((a, b) -> Integer.compare(a.length(), b.length()));
```

### עקביות עם equals
ההחזרה 0 צריכה להתאים ל‑equals. [[TreeSet]] מזהה כפילויות רק לפי compare/compareTo, ולכן סדר שלא עקבי עם equals גורם לו להתייחס לשני אובייקטים שונים כאל אותו איבר.
