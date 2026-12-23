**הערכה עצלה** (lazy evaluation): [[Stream ב-Java|Stream]] לא מבצע אף שלב עד שפעולה סופית מבקשת איברים. הפעולה הסופית מושכת את האיברים דרך הצינור **אחד אחד**: כל איבר עובר את כל הצינור לפני שהבא מתחיל, והשלבים לא רצים כמעברים נפרדים.

```java
List<Integer> ints = Arrays.asList(1, 2, 3, 4, 5);
ints.stream()
    .map(x -> {
        System.out.println("map " + x);
        return x * x; })
    .filter(x -> {
        System.out.println("filter " + x);
        return x > 10; })
    .forEach(x -> System.out.println("terminal " + x));
```
```
map 1 → filter 1
map 2 → filter 4
map 3 → filter 9
map 4 → filter 16 → terminal 16
map 5 → filter 25 → terminal 25
```
בלי ה‑forEach לא מודפס **כלום**, כי אין פעולה סופית שמבקשת איברים.

### sorted
`sorted` חייבת לאסוף את **כל** האיברים לפני שהיא מעבירה את הראשון הלאה. לכן הסדר בין השלבים משנה: filter לפני sorted משאיר לה פחות איברים ופחות השוואות.
```java
List<Integer> ints = Arrays.asList(5, 4, 3, 2, 1, 6);
ints.stream()
    .filter(x -> x % 2 == 0)
    .peek(x -> System.out.println("peek " + x))
    .sorted((x, y) -> {
        System.out.println("comparing: " + x + "," + y);
        return Integer.compare(x, y); })
    .forEach(System.out::println);
// peek 4, peek 2, peek 6, then 3 comparisons, then 2, 4, 6
```
אם filter בא אחרי sorted, sorted רואה את כל 6 האיברים ומבצעת יותר השוואות.
