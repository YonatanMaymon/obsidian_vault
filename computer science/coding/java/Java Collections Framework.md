**Java Collections Framework** היא ספריית האוספים של Java. **אוסף** (collection) הוא קבוצה של איברים. הספרייה בנויה סביב [[ממשקים (Interfaces)|ממשקים]] [[Generics|גנריים]], ויש בה שלושה חלקים: ממשקים, מימושים ואלגוריתמים.

### ממשקים ומימושים
![[Collection interfaces.excalidraw]]

- ל‑`Collection<E>`, שורש ההיררכיה, אין מימוש ישיר.
- [[Map ב-Java|Map]] לא יורש מ‑Collection.

| <span class="ltr-table"></span>**Interface** | **Ordered?** | **Duplicates?** | **Key Implementations** |
|---|---|---|---|
| `List<E>` | Yes (by index) | Yes | ArrayList, LinkedList |
| `Set<E>` | No | No | HashSet, TreeSet (sorted), LinkedHashSet (insertion order) |
| `Queue<E>` | usually FIFO; PriorityQueue orders by priority | Yes | ArrayDeque, LinkedList |
| `Map<K,V>` | No | Keys: No | HashMap, TreeMap (sorted), LinkedHashMap (insertion order) |
| SortedSet | Yes (natural) | No | TreeSet |
| SortedMap | Yes (natural) | Keys: No | TreeMap |

**מוסכמת שמות:** שם המימוש הוא מבנה הנתונים ואחריו הממשק: ArrayList, HashSet, TreeMap.

### הצהרה לפי ממשק
את סוג האיבר מציינים רק כשיוצרים את האוסף, והטיפוס הסטטי הוא הממשק:
```java
Set<String> s = new HashSet<>();   // interface = implementation
```
`s.add()` מפעילה את `HashSet.add()` ב‑[[פולימורפיזם]]. גם בפרמטרים עדיף ממשק:
```java
public void foo(HashSet<String> s) {…}   // OK, but…
public void foo(Set<String> s) {…}       // Much better!
```

### List ו‑Set
- List שומרת את סדר ההכנסה ומאפשרת כפילויות. יש בה `remove(int index)` שמוחקת לפי מיקום, ו‑`remove(Object o)` שמוחקת לפי ערך.
- Set דוחה כפילויות: אם `x.equals(y)` הוא true, x ו‑y הם אותו איבר.
- [[HashSet]] לא מבטיחה סדר. כשצריך סדר משתמשים ב‑[[TreeSet]] או ב‑LinkedHashSet.

```java
List<Integer> list = new ArrayList<>();
list.add(3); list.add(1); list.add(1);
list.remove(list.size() - 1);    // removes by index
System.out.println(list);        // [3, 1]

Set<Integer> set = new HashSet<>();
set.add(3); set.add(1);
set.add(Integer.valueOf(1));     // duplicate → ignored
System.out.println(set);         // [1, 3] or [3, 1]
```

על List עוברים עם [[איטרטורים (Iterators)|איטרטור]]: `list.iterator()`. `list.stream()` נותן [[Stream ב-Java|Stream]] של האיברים.

### אלגוריתמים
האלגוריתמים מוגדרים במחלקה **Collections**. העיקריים: `sort`, `binarySearch`, `reverse`, `shuffle`, `min`, `max`. כדי למיין אובייקטים צריך להגדיר עליהם סדר: [[Comparable ו-Comparator]].
