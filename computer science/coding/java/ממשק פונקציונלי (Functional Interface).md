**ממשק פונקציונלי** (functional interface) הוא [[ממשקים (Interfaces)|ממשק]] עם מתודה מופשטת **אחת בדיוק**. כל ממשק כזה אפשר לממש עם [[ביטוי Lambda]] או עם [[הפניה למתודה (Method Reference)|הפניה למתודה]].

```java
@FunctionalInterface
interface NextGetter {
    Node nextNode(Node n);
}

NextGetter left = n -> n.getLeft();
```
- מותרות בו מתודות default ו‑static. רק המתודה המופשטת צריכה להיות אחת.
- `@FunctionalInterface` אופציונלי. כשהוא קיים, הקומפיילר בודק את הכלל.
- ממשק פונקציונלי הוא ממשק של [[תבנית Strategy|Strategy]] שמשפחת האלגוריתמים שלו נכנסת במתודה אחת.
- ל‑Java יש ממשקים מוכנים לצורות הנפוצות: [[ממשקים פונקציונליים סטנדרטיים]].

### להעביר את הצעד כפרמטר
סכום הערכים לאורך המסלול השמאלי בעץ, ואחר כך לאורך הימני:
- שתי מתודות נפרדות משכפלות קוד ונבדלות בקריאה אחת (`getLeft` מול `getRight`).
- דגל boolean מבטל את השכפול, אבל לא מתאים לצומת עם 4 ילדים או לצעד שדורש יותר משלב אחד.
- הפתרון: להעביר את החלק שמשתנה כאסטרטגיה, בצורת lambda.

```java
private int sumValues(Function<Node,Node> next) {
    int sum = 0;
    Node node = this.root;
    while (node != null) {
        sum += node.getValue();
        node = next.apply(node);
    }
    return sum;
}

public int sumLeftValues()  { return sumValues(n -> n.getLeft()); }
public int sumRightValues() { return sumValues(n -> n.getRight()); }
```
הלולאה נכתבת פעם אחת. ארבעה ילדים? מעבירים ארבעה lambdas שונים. צעד מורכב? כותבים גוף lambda ארוך יותר. הממשק הסטנדרטי `Function<Node,Node>` מחליף כאן את NextGetter, ואין צורך להגדיר ממשק חדש.
