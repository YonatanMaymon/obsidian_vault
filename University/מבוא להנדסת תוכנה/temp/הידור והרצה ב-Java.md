Java היא שפה עילית שאינה תלויה בפלטפורמה: הקוד עובר **הידור** (compilation) ל‑bytecode, וה‑JVM מריץ אותו על כל מחשב. נקודת הכניסה לתוכנית היא המתודה main.

### שני שלבים
1. כותבים קוד (‎.java).
2. **שלב הפיתוח:** הקומפיילר (javac) בודק את התחביר, מדווח על שגיאות ומייצר קובץ bytecode (‎.class). הקובץ לא קריא לבני אדם, ומבנהו מיועד להרצה ע"י המפרש של Java.
3. **שלב הריצה:** ה‑JVM (Java Virtual Machine), המפרש הספציפי של כל מחשב, מריץ את ה‑bytecode.

- **למה גם קומפיילר?** מפרש לבדו (כמו ב‑Python) מאט את הריצה, ושגיאות מתגלות רק בזמן ריצה.
- **למה לא לקמפל ישר לחומרה?** למחשבים שונים יש חומרה ומערכות הפעלה שונות, ואנחנו לא יודעים איפה התוכנית תרוץ. ה‑bytecode מכיל פקודות ל"מכונה וירטואלית כללית", בלי הנחות על המעבד, מערכת ההפעלה או הזיכרון.
- **ניידות (portability):** תוכנית שנכתבה והודרה במחשב אחד רצה על כל מחשב שמותקן בו JVM.

```
javac HelloWorld.java    # compile
java HelloWorld          # run
```

### המתודה main
```java
public class HelloWorld {
    public static void main(String[] arguments) {
        System.out.println("Hello World");
    }
}
```
- נקודת הכניסה של התוכנית: `java HelloWorld` גורם ל‑JVM לחפש את main במחלקה HelloWorld (בקובץ HelloWorld.java).
- `public`: נגישה ממחלקות אחרות. `static`: שייכת למחלקה ולא לאובייקט. `void`: בלי ערך החזרה. `String[] arguments`: ארגומנטים מהשורה.
- **ארגומנטים לתוכנית:** ב‑`java MyProgram hello 5 true false` מתקבל `args[0]="hello"`, `args[1]="5"` וכו'. כולם מחרוזות, וממירים לפי הצורך עם `Integer.parseInt`, `Boolean.parseBoolean`.

### הערות
- `// ...` ו‑`/* ... */`: הערות רגילות.
- `/** ... */`: הערות תיעוד ל‑Javadoc, עם תחביר מיוחד (למשל `@author`). ראו [[חבילות, import ו-Javadoc]].
