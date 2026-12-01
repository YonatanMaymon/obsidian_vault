**enum** מגדיר טיפוס עם קבוצה קטנה וקבועה של ערכים בעלי שם: קבועים עם בטיחות טיפוסים.

```java
public enum TrafficLightColor { RED, YELLOW, GREEN }

TrafficLightColor light = TrafficLightColor.RED;
switch (light) {
    case RED:    System.out.println("Stop"); break;
    case YELLOW: System.out.println("Wait"); break;
    case GREEN:  System.out.println("Go");   break;
}
```

### למה לא int או String
- **בטיחות טיפוסים:** אי אפשר להעביר בטעות 47 או "W" במקום צבע.
- **קריאות:** RED ולא מספר שמייצג אותו.

### שדות ומתודות
ל‑enum יכולים להיות שדות, בנאי ומתודות:
```java
public enum Suit {
    SPADES("Spades"), HEARTS("Hearts");

    private final String name;
    private Suit(String name) { this.name = name; }
    public String getName() { return name; }
}
```

### מאחורי הקלעים
enum הוא מחלקה עם מופעים `static final` ובנאי private, כך שאי אפשר ליצור ערכים נוספים. שתי ההגדרות האלה כמעט שקולות:
```java
public enum Axis { X, Y }

public class Axis {
    public static final Axis X = new Axis();
    public static final Axis Y = new Axis();
    private Axis() { }
}
```
