**try‑with‑resources** היא צורה של try שסוגרת אוטומטית את המשאבים שמוצהרים בסוגריים שלה. המשאבים הם אובייקטים מטיפוס AutoCloseable. היא מחליפה בלוק [[חריגות (Exceptions)#finally|finally]] שסוגר משאבים ידנית.

```java
// Closing manually in finally
FileReader fr = new FileReader(path);
BufferedReader br = new BufferedReader(fr);
try {
    return br.readLine();
} finally {
    br.close();
    fr.close();
}

// try-with-resources
try (FileReader fr = new FileReader(path);
     BufferedReader br = new BufferedReader(fr)) {
    return br.readLine();
}
```
