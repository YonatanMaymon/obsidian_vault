**Mutability** היא היכולת לשנות את נתוני האובייקט אחרי שנוצר. אובייקט **immutable** לא משתנה אחרי היצירה, ולכן בטוח לשתף אותו בלי **דליפת ייצוג** (representation leak).

### בעיית דליפת הייצוג
```java
Rectangle r = new Rectangle(new CartesianPoint(0,0), new CartesianPoint(5,5));
IPoint bl = r.bottomLeft();   // returns the internal field directly!
bl.translate(10, 0);          // mutates the rectangle's corner
System.out.println(r.width()); // prints -5.0  ← WRONG!
```
`bottomLeft()` החזירה הפניה לשדה הפנימי. הקורא שינה את האובייקט ושבר את האינווריאנט של המלבן, `bottomLeft().x() < topRight().x()` (ראו [[חוזים (Design by Contract)#אינווריאנטה]]).

### פתרונות
1. **נקודות immutable:** מסירים מ‑IPoint את כל הפקודות (commands), ו‑producers מחזירים אובייקטים חדשים, כמו `toUpperCase()` של String. הגישה הפשוטה והבטוחה ביותר.
2. **שכפול הגנתי (defensive cloning):** queries מחזירות `topRight.clone()`, והבנאי שומר clone של הארגומנטים. שינויים בהפניות שהוחזרו לא משפיעים על הפנים. קצת יותר תקורה.
3. **להתעלם (בזהירות):** רק כשהשימוש מבוקר היטב, ומתעדים את האינווריאנט במפורש. לא מומלץ ל‑API ציבורי.

### כללים למחלקה immutable
- כל השדות `private final`.
- בלי setters (שדות final ממילא מונעים השמה).
- אם שדה הוא טיפוס הפניה mutable: לא מחזירים את השדה עצמו אלא עותק, ולא שומרים ארגומנטים mutable חיצוניים אלא עותק שלהם.
- מונעים ירושה (פרטים בהמשך הקורס; ראו final ב‑[[ירושה (Inheritance)#final]]).

### Records
**record** (Java 16+) הוא דרך תמציתית להגדיר מחלקה immutable שנושאת נתונים. מפרטים את הרכיבים, למשל `record Point(int x, int y) {}`, ו‑Java מייצרת אוטומטית:
- שדות private final,
- בנאי,
- accessors (כאן `x()`, `y()`),
- equals, hashCode ו‑toString.

### Shallow מול deep
records הם immutable **רדודים** (shallow) כברירת מחדל:
```java
// SHALLOW immutability: the reference cannot change, but the object it points to can
public record ShallowPoint(int[] coords) { }
ShallowPoint p = new ShallowPoint(new int[]{1, 2});
p.coords()[0] = 99;   // ← Legal! Array itself is mutable.

// DEEP immutability: neither the reference nor the object it points to can change
public record DeepPoint(int x, int y) { }  // int is a value type — always deeply immutable
```
- בקורס מתמקדים ב‑immutability **עמוקה**. כלל אצבע: שדות של record מטיפוסים פרימיטיביים או immutable אחרים.
- **טיפוסים mutable:** מתעדים בעלות (ownership) ומספקים עותקים כשמשתפים.
- **טיפוסים immutable:** בטוחים לשיתוף חופשי, אבל יוצרים הרבה אובייקטים קצרי חיים. StringBuffer מול String הוא ה‑tradeoff הקלאסי.
