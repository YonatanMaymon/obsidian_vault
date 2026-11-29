**המרת טיפוסים** (casting) של הפניה מאפשרת לקרוא למתודות של ה[[פולימורפיזם#טיפוס סטטי וטיפוס דינמי|טיפוס הדינמי]] שלא מוגדרות בטיפוס הסטטי. רלוונטי רק לטיפוסי הפניה, לא לפרימיטיביים.

### עקרונות
- casting יוצר **הפניה נוספת** לאותו אובייקט.
- אפשר לעשות upcast או downcast בהיררכיה. כל המרה אחרת היא שגיאת קומפילציה.

### Upcast ו‑Downcast
- **Upcast (widening):** תמיד בטוח, ובדרך כלל implicit. מעלה בהיררכיה:
```java
ColoredRectangle cr = new … ;
Rectangle r = cr;  // implicit cast
```

- **Downcast (narrowing):** מפורש, ועלול להיכשל בזמן ריצה. יורד בהיררכיה:
```java
Rectangle r = new … ;
ColoredRectangle cr = (ColoredRectangle) r;    //explicit cast
```
- אם הטיפוס הדינמי של r הוא ColoredRectangle, או מחלקה ביחס is‑a איתה, הקוד רץ.
- אחרת (למשל r הוא Rectangle) נזרק בזמן ריצה **ClassCastException**.

### getClass מול instanceof
נניח של‑Polygon יש `maxSide()` שאינה חלק מ‑IShape, ורוצים את ה‑maxSide המקסימלי מבין הפוליגונים במערך IShape.
- **getClass():** `shape.getClass() == Polygon.class` נכון רק כשהטיפוס הוא **בדיוק** Polygon. Rectangle או Triangle לא ייכללו.
- **instanceof:** בודק יחס is‑a: המחלקה עצמה או תת‑מחלקה שלה (עובד גם לממשקים).

```java
for (IShape shape : shapeArr) {
    if (shape instanceof Polygon){
        tmpSide = ((Polygon)shape).maxSide();
        if (tmpSide > maxSide)
            maxSide = tmpSide;
    }
}
```

עשו downcast בזהירות!
