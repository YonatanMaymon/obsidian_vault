**סריאליזציה** (serialization) הופכת אובייקט בזיכרון לרצף של בתים, ו**דה‑סריאליזציה** (deserialization) בונה מחדש את האובייקט מהבתים האלה.

![[Serialization flow.excalidraw]]

את הבתים אפשר לכתוב לקובץ, לשלוח ברשת או לשמור ב‑cache, ואחר כך להפוך אותם חזרה לאובייקט חי, אפילו ב‑JVM אחר.

### שימושים
- **Persistence:** שמירת אובייקט לדיסק וטעינה שלו בהרצה הבאה (שמירת משחק, הגדרות אפליקציה).
- **Networking:** שליחת אובייקט מתוכנית רצה אחת לאחרת, באותה מכונה או ברשת (הודעות client–server, Java RMI).
- **Caching:** שמירה זמנית של אובייקט כדי להשתמש בו שוב במקום לבנות אותו מחדש (web sessions, תוצאות שאילתות שמורות).

בכל המקרים האובייקט צריך **לחיות יותר מהתוכנית** או **לצאת מה‑JVM** שבו נוצר.

### Serializable
```java
import java.io.Serializable;

public class Student implements Serializable {
    private static final long serialVersionUID = 1L;
    private String name;
    private int grade;
    private transient String password;   // not saved
}
```
`Serializable` הוא [[ממשקים (Interfaces)#ממשק סימון|ממשק סימון]] בלי מתודות: הוא רק מודיע ל‑JVM שמותר לעשות סריאליזציה למחלקה.

##### serialVersionUID
מספר גרסה של המחלקה. Java כותבת אותו לבתים בסריאליזציה ובודקת אותו שוב בקריאה, כדי לוודא שהמחלקה בקוד עדיין תואמת למחלקה שכתבה את הנתונים. אי‑התאמה זורקת חריגה. הצהרה עצמית על המספר מונעת משינויים קטנים במחלקה לשבור נתונים שמורים.

##### transient
מסמן שדה שמדלגים עליו. אחרי הקריאה השדה מכיל את ערך ברירת המחדל (null, 0, false).

### כתיבה וקריאה
```java
// Serialize to file
Student s = new Student("Dana", 92);
try (var out = new ObjectOutputStream(
        new FileOutputStream("s.ser"))) {
    out.writeObject(s);
}

// Deserialize from file
try (var in = new ObjectInputStream(
        new FileInputStream("s.ser"))) {
    Student s = (Student) in.readObject();
}
// IOException, ClassNotFoundException
```
- ה‑streams עוטפים כל זרם בתים: קובץ, socket, מערך בתים.
- `readObject()` מחזירה Object, ולכן [[המרת טיפוסים (Casting)|ממירים]] לטיפוס הצפוי.
- הקוד משתמש ב‑[[try-with-resources]].

### מה נשמר ומה נשבר
| <span class="ltr-table"></span>**Situation** | **What happens** |
| --- | --- |
| Regular instance fields | Saved, together with every object they reference (the whole object graph) |
| `transient` fields | Skipped; after deserialization they come back with default values (null, 0, false) |
| `static` fields | Not saved: they belong to the class, not the object |
| A referenced object that isn't Serializable | NotSerializableException when writing |
| serialVersionUID doesn't match | InvalidClassException when reading |
| Superclass isn't Serializable | Its no-arg constructor runs on read; its fields are not restored |

### סיכונים
- **אבטחה:** דה‑סריאליזציה של בתים לא אמינים יכולה להפעיל מסלולי קוד שהתוקף בוחר ("gadget chains"), וזה הוביל לפגיעויות אמיתיות רבות. לא עושים דה‑סריאליזציה לנתונים לא אמינים. אם חייבים, מגבילים לרשימת מחלקות מותרות עם ObjectInputFilter (Java 9+).
- **הבנאי מדולג:** מחלקה רגילה לא מריצה את הבנאי שלה בקריאה, ולכן בתים שזויפו יכולים ליצור Student עם `grade = -500`. [[אי-שינוי (Immutability)#Records|Records]] (Java 16+) נבנים מחדש דרך הבנאי שלהם, ולכן הוולידציה רצה.

### מתי להשתמש
Serializable קל להוסיף למחלקה, קשה לשנות אחר כך את המחלקה, ומסוכן לחשוף. משתמשים בסריאליזציה של Java לנתונים פשוטים, אמינים ופנימיים, ומעדיפים פורמטים כמו JSON כשהנתונים צריכים להחזיק זמן רב או מגיעים מבחוץ.

ראו גם [[תבנית Memento#קשר לסריאליזציה]].
