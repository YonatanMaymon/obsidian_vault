**TreeSet** הוא מימוש של Set ב‑[[Java Collections Framework]] ששומר את האיברים ממוינים כל הזמן, ב‑[[Binary search tree|עץ חיפוש בינארי]] מאוזן. הוא מזהה כפילויות לפי compare/compareTo של [[Comparable ו-Comparator]], לא לפי equals (ובוודאי לא לפי [[hashCode]]).

- שני איברים ש‑compare מחזיר עליהם 0 נחשבים כפילות.
- אם האיברים לא מממשים Comparable, חייבים להעביר ל‑TreeSet אובייקט Comparator.
- אותם כללים חלים על TreeMap, שממוין לפי המפתח (ראו [[Map ב-Java]]).

### עקביות עם equals
מימוש compare/compareTo חייב להיות **עקבי** (consistent) עם equals. אחרת שני אובייקטים שאינם שווים לפי equals עלולים להיחשב זהים:
```java
class PointComparator implements Comparator<Point> {
    public int compare(Point o1, Point o2) {
        return Integer.compare(o1.x, o2.x);   // ignores y
    }
}

Set<Point> points = new TreeSet<>(new PointComparator());
points.add(new Point(1,2));
points.add(new Point(1,2));
points.add(new Point(1,3));
System.out.println(points.size());   // 1
```
