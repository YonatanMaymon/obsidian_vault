**Optional** הוא טיפוס [[Generics|גנרי]] שאומר "המתודה הזו אולי לא מחזירה ערך", במקום להחזיר null. הקורא חייב לטפל במקרה הריק.

```java
Optional<String> findOfLength(List<String> strings, int k) {
    for (String s : strings) {
        if (s.length() == k)
            return Optional.of(s);
    }
    return Optional.empty();
}

Optional<String> r = findOfLength(lst, 4);
boolean b = r.isPresent();
r.ifPresent(System.out::println);
String s = r.orElse("no value here");
```
- `Optional.of(x)` עוטף ערך, ו‑`Optional.empty()` מייצג היעדר ערך.
- `isPresent()` בודקת אם יש ערך. `ifPresent` מקבלת Consumer (עוד אסטרטגיה) ומפעילה אותו רק אם יש ערך. `orElse` מחזירה ערך ברירת מחדל כשאין ערך.
- [[reduce]] מחזירה Optional, כי ל‑Stream ריק אין תוצאה.
