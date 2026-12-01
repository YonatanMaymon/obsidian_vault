**Mutability** היא היכולת לשנות את נתוני האובייקט אחרי שנוצר. אובייקט **immutable** לא משתנה אחרי היצירה, ולכן בטוח לשתף אותו בלי **דליפת ייצוג** (representation leak).

### דליפת ייצוג
```java
Rectangle r = new Rectangle(new CartesianPoint(0,0), new CartesianPoint(5,5));
IPoint bl = r.bottomLeft();   // returns the internal field itself
bl.translate(10, 0);          // mutates the rectangle's corner
System.out.println(r.width()); // -5.0
```
המתודה החזירה הפניה לשדה פנימי, והקורא שינה אותו ושבר את ה‑[[חוזים (Design by Contract)#אינווריאנטה|אינווריאנטה]] של המלבן.

פתרונות:
1. **אובייקטים immutable:** בלי מתודות שמשנות. פעולה "משנה" מחזירה אובייקט חדש, כמו `toUpperCase()` של String. הפשוט והבטוח ביותר.
2. **שכפול הגנתי (defensive copying):** מחזירים עותק של השדה, והבנאי שומר עותק של הארגומנטים. קצת יותר תקורה.

### כללים למחלקה immutable
- כל השדות `private final`, ואין setters.
- שדה מטיפוס mutable: לא מחזירים אותו ולא שומרים ארגומנט חיצוני, אלא עותק.
- מונעים ירושה (מחלקה [[ירושה (Inheritance)#final|final]]), כדי שתת‑מחלקה לא תוסיף מצב שמשתנה.

### Records
**record** (Java 16+) הוא דרך תמציתית להגדיר מחלקה immutable שנושאת נתונים: `record Point(int x, int y) {}`. Java מייצרת אוטומטית שדות private final, בנאי, accessors (`x()`, `y()`), ו‑equals, hashCode ו‑toString.

### Shallow מול deep
- **Shallow:** ההפניה לא משתנה, אבל האובייקט שהיא מצביעה עליו כן. record הוא shallow immutable: ב‑`record P(int[] coords)` אפשר לכתוב `p.coords()[0] = 99`.
- **Deep:** גם האובייקטים שמוחזקים לא משתנים. כלל אצבע: שדות מטיפוסים פרימיטיביים או immutable בלבד.
- **Tradeoff:** אובייקטים immutable בטוחים לשיתוף חופשי, אבל יוצרים הרבה אובייקטים קצרי חיים (String מול StringBuilder). לטיפוסים mutable מתעדים מי הבעלים ומשתפים עותקים.
