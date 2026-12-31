**מטמון וירטואלי** (virtually-addressed cache, או VIVT: Virtually Indexed Virtually Tagged) הוא [[זיכרון מטמון (Cache)|cache]] שניגשים אליו עם הכתובת הווירטואלית, כך ש[[תרגום כתובות (Address Translation)|תרגום הכתובת]] נדרש רק בהחטאה.

![[VIVT cache.excalidraw]]

- המעבד שולח את הכתובת הווירטואלית (VA) ל‑cache, ובהחטאה ה‑[[TLB (Translation Lookaside Buffer)|TLB]] מתרגם אותה לכתובת פיזית (PA) בשביל הזיכרון הראשי.

### בעיה 1: שני דפים וירטואליים לאותו דף פיזי
- שני דפים וירטואליים שממופים לאותו דף פיזי אסור שיהיו ב‑cache יחד.
- בהחטאה משתמשים ב‑**reverse TLB** כדי לוודא שאין כבר ב‑cache שורה אחרת שממופה לכתובת הפיזית של ההחטאה.

### בעיה 2: context switch
- צריך לרוקן את ה‑cache בכל context switch.
- לחלופין: מוסיפים את מזהה התהליך ל‑tag (כמו ב‑[[TLB (Translation Lookaside Buffer)#TLB והגנת זיכרון|TLB]]).
