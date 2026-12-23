**HashSet** הוא מימוש של Set ב‑[[Java Collections Framework]] שמבוסס על טבלת hash. הוא מזהה כפילויות בעזרת [[hashCode]] ו‑equals, ולא שומר על סדר.

### הכנסה
![[HashSet insertion.excalidraw]]

1. ה‑hashCode של האיבר החדש בוחר תא (bucket) במערך.
2. equals משווה אותו לכל איבר שכבר נמצא בתא. אם אחד מהם שווה, זו כפילות והאיבר לא נכנס.

כשה‑hashCode שונה, אין צורך לבדוק כפילות.

### כפילויות
אם המחלקה לא דורסת equals ו‑hashCode, שני אובייקטים עם אותו תוכן נכנסים פעמיים:
```java
class Point {
    int x, y;
    ...   // no equals / hashCode
}

Set<Point> points = new HashSet<>();
points.add(new Point(1,2));
points.add(new Point(1,2));
System.out.println(points.size());   // 2
```
לכן דורסים את שתיהן יחד, לפי [[hashCode#דרישות מהמימוש|הדרישות מ‑hashCode]].
