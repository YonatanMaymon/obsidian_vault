**Stream** הוא רצף של איברים שתומך בפעולות צבירה (aggregate operations): סינון, המרה וצמצום. הוא בנוי כצינור (pipeline): מקור → פעולות ביניים → פעולה סופית אחת, וכל שלב מקבל אסטרטגיה בצורת [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]].

```java
ints.stream()                       // source
    .map(x -> x * x)                // Function
    .filter(x -> x % 2 == 0)        // Predicate
    .forEach(System.out::println);  // Consumer
```
- הקוד נקרא כמו משפט: מקור → המרה → המרה → תוצאה.
- Stream יכול לרוץ סדרתית או במקביל.
- Stream הוא [[הערכה עצלה (Lazy Evaluation)|עצל]]: שום דבר לא רץ עד הפעולה הסופית, וכל איבר עובר את כל הצינור לפני הבא.
- איזה ממשק כל פעולה מקבלת: [[ממשקים פונקציונליים סטנדרטיים]]. זה הסגנון של [[תכנות פונקציונלי]].

### פעולות ביניים ופעולות סופיות
| **פעולות ביניים** (intermediate) | **פעולות סופיות** (terminal) |
| --- | --- |
| מקבלות Stream ומחזירות Stream חדש | מסיימות את הצינור: אחריהן לא בא כלום |
| אפשר לשרשר אותן | מפיקות תוצאה או תופעת לוואי |
| map, filter, sorted, limit, skip, peek | forEach, collect, reduce, count, anyMatch, allMatch |

- `skip(n)` מדלגת על $n$ האיברים הראשונים, ו‑`limit(n)` משאירה רק את $n$ הראשונים.
- `peek` מפעילה Consumer על כל איבר שעובר בה, למשל הדפסה.
- `anyMatch`, `allMatch` ו‑`noneMatch` הן פעולות סופיות כמו forEach, אבל מחזירות boolean ויכולות לעצור מוקדם. anyMatch עוצרת בהתאמה הראשונה, גם ב‑[[Stream אינסופי]].
- `mapToInt(Integer::intValue).sum()` סוכמת Stream של Integer.
- צבירה לערך אחד: [[reduce]]. איסוף לרשימה, Map או ממוצע: [[Collectors]].

### כללי בטיחות
האסטרטגיות שמעבירים ל‑Stream צריכות לקיים את הכלל של Strategy טובה: התוצאה תלויה רק בקלט.
- **Non‑interfering:** לא משנים את מקור ה‑Stream בזמן שהצינור רץ.
- **Stateless:** התוצאה לא תלויה במצב שניתן לשינוי ועלול להשתנות במהלך הריצה.

```java
list.stream().forEach(x -> list.add(x));   // ✗ modifies the source
int[] seen = {0};
s.map(x -> x + seen[0]++);                  // ✗ depends on mutable state
```
