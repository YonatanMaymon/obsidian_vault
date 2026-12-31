**נקודת עצירה** (breakpoint) היא תמיכת חומרה ב‑debugger: ה‑debugger מחליף פקודה בתוכנית בפקודה `break`, שגורמת ל[[חריגות ופסיקות (Exceptions ו-Interrupts)|חריגה]] כשהיא מתבצעת.

- ה‑debugger מחליף פקודה כלשהי ב‑`break` ונותן לתוכנית לרוץ "חופשי".
- ביצוע `break` גורם לחריגה (קוד 9, BKPT, ב‑[[רגיסטרי EPC ו-Cause|Cause]]).
- ה‑exception handler מפעיל את ה‑debugger.
- ה‑debugger "מתקן" את התוכנית: מחזיר את הפקודה המקורית ומחכה לקלט מהמשתמש.
