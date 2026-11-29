**enum** מגדיר טיפוס עם קבוצה קטנה וקבועה של ערכים בעלי שם (נוסף ב‑Java 5, 2004): קבועים בעלי שם עם בטיחות טיפוסים.

```java
public enum TrafficLightColor {
    RED, YELLOW, GREEN
}
TrafficLightColor light = TrafficLightColor.RED;
switch (light) {
    case RED:    System.out.println("Stop");  break;
    case YELLOW: System.out.println("Wait");  break;
    case GREEN:  System.out.println("Go");    break;
}
```

### למה לא int או String
- **בטיחות טיפוסים:** אי אפשר להעביר בטעות 47 כצבע, או "W" כציר (`enum Axis { X, Y }` שמשמש ב‑`IPoint.reflect`, ראו [[ממשקים (Interfaces)]]).
- **קריאות:** RED ולא מספר שמייצג אותו.

### שדות ומתודות
ל‑enum יכולים להיות שדות, בנאי ומתודות:
```java
public enum Suit {
    SPADES("Spades"), HEARTS("Hearts"),
    CLUBS("Clubs"),   DIAMONDS("Diamonds");

    private final String name;
    private Suit(String name) {   // constructor
        this.name = name;
    }
    public String getName() { return name; }
}
// PlayingCard bad = new PlayingCard(47, 2);  // ← won't compile!
```

### מאחורי הקלעים
enum הוא בעצם מחלקה עם מופעים `static final` ובנאי private. Java רק נותנת תחביר נקי יותר. שתי ההגדרות האלה שקולות:
```java
public enum Axis {
    X, Y
}

public class Axis {
    public static final Axis X = new Axis();
    public static final Axis Y = new Axis();
    private Axis(){ }
}
```
