**Map** הוא מבנה של זוגות מפתח→ערך, שבו כל מפתח מופיע פעם אחת. הוא חלק מ‑[[Java Collections Framework]], אבל לא יורש מ‑Collection.

- `put(key, value)` דורס ערך קיים של אותו מפתח.
- `get(key)` מחזיר null אם המפתח לא קיים.
- **מימושים:** HashMap בלי סדר, LinkedHashMap בסדר ההכנסה, TreeMap ממוין לפי המפתח. TreeMap משווה מפתחות עם compare/compareTo ולא עם equals, כמו [[TreeSet]].

```java
Map<String,String> map = new HashMap<>();
map.put("Dan",  "03-9516743");
map.put("Rita", "09-5076452");
map.put("Rita", "06-8201124");          // overwrites!
System.out.println(map.get("Rita"));    // 06-8201124
```

### מעבר על Map
Map עצמו אינו [[איטרטורים (Iterators)|Iterable]]. עוברים על `keySet()` (המפתחות) או על `entrySet()` (הזוגות):
```java
for (String key : map.keySet()) {
    System.out.println(key);
}

for (Map.Entry<String,String> e : map.entrySet()) {
    System.out.println(e.getKey() + ": " + e.getValue());
}
```
