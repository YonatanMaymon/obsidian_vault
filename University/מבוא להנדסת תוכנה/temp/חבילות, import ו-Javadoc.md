**חבילה** (package) מקבצת מחלקות, **import** מאפשר לכתוב שמות קצרים, ו‑**Javadoc** מייצר תיעוד HTML מהערות `/** ... */`. (בשקפים: "for reference only".)

```java
// Declare package at top of file
package com.example.utils;

// Import a specific class
import java.util.Arrays;
// Import everything in java.util (non-recursive)
import java.util.*;

/** Returns the larger of x and y.
 *  @param x first value
 *  @param y second value
 *  @return  the larger value
 */
public static double max(double x, double y) { ... }
```

- שמות החבילות משקפים את מבנה התיקיות בדיסק.
- import הוא רק נוחות לקומפיילר לטובת קריאוּת: אפשר לכתוב ArrayList במקום java.util.ArrayList לאורך הקובץ. זה שונה מ‑`#include` של C/C++.
- לא צריך לייבא מחלקות מאותה חבילה או מ‑java.lang.
- קובצי **JAR** אורזים הרבה קובצי ‎.class להפצה.
- הכלי javadoc מייצר HTML מהערות `/** ... */`.
- תיעוד ה‑API המלא של Java SE 21: docs.oracle.com/en/java/javase/21/docs/api/
