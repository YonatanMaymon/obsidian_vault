כל [[חריגות (Exceptions)|חריגה]] ב‑Java היא Throwable. החריגות מתחלקות ל‑**checked**, שהקומפיילר מחייב להצהיר עליהן או לטפל בהן, ול‑**unchecked**, שלא.

![[Exception hierarchy.excalidraw]]

| **חריגות checked** | **חריגות unchecked** |
| --- | --- |
| תת‑מחלקה של Exception, אבל לא של RuntimeException | תת‑מחלקה של RuntimeException או של Error |
| חובה להצהיר (`throws`) או לטפל (try‑catch) | אין חובה להצהיר או לטפל |
| הקומפיילר אוכף בזמן קומפילציה | אפשר לתפוס אותן, אבל בדרך כלל הן מעידות על טעות תכנות |
| מקרי קצה צפויים שאפשר להתאושש מהם | באגים, או בעיות JVM שאי אפשר להתאושש מהן |
| IOException, FileNotFoundException, SQLException | NullPointerException, ArrayIndexOutOfBoundsException, OutOfMemoryError |

להגדרת חריגה חדשה מכל סוג ראו [[חריגות (Exceptions)#חריגה חדשה]].
