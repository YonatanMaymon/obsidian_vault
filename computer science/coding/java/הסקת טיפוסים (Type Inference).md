**הסקת טיפוסים** (type inference) היא השלמה של טיפוס שלא נכתב במפורש, בידי הקומפיילר. ב‑Java יש לה שתי צורות שחוסכות חזרה: diamond ו‑var.

### Diamond
`<>` ביצירת מופע של מחלקה [[Generics|גנרית]]: הקומפיילר מסיק את ארגומנט הטיפוס מהצד השמאלי.
```java
List<String> x = new ArrayList<>();   // inferred: ArrayList<String>
```

### var
הקומפיילר מסיק את הטיפוס של משתנה מקומי מהביטוי שמאתחל אותו:
```java
var cities = List.of("TLV", "NYC");   // inferred: List<String>
```

### var עם diamond
כשמשלבים את שניהם, לקומפיילר אין ממה להסיק את ארגומנט הטיפוס, והוא מסיק Object:
```java
var lst = new ArrayList<String>();    // ArrayList<String>
var lst = new ArrayList<>();          // ArrayList<Object> !
```
Diamond תמיד בטוח. עם var ובנאי גנרי, תמיד כותבים את ארגומנט הטיפוס.
