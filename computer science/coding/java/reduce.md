**reduce** היא פעולה סופית של [[Stream ב-Java|Stream]] שמצרפת את כל האיברים לערך אחד בעזרת `BinaryOperator<T>` (ראו [[ממשקים פונקציונליים סטנדרטיים]]). היא מחזירה [[Optional]]:
- Stream ריק → `Optional.empty()`.
- איבר אחד → Optional שמכיל אותו.

```java
List<Integer> ints = Arrays.asList(1, 2, 3, 4, 5);

Optional<Integer> product = ints.stream()
    .reduce((x, y) -> x * y);     // Optional[120]

Optional<Integer> sumOfSquares = ints.stream()
    .map(x -> x * x)
    .reduce(Integer::sum);        // Optional[55]
```
מחליפים את האופרטור ומקבלים צבירה אחרת: זו עוד [[תבנית Strategy|Strategy]].
