Java היא שפה עילית שאינה תלויה בפלטפורמה: הקוד עובר **הידור** (compilation) ל‑bytecode, וה‑JVM מריץ אותו על כל מחשב. נקודת הכניסה לתוכנית היא המתודה main.

### הידור ל‑bytecode
1. **פיתוח:** הקומפיילר (javac) בודק את הקוד (‎.java), מדווח על שגיאות ומייצר bytecode (‎.class).
2. **ריצה:** ה‑JVM (Java Virtual Machine) של המחשב מריץ את ה‑bytecode.

- **למה קומפיילר?** מפרש לבדו (כמו ב‑Python) איטי יותר, ושגיאות מתגלות רק בזמן ריצה.
- **למה לא ישר לחומרה?** ה‑bytecode הוא פקודות ל"מכונה וירטואלית כללית", בלי הנחות על מעבד או מערכת הפעלה. לכן תוכנית שהודרה פעם אחת רצה בכל מקום שיש בו JVM (**ניידות**).

```
javac HelloWorld.java    # compile
java HelloWorld          # run
```

### המתודה main
```java
public class HelloWorld {
    public static void main(String[] args) {
        System.out.println("Hello World");
    }
}
```
- `java HelloWorld` מריץ את main של המחלקה HelloWorld. היא static כי עדיין אין אובייקט (ראו [[מתודות סטטיות ומתודות מופע]]).
- ארגומנטים משורת הפקודה מגיעים ב‑args כמחרוזות: `java MyProgram hello 5` נותן `args[1]="5"`. ממירים לפי הצורך עם `Integer.parseInt`.

### חבילות ו‑import
- **חבילה** (package) מקבצת מחלקות, ושמה משקף את מבנה התיקיות: `package com.example.utils;` בראש הקובץ.
- **import** רק מאפשר לכתוב שם קצר (ArrayList במקום java.util.ArrayList). בניגוד ל‑`#include` של C, שום קוד לא מועתק.
- לא צריך לייבא מאותה חבילה או מ‑java.lang. `import java.util.*;` מייבא את כל החבילה, לא רקורסיבית.
- קובץ **JAR** אורז הרבה קובצי ‎.class להפצה.

### הערות ו‑Javadoc
- `// ...` ו‑`/* ... */`: הערות רגילות.
- `/** ... */`: הערות תיעוד. הכלי javadoc מייצר מהן תיעוד HTML, עם תגיות כמו `@param` ו‑`@return`.
