**המרת טיפוסים** (casting) של הפניה מאפשרת לקרוא למתודות של ה[[פולימורפיזם#טיפוס סטטי וטיפוס דינמי|טיפוס הדינמי]] שלא מוגדרות בטיפוס הסטטי. ה‑cast יוצר **הפניה נוספת** לאותו אובייקט, ולא משנה את האובייקט.

### Upcast ו‑Downcast
אפשר להמיר רק למעלה או למטה בהיררכיה. כל המרה אחרת היא שגיאת קומפילציה.
- **Upcast (widening):** למעלה בהיררכיה. תמיד בטוח, ולכן אוטומטי: `Rectangle r = cr;`.
- **Downcast (narrowing):** למטה בהיררכיה. חייב להיות מפורש, ועלול להיכשל בזמן ריצה:
```java
Rectangle r = ... ;
ColoredRectangle cr = (ColoredRectangle) r;
```
אם הטיפוס הדינמי של r הוא ColoredRectangle או תת‑מחלקה שלה, זה עובד. אחרת נזרקת **ClassCastException**.

### instanceof מול getClass
לפני downcast בודקים את הטיפוס:
- `x instanceof Polygon` בודק יחס is‑a: Polygon או כל תת‑מחלקה שלה (עובד גם לממשקים).
- `x.getClass() == Polygon.class` נכון רק כשהטיפוס הוא **בדיוק** Polygon.

```java
for (IShape shape : shapes) {
    if (shape instanceof Polygon) {
        double side = ((Polygon) shape).maxSide();
        ...
    }
}
```
downcast תכוף הוא סימן שכדאי להעביר את הפעולה לממשק ולהשתמש ב‑[[פולימורפיזם]].
