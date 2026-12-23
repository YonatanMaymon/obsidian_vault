**ביטוי lambda** הוא דרך קצרה לממש [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]]: פרמטרים, חץ (`->`) וגוף. למשל `n -> n.getLeft()` או `(x, y) -> x + y`.

- טיפוסי הפרמטרים מוסקים מהממשק.
- הגוף הוא ביטוי אחד, או בלוק `{ ... return ...; }`.
- ב‑Python מעבירים את הפונקציה עצמה. ב‑Java תמיד מעבירים **אובייקט** שמממש ממשק פונקציונלי, ו‑lambda (או [[הפניה למתודה (Method Reference)|הפניה למתודה]]) רק יוצרת את האובייקט הזה.

### מול מחלקה אנונימית
```java
// Anonymous class
Comparator<String> c = new Comparator<String>() {
    public int compare(String a, String b) {
        return Integer.compare(a.length(), b.length());
    }
};
lst.sort(c);

// Lambda
lst.sort((a, b) -> Integer.compare(a.length(), b.length()));
```
המשמעות זהה: בשני המקרים נוצר אובייקט שמממש `Comparator<String>`.
