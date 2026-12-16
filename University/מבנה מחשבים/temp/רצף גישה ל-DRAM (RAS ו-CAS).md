**רצף הגישה ל‑[[DRAM (Dynamic RAM)|DRAM]]** שולח את הכתובת בשני חלקים על אותו פס כתובות: קודם השורה, שננעלת עם האות **RAS#** (Row Access Strobe), ואז העמודה, שננעלת עם **CAS#** (Column Address Strobe).

![[DRAM access path.excalidraw]]

### המבנה
- **Row Address Latch:** נועל את הכתובת שעל הפס כש‑RAS# מופעל, ומעביר אותה ל‑Row Address Decoder, שבוחר שורה ב[[מערך RAM (RAM Array)|מערך הזיכרון]].
- **Column Address Latch:** נועל את הכתובת שעל הפס כש‑CAS# מופעל, ומעביר אותה ל‑Column Address Decoder, שבוחר את העמודה ומחבר אותה לפס הנתונים (Data).

### הרצף
1. שמים את השורה על פס הכתובות.
2. מפעילים את RAS# כדי לנעול את השורה.
3. שמים את העמודה על פס הכתובות.
4. מחכים את ה‑RAS# to CAS# delay, ומפעילים את CAS# כדי לנעול את העמודה.
5. מקבלים את הנתונים על פס הנתונים אחרי השהיית ה‑CL (CAS Latency).

### תזמון
![[DRAM access timing.excalidraw]]

הפעלת RAS# או CAS# היא ירידה שלהם ל‑0.

| **פרמטר** | **משמעות** |
| --- | --- |
| $t_{RCD}$ (RAS to CAS Delay) | מחזורי השעון בין הפעלת RAS# להפעלת CAS# |
| CL (CAS Latency) | מחזורי השעון מהפעלת CAS# עד שהנתונים מוכנים |
| $t_{RP}$ (Row Precharge) | הזמן לסגור את השורה הנוכחית ולפתוח שורה חדשה |

- כמה זמן לוקחת גישה שלמה: [[זמן גישה ל-DRAM (Access Latency)]].
- גישה לכמה עמודות באותה שורה בלי לפתוח אותה מחדש: [[Page Mode DRAM]].
