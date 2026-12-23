**וריאנטיות** (variance) מתארת איך יחס תת-טיפוס בין טיפוסים עובר לטיפוסי מכולה שבנויים מהם.

נניח ש‑A תת-טיפוס של B, ו‑C טיפוס מכולה:

| **סוג** | **היחס בין `C<A>` ל‑`C<B>`** |
|---|---|
| **קו-וריאנטי (covariant)** | `C<A>` תת-טיפוס של `C<B>` (אותו כיוון) |
| **אינווריאנטי (invariant)** | אין יחס תת-טיפוס בין `C<A>` ל‑`C<B>` |
| **קונטרה-וריאנטי (contravariant)** | `C<B>` תת-טיפוס של `C<A>` (כיוון הפוך) |

### מערכים: קו-וריאנטיים
אפשר להציב `String[]` ל‑`Object[]`. זה עובר קומפילציה, אבל הכנסת טיפוס שגוי זורקת ArrayStoreException בזמן ריצה. זו תכונה פגומה, ועדיף להימנע ממנה בקוד חדש.
```java
String[] strArr = new String[5];
Object[] objArr = strArr;          // ok
objArr[0] = new Integer(12);       // ArrayStoreException!
```

### Generics: אינווריאנטיים
`List<String>` **אינו** תת-טיפוס של `List<Object>`, וההצבה נדחית בזמן קומפילציה. כך נמנעת שגיאת הריצה שמערכים מאפשרים.
```java
ArrayList<Object> lo = new ArrayList<String>();   // compile error
ArrayList<?> lw = new ArrayList<String>();        // ok
```
כשצריך גמישות, משתמשים ב‑[[ג'וקרים (Wildcards)]].
