**חוזה** (contract) מתעד את ההסכם המדויק בין ה‑client ל‑supplier (ראו [[ממשקים (Interfaces)#Client ו‑Supplier]]): תנאי קדם, תנאי סיום ואינווריאנטות.

### תנאי קדם ותנאי סיום
- **@pre (precondition):** מה ה‑client חייב להבטיח לפני הקריאה. ה‑supplier **לא** חייב לטפל בהפרות.
- **@post (postcondition):** מה ה‑supplier מבטיח אחרי קריאה תקינה. נכתב כביטוי בוליאני כשאפשר.

```java
/**
 * @pre  denominator != 0
 * @post ($ret * denominator + numerator % denominator) == numerator
 */
public static int divide(int numerator, int denominator) { ... }
```

### אינווריאנטה
**אינווריאנטה של מחלקה** היא חלק מהחוזה: תנאי שצריך להתקיים אחרי **כל** בנאי ואחרי **כל** מתודה ציבורית. למשל ל‑Rectangle: `bl.x <= tr.x && bl.y <= tr.y`.

### כלל הזהב
**מתודה לעולם לא בודקת את תנאי הקדם של עצמה.**
- אם מתודה מטפלת בקלט לא חוקי, הקלט כבר לא "לא חוקי": זה מקרה חוקי, וה‑@pre היה שגוי.
- הפרת תנאי קדם היא אשמת ה‑client. ל‑supplier אין שום חובה.
- כך מופרדים אימות קלט (תפקיד ה‑client) מהלוגיקה העסקית (תפקיד ה‑supplier).
- זה בניגוד ל"תכנות הגנתי" (לבדוק הכול): חוזים מחלקים אחריות ברורה.

```java
/**
 * @pre  "a is sorted in ascending order"
 * @post returns first index of x in a, or -1 if absent
 */
public static int findInSortedArray(int[] a, int x) { ... }
// If a is NOT sorted → supplier may return wrong result.  Whose fault? Client's.
```

### Spec-driven development
**הרעיון:** כותבים את המפרט (החוזה) לפני הקוד. הערות @pre/@post הן המפרט, והמימוש בא אחר כך. ה‑API הוא "אזרח ממדרגה ראשונה" ולא מחשבה מאוחרת.
- **עבודה במקביל:** ברגע שהחוזה מוסכם, client ו‑supplier יכולים לכתוב קוד במקביל.
- **בדיקוּת:** @pre מגדיר קלטים חוקיים ו‑@post את הפלט הצפוי, כך שהבדיקות "כותבות את עצמן" (ראו [[בדיקות תוכנה]]).
- **אשמה ברורה:** באג הוא הפרת תנאי קדם (client) או כישלון של תנאי סיום (supplier).

"Design by Contract" הוצג ע"י Bertrand Meyer ב‑Eiffel (1986). Java מאמצת את הרעיון באופן לא פורמלי דרך מוסכמות Javadoc.

##### תהליך העבודה
1. **כותבים את החוזה:** @pre ו‑@post ב‑Javadoc, והגוף נשאר stub או זורק.
2. **כותבים את הבדיקות:** @pre נותן קלטים חוקיים, ו‑@post את הטענה לבדוק.
3. **מממשים:** ממלאים את הגוף. החוזה לא משתנה: לא מרחיבים ולא מצמצמים אותו.

```java
/** Returns the index of the maximum element in arr.
 *  @pre  arr != null && arr.length > 0
 *  @post arr[$ret] >= arr[i] for all valid i
 */
public static int indexOfMax(int[] arr) { /* implement after agreeing on spec */ }
```

### חוזים בעידן ה‑AI
- **AI כ‑supplier:** נותנים ל‑AI חתימה ו‑@pre/@post, והוא מייצר מימוש. החוזה הוא ה‑prompt: מפרט עמום נותן קוד לא אמין.
- **אימות פלט ה‑AI:** קוד שנוצר ע"י AI יכול להיות שגוי. @post מאפשר לאמת אותו: מפרט ← קוד ← בדיקות שנגזרו מהמפרט.
- **מי הבעלים של המפרט:** AI יכול להציע חוזים, אבל אתם צריכים לקרוא, לאמת ולהיות בעלים שלהם.

לחוזים בירושה ראו [[עקרון ההחלפה וחוזים בירושה]].
