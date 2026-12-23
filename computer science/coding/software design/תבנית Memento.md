**תבנית Memento** היא [[תבנית Factory#תבניות עיצוב|תבנית עיצוב]] לביטול פעולות (Ctrl+Z): לוקחים תמונת מצב (snapshot) של מצב האובייקט, שומרים אותה במקום כלשהו, ומשתמשים בה אחר כך כדי לחזור אחורה.

### תפקידים
- **Originator:** האובייקט שהמצב שלו נשמר. הוא יוצר את תמונות המצב ומשחזר את עצמו מהן.
- **Memento:** תמונת מצב [[אי-שינוי (Immutability)|immutable]]. קוד חיצוני לא יכול לקרוא או לשנות אותה.
- **Caretaker:** שומר mementos, למשל מחסנית undo, בלי להסתכל אף פעם בתוכם.

```java
record Memento(String state) {}            // Memento

class Editor {                             // Originator
    private String text = "";
    void type(String s) { text += s; }
    Memento save() { return new Memento(text); }
    void restore(Memento m) { text = m.state(); }
}

Deque<Memento> history = new ArrayDeque<>();   // Caretaker
var editor = new Editor();
editor.type("Hello");
history.push(editor.save());     // snapshot taken: "Hello"
editor.type(" world");           // text = "Hello world"
editor.restore(history.pop());   // undo, text = "Hello" again
```

### קשר לסריאליזציה
memento חי רק בזיכרון. אם עושים לו [[סריאליזציה (Serialization)|סריאליזציה]] לקובץ, תמונת המצב שורדת הפעלה מחדש, כמו שמירת משחק.
