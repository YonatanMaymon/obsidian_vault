**Collectors** היא מחלקה של אוספים מוכנים ל‑`collect`, הפעולה הסופית של [[Stream ב-Java|Stream]] שאוספת את האיברים לתוצאה אחת, כמו רשימה, Map או ממוצע:
- `Collectors.toList()`: רשימה.
- `Collectors.groupingBy(Function)`: Map שבו התוצאה של הפונקציה היא המפתח, והערך הוא רשימת האיברים שקיבלו אותה. סדר המפתחות ב‑HashMap שמתקבל עשוי להשתנות.
- `Collectors.partitioningBy(Predicate)`: `Map<Boolean, List>` שמחלק את האיברים לפי התנאי.
- `Collectors.averagingDouble(Function)`: מפעיל את הפונקציה על כל איבר ומחשב את הממוצע.

```java
List<String> beatles = Arrays.asList("John", "Paul", "George", "Ringo");
Map<Integer, List<String>> byLength = beatles.stream()
    .collect(Collectors.groupingBy(String::length));
// {4=[John, Paul], 5=[Ringo], 6=[George]}

Map<Boolean, List<Integer>> parts = Stream.iterate(1, x -> x + 1)
    .limit(5)
    .map(x -> x * x)
    .collect(Collectors.partitioningBy(x -> x > 10));
// {false=[1, 4, 9], true=[16, 25]}

Double d = Stream.iterate(1, x -> x + 1)
    .limit(5)
    .collect(Collectors.averagingDouble(x -> x * x));
// 11.0: the average of 1, 4, 9, 16, 25
```
