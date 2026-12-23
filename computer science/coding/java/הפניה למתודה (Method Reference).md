**הפניה למתודה** (method reference) היא קיצור ל‑[[ביטוי Lambda|lambda]] שרק קורא למתודה קיימת. כמו lambda, גם היא יוצרת אובייקט שמממש [[ממשק פונקציונלי (Functional Interface)|ממשק פונקציונלי]].

| <span class="ltr-table"></span>**Kind** | **Method reference** | **Same as the lambda** |
| --- | --- | --- |
| Static method | `Integer::compare` | `(x, y) -> Integer.compare(x, y)` |
| Method of the argument | `String::compareToIgnoreCase` | `(x, y) -> x.compareToIgnoreCase(y)` |
| Method of an object | `System.out::println` | `x -> System.out.println(x)` |
| Constructor | `ArrayList::new` | `() -> new ArrayList<>()` |
