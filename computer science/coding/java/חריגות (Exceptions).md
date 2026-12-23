**חריגה** (exception) היא אובייקט רגיל מהמחלקה Throwable או מצאצא שלה. `throw` עוצר את הביצוע הרגיל בנקודה שבה הוא נקרא, והחריגה [[הפצת חריגות|עולה במחסנית הקריאות]] עד שמשהו תופס אותה. החריגות מתחלקות ל‑[[חריגות Checked ו-Unchecked|checked ו‑unchecked]].

### להצהיר או לטפל
על חריגה checked הקורא חייב לבחור אחת משתיים:
- **להצהיר** (declare): להוסיף `throws` לחתימה שלו ולהעביר את החריגה הלאה.
- **לטפל** (handle): לעטוף את הקריאה ב‑try‑catch.

הקומפיילר אוכף את זה: בלי אחת מהשתיים יש שגיאת קומפילציה.
```java
public static long fib(int n) throws Exception {
    if (n <= 0) {
        throw new Exception("Cannot calculate fib for a negative int");
    }
    ...
}

// Declare
public static void main(String[] args) throws Exception {
    System.out.println(fib(5));
}

// Handle
try {
    System.out.println(fib(-5));
} catch (Exception e) {
    System.out.println("Error: " + e.getMessage());
}
```
אם לא נזרקה חריגה, בלוק ה‑catch מדולג כולו.

### כמה בלוקי catch
```java
try {
    startFaucet();
    waterLawn();
} catch (BrokenPipeException e) {
    logProblem(e);
} catch (Exception e) {
    handleGeneric(e);
} finally {
    stopFaucet();   // always runs
}
```
כמה בלוקי catch מטפלים בסוגי חריגות שונים, ורק ה‑catch **הראשון** שמתאים רץ.

### finally
- בלוק finally רץ **תמיד**, בהצלחה ובכישלון, גם כשאף catch לא התאים והחריגה ממשיכה לעלות.
- משתמשים בו לניקוי: סגירת קבצים ושחרור משאבים. לסגירת משאבים יש צורה קצרה יותר: [[try-with-resources]].
- אפשר לכתוב try‑finally גם בלי catch.

### חריגה חדשה
חריגות הן אובייקטים רגילים, ולכן מגדירים סוג חדש ב‑[[ירושה (Inheritance)|ירושה]]:
- `extends Exception` נותן חריגה **checked**: הקוראים חייבים לטפל או להצהיר.
- `extends RuntimeException` נותן חריגה **unchecked**: הטיפול אופציונלי.
- כדאי לספק לפחות בנאי ריק ובנאי שמקבל String (ההודעה).

```java
class IncomparableException extends Exception {        // checked
    public IncomparableException() { super(); }
    public IncomparableException(String msg) { super(msg); }
}

class OverdraftException extends RuntimeException {     // unchecked
    private double amount;
    public OverdraftException(double amt) {
        super("Overdraft by " + amt);
        this.amount = amt;
    }
    public double getAmount() { return amount; }
}
```
`e.getMessage()` מחזירה את ההודעה, ו‑`e.printStackTrace()` מדפיסה את כל שרשרת הקריאות (שימושי לדיבוג).

### חריגות וירושה
מתודה דורסת יכולה לזרוק רק את אותן חריגות או צרות יותר: אף חריגה, את החריגה של המתודה הנדרסת, או תת‑טיפוס שלה. ראו [[עקרון ההחלפה וחוזים בירושה#כללי דריסה שהקומפיילר אוכף]].

לבדיקה שקוד זורק את החריגה הנכונה ראו [[בדיקת חריגות (assertThrows)]].
