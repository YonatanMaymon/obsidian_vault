**Stream אינסופי** הוא [[Stream ב-Java|Stream]] בלי סוף, שהאיברים שלו נוצרים לפי דרישה. הוא חייב `limit` או פעולה שעוצרת מוקדם כמו `anyMatch`; אחרת `forEach` רץ לנצח. ראו גם [[הערכה עצלה (Lazy Evaluation)]].

### Stream.iterate
מתחיל מערך ראשון ומפעיל שוב ושוב פונקציה על האיבר הקודם:
```java
boolean c = Stream.iterate(1, x -> x + 1)   // 1, 2, 3, ...
    .anyMatch(x -> x > 100);                // true: stops at the first match
```

### Stream.generate
מקבל `Supplier<T>` ומבקש ממנו כל איבר בתורו:
```java
class NaturalNumbers implements Supplier<Integer> {
    private int i = 0;
    public Integer get() {
        int res = i;
        i++;
        return res;
    }
}

Stream.generate(new NaturalNumbers())
    .limit(5)
    .reduce(Math::max)
    .ifPresent(System.out::println);   // 4

Stream.generate(new NaturalNumbers())
    .map(x -> x + 1)
    .forEach(System.out::println);     // 1, 2, 3, ... forever
```
ה‑Supplier שומר מצב, ולכן הוא מחלקה. חלופה בלי מצב: `Stream.iterate(1, x -> x + 1)`.
