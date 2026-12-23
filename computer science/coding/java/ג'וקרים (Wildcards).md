**ג'וקר** (wildcard, `?`) בפרמטר טיפוס מייצג "טיפוס כלשהו". הוא מחזיר גמישות ל‑[[Generics]], שהם [[וריאנטיות (Variance)|אינווריאנטיים]], בלי לוותר על בטיחות טיפוסים.

### ג'וקר לא חסום
`List<?>` היא "רשימה של משהו" ומקבלת כל רשימה. אפשר לקרוא איברים רק כ‑Object, ואי אפשר להוסיף איברים (חוץ מ‑null).
```java
void print(List<?> list) {
    for (Object o : list)
        System.out.println(o);
}
```
אי אפשר להתייחס לאיברים כטיפוס מסוים: `for (IShape n : list)` על `List<?>` לא עובר קומפילציה.

### חסם עליון
`List<? extends T>` מקבלת רשימה של T או של תת-טיפוס שלו. אפשר לקרוא איברים כ‑T ולקרוא למתודות של T, אבל אי אפשר להוסיף, כי הטיפוס המדויק לא ידוע. כותבים `extends` גם כש‑T הוא ממשק.
```java
double sumPerimeters(List<? extends IShape> list) {
    double total = 0.0;
    for (IShape n : list)
        total += n.perimeter();
    return total;
}
```
הפונקציה מקבלת `List<IShape>`, `List<Circle>` ו‑`List<Triangle>`.

### חסם תחתון
`List<? super T>` מקבלת רשימה של T או של טיפוס-על שלו. אפשר להוסיף T (או תת-טיפוס שלו), אבל איברים נקראים רק כ‑Object.
```java
boolean addItem(List<? super ColoredRectangle> lst, ColoredRectangle item) {
    return lst.add(item);   // safe
}
```
הפונקציה מקבלת `List<ColoredRectangle>`, `List<Rectangle>` ו‑`List<Object>`. עם `List<?>` או `List<? extends ...>` הקריאה ל‑`add` לא עוברת קומפילציה.

### PECS
**Producer Extends, Consumer Super** (Bloch): כשקוראים מהפרמטר (הוא "מייצר" איברים) משתמשים ב‑`extends`, וכשכותבים אליו (הוא "צורך" איברים) משתמשים ב‑`super`. ג'וקרים הם לפרמטרים בלבד; לא מחזירים טיפוס עם ג'וקר.

| <span class="ltr-table"></span>**Parameter type** | **Accepts** | **Read elements as** | **Add elements?** | **Use when** |
|---|---|---|---|---|
| `List<T>` | exactly `List<T>` | T | yes, T or subtype of T | method reads and writes |
| `List<? extends T>` | `List<T>`, `List<X>` where X is a subtype of T | T | no (only null) | producer: method reads |
| `List<? super T>` | `List<T>`, `List<S>` where T is a subtype of S | Object | yes, T or subtype of T | consumer: method writes |
| `List<?>` | any List | Object | no (only null) | only Object methods are used, or List methods that don't take a T as input |

דוגמה מה‑JDK: `Collections.copy(List<? super T> dest, List<? extends T> src)`.

מתי לכתוב ג'וקר ומתי פרמטר טיפוס: [[מתודות גנריות#פרמטר טיפוס מול ג'וקר]].
