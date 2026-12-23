**איטרטור** (iterator) הוא אובייקט סמן שעובר על סדרת איברים אחד אחרי השני, בלי לחשוף איך הם שמורים. ב‑Java הוא מוגדר בשני [[ממשקים (Interfaces)|ממשקים]] [[Generics|גנריים]]:
```java
interface Iterator<E> {
    E next();
    boolean hasNext();
}

interface Iterable<E> {
    Iterator<E> iterator();
}
```
- `hasNext()` בודקת אם נשארו איברים.
- `next()` מחזירה את האיבר הנוכחי ומתקדמת. כשאין עוד איברים היא יכולה לזרוק NoSuchElementException.
- מחלקה שמממשת `Iterable` מסמנת שאפשר לעבור עליה: היא מספקת איטרטור ומאפשרת [[#לולאת for-each]].

תבנית המעבר הכללית:
```java
void printSquares(Iterable<Integer> list) {
    for (Iterator<Integer> iter = list.iterator(); iter.hasNext(); ) {
        int i = iter.next();
        System.out.println(i * i);
    }
}
```

### מימוש
איטרטור של רשימה מקושרת מחזיק מצביע לאיבר הבא שיוחזר:
```java
class MyListIterator<S> implements Iterator<S> {
    private Cell<S> curr;    // points to the next element to return

    public MyListIterator(Cell<S> head) { this.curr = head; }

    public boolean hasNext() { return curr != null; }

    public S next() {
        S result = curr.getCont();   // capture current value
        curr = curr.getNext();       // advance pointer
        return result;
    }
}
```
הרשימה מחזירה אותו מ‑`iterator()`:
```java
public class MyList<T> implements Iterable<T> {
    private Cell<T> head;
    public Iterator<T> iterator() { return new MyListIterator<>(head); }
}
```
- האיטרטור קשור בקשר הדוק למבנה הפנימי של הרשימה, ולכן עדיף להגדיר אותו כמחלקה פנימית private בתוכה. כך המימוש מוסתר לגמרי.
- איטרטור לא חייב להחזיר את כל האיברים. איטרטור שמסנן (למשל רק איברים שגדולים או שווים לחסם תחתון) יכול להחזיר פחות מ‑k איברים ממערך של k, והחלק הקשה בו הוא ש‑`hasNext()` צריכה לדעת אם נשאר איבר שעובר את הסינון.

### לולאת for-each
כל מחלקה שמממשת `Iterable<T>` אפשר להשתמש בה בלולאת for-each, והקומפיילר מתרגם את הלולאה לקוד עם איטרטור. קוראים אותה "לכל int i ב‑list".
```java
// without for-each
Iterator<Integer> iter = list.iterator();
while (iter.hasNext()) {
    int i = iter.next();
    System.out.println(i * i);
}

// with for-each
for (int i : list) {
    System.out.println(i * i);
}
```
**יתרונות:**
- קוד לקוח קצר וקריא יותר.
- הלקוח לא יודע דבר על מבנה הנתונים הפנימי.
- אפשר לקבל פרמטר מטיפוס `Iterable<Integer>` במקום `MyList<Integer>`. טיפוס מופשט יותר עדיף בדרך כלל.
