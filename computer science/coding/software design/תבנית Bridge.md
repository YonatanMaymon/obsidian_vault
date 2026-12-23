**תבנית Bridge** היא [[תבנית Factory#תבניות עיצוב|תבנית עיצוב]] למחלקה שמשתנה בשני ממדים בלתי תלויים: היא מפרידה אותם לשתי היררכיות שמחוברות בשדה אחד, ה"גשר". בלשון ה‑Gang of Four: "Decouple an abstraction from its implementation so that the two can vary independently."

### הבעיה
מחסנית משתנה בשתי דרכים: איך הנתונים נשמרים (storage), ואיך המחסנית מתנהגת (behavior). עם [[ירושה (Inheritance)|ירושה]] בלבד, וב‑Java אין ירושה מרובה, כל צירוף הופך למחלקה משלו:

| <span class="ltr-table"></span>**Behavior ↓ / Storage →** | **ArrayList** | **LinkedList** | **Stacked** |
| --- | --- | --- | --- |
| Simple | ArrayListStack | LinkedListStack | StackedStack |
| Bounded | BoundedArrayListStack | BoundedLinkedListStack | BoundedStackedStack |
| LastModified | LastModArrayListStack | LastModLinkedListStack | LastModStackedStack |
| Sum | SumArrayListStack | SumLinkedListStack | SumStackedStack |

$4 \times 3 = 12$ מחלקות. כל התנהגות חדשה מוסיפה 3 מחלקות, כל סוג אחסון חדש מוסיף 4, והקוד של כל שורה מועתק שלוש פעמים.

### המבנה
![[Bridge stack example.excalidraw]]

- **Abstraction** (IStack): הממשק שהלקוח רואה. תתי‑המחלקות שלו (RefinedAbstraction: SimpleStack, BoundedStack…) הן ההתנהגויות.
- **Implementor** (IStackImpl): ממשק הייצוג. המימושים שלו (ConcreteImplementor: ArrayListStackImpl…) הם סוגי האחסון.
- ה‑Abstraction מחזיקה שדה מטיפוס Implementor (יחס has‑a) ומאצילה אליו כל פעולה. השדה הזה הוא הגשר.
- מה שמחברים דרך הגשר הוא מימוש שלם עם כמה מתודות, לא פונקציה אחת.

```java
interface IStack<T>     { void push(T e); void pop(); T top(); }
interface IStackImpl<T> { void insert(T e); void remove(); T getTop(); }

public class SimpleStack<T> implements IStack<T> {
    protected IStackImpl<T> impl;   // the bridge

    public SimpleStack(IStackImpl<T> impl) { this.impl = impl; }
    public void push(T e) { impl.insert(e); }
    public void pop()     { impl.remove(); }
    public T top()        { return impl.getTop(); }
}

public class LastModifiedStack<T> extends SimpleStack<T> {
    private Date lastModified = new Date();

    public LastModifiedStack(IStackImpl<T> impl) { super(impl); }
    public void push(T e) { lastModified = new Date(); super.push(e); }
    public void pop()     { lastModified = new Date(); super.pop(); }
    public Date getLastModified() { return lastModified; }
}

// pick a behavior and a storage when building the stack
LastModifiedStack<Integer> ls =
    new LastModifiedStack<>(new ArrayListStackImpl<>());
ls = new LastModifiedStack<>(new LinkedListStackImpl<>());   // same behavior, different storage
```
- כל פעולה של SimpleStack היא האצלה בשורה אחת. `impl` הוא protected כדי שתתי‑מחלקות יוכלו להשתמש בו.
- המימוש נבחר פעם אחת, בבנאי, על ידי מי שיוצר את המחסנית.
- LastModifiedStack לא יודעת איך הנתונים נשמרים: היא עובדת עם כל IStackImpl ונכתבת פעם אחת.

### מה מרוויחים
- התנהגויות וסוגי אחסון נוספים בנפרד, ומספר המחלקות גדל בסכום שלהם ולא במכפלה.
- BoundedStack (לכל היותר $n$ איברים) היא מחלקה חדשה אחת שיורשת מ‑SimpleStack ובודקת את הגודל לפני push. היא עובדת עם כל סוג אחסון, גם כזה שייכתב בעתיד. בלי Bridge צריך 3 מחלקות חדשות, ולוגיקת ההגבלה מועתקת לכל אחת.
- **החלטת תכנון:** כדי ש‑BoundedStack תבדוק את הגודל, IStackImpl צריך מתודת `size()`, או ש‑BoundedStack תחזיק מונה משלה. התנהגות חדשה עלולה לדרוש ממשק ייצוג רחב יותר.
- דוגמה נוספת: צורות (Circle, Square…) שכל אחת מצוירת ב‑OpenGL או ב‑DirectX. הצורה וה‑renderer הם שני ממדים בלתי תלויים.

להשוואה עם [[תבנית Strategy]] ראו [[תבנית Strategy#Strategy מול Bridge]].
