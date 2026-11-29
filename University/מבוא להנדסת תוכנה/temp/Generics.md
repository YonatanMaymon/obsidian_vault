**Generics** (מאז Java 1.5) מאפשרים להגדיר מחלקה עם **משתנה טיפוס** `T`, כדי לכתוב קוד אחד שעובד עם כל טיפוס בלי לשכפל אותו. (הרצאה 6 נתנה רק את המוטיבציה. איך זה עובד: בהרצאה הבאה.)

### המוטיבציה: מבנים מקושרים
```java
public class IntCell {
    private int cont;
    private IntCell next;
    public IntCell(int cont, IntCell next){
        this.cont = cont;
        this.next = next;
    }
    public int getCont() { return cont;}
    public IntCell getNext() {return next;}
    public void setNext(IntCell next) { this.next = next;}
    public void printList() { ... }
}
```

![[IntCell linked list.excalidraw]]

יצירה של StringCell או CharCell הייתה משכפלת את כל הלוגיקה. צריך להכליל את הטיפוס.

### הרעיון
1. **הגדרה:** מצהירים על משתנה טיפוס T בכותרת המחלקה: `class Cell<T>`.
2. **שימוש:** מחליפים את int / IntCell ב‑T / `Cell<T>` לאורך כל הקוד: `private T cont;`.
3. **יצירת מופע:** נותנים טיפוס קונקרטי כשיוצרים אובייקט: `new Cell<String>("hi", null)`.

- נהוג לקרוא למשתני טיפוס באות גדולה אחת: T, E, S, K, V.
- בזמן קומפילציה T מוחלף בטיפוס האמיתי. זה נקרא **type erasure**, ויוסבר בהמשך.
- **אנלוגיה:** משתנה הטיפוס T הוא כמו פרמטר פורמלי, והטיפוס הקונקרטי (למשל String) הוא הארגומנט בפועל.

```java
public class Cell <T> {
    private T cont;
    private Cell <T> next;
    public Cell (T cont, Cell <T> next) {
        this.cont = cont;
        this.next = next;
    }
    public T getCont() { return cont; }
    public Cell <T> getNext() { return next; }
    public void setNext(Cell<T> next){ this.next = next;  }
    public void printList() { ... }
}
```
לעומת IntCell, כל `int` הפך ל‑T וכל `IntCell` הפך ל‑`Cell<T>`.

### טיפוסי עטיפה ו‑Autoboxing
פרמטרי טיפוס חייבים להיות טיפוסי הפניה, פרימיטיביים אסורים: לא `Cell<int>` אלא `Cell<Integer>`.

| <span class="ltr-table"></span>**Primitive** | **Wrapper class** |
| --- | --- |
| int | Integer |
| char | Character |
| double | Double |
| float | Float |
| boolean | Boolean |

**Autoboxing:** Java ממירה אוטומטית בין פרימיטיבי לעטיפה.
```java
Integer i = 0;   // autoboxing:   int → Integer
int n = i;       // autounboxing: Integer → int
if (n == i)      // true
    i++;         // i == 1  (autoboxing on ++)

Cell<Integer> x = new Cell<Integer>(5, null);
Cell<String>  s = new Cell<String>("hi", null);
```

### MyList: הפשטת הרשימה
Cell הוא פרט מימוש פנימי, ו‑MyList הוא טיפוס הרשימה הציבורי. לקוחות לא נוגעים ב‑Cell ישירות.
```java
public class MyList<T> implements Iterable<T> {
    private Cell<T> head;
    // varargs constructor: clients pass values directly, no Cell exposed
    public MyList(T... elements) {
        this.head = null;
        for (int i = elements.length - 1; i >= 0; i--)
            head = new Cell<T>(elements[i], head);
    }
    public void printList() { ... }
    //other methods? Should appear here
}
MyList<Integer> l = new MyList<Integer>(3, 5);
l.printList();   // List: 3 5
```
(לעיון בלבד:) אפשר להגדיר את Cell כמחלקה מקוננת private בתוך `MyList<T>`. זה מאפשר צימוד הדוק וכימוס מלא.
