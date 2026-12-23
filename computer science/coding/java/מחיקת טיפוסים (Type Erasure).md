**מחיקת טיפוסים** (type erasure) היא הדרך שבה Java מממשת [[Generics]]: פרמטרי הטיפוס קיימים רק בזמן קומפילציה, ואחריה הם נמחקים.

### איך זה עובד
- הקומפיילר בודק את תקינות הטיפוסים, ואז ממפה את כל המופעים `FCStack<Something>` למחלקה רגילה אחת, לא מוכללת.
- כל T מוחלף ב[[Generics#חסם עליון|חסם העליון]] שלו, או ב‑Object אם לא צוין חסם.
- בקוד שמשתמש במחלקה, הקומפיילר מוסיף המרות מ‑Object לטיפוס הספציפי. הוא מוודא שההמרות האלה תמיד מצליחות ולעולם לא זורקות ClassCastException.

```java
// before compilation
public class Gen<T> {
    T t;
    public Gen(T t) { this.t = t; }
    public T getT() { return t; }
}
Gen<String> b = new Gen<>("abc");
String item = b.getT();
```

```java
// after compilation
public class Gen {
    Object t;
    public Gen(Object t) { this.t = t; }
    public Object getT() { return t; }
}
Gen b = new Gen("abc");
String item = (String) b.getT();
```

### השלכות
- `FCStack<String>` ו‑`FCStack<Integer>` הם אותו bytecode בזמן ריצה.
- אין מידע על T בזמן ריצה, ולכן בתוך מחלקה `Box<T>` אסור לכתוב `new T()`, `o instanceof T` או `new T[10]`.
- כשתת-מחלקה דורסת מתודה גנרית, הקומפיילר מייצר בעצמו bridge method.

### למה מחיקה
Generics נוספו ב‑Java 5 (2004), כשכבר היו מיליוני שורות קוד שהשתמשו בטיפוסים כמו List ו‑Stack. היו שתי אפשרויות:

| **גישה** | **מה קורה בזמן ריצה** |
|---|---|
| **החפצה (Reification)** | הטיפוס נשמר: `List<String>` ו‑`List<Integer>` הם טיפוסים שונים. כך עושה C#. |
| **מחיקה (Erasure)** | כל `List<X>` הופך ל‑`List` רגיל, וה‑JVM לא רואה הבדל. זו הבחירה של Java. |

הסיבה היא תאימות לאחור עם ספריות שנכתבו לפני Java 5, בלי לשנות את ה‑JVM. המחיר: האיסורים שלמעלה, הצורך ב‑[[ג'וקרים (Wildcards)]], ו‑[[טיפוסים גולמיים (Raw Types)]] שעדיין קיימים ומבלבלים.
