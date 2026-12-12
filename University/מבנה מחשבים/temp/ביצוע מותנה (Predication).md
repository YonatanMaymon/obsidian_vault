**ביצוע מותנה** (Predication) הוא חלופה לחיזוי קפיצות שהופכת [[סיכון בקרה (Control Hazard)|סיכון בקרה]] ל[[סיכון נתונים (Data Hazard)|סיכון נתונים]]: במקום branch, פקודה מבצעת השמה רק אם תנאי מתקיים.

- עובד טוב יותר כשאת התנאי אי אפשר לחזות בעזרת [[BTB (Branch Target Buffer)|BTB]].
- ב‑MIPS IV יש שתי פקודות כאלה, movz ו‑movn:

```
movz $d, $t, $s    <=>   if (t == 0) d = s;
movn $d, $t, $s    <=>   if (t != 0) d = s;
```

- למשל, את ה‑branch שמשמאל מחליפים בחישוב הערך החדש ובחירה מותנית שלו:

```
    add  $t0, $t1, $t2          add  $t0, $t1, $t2
    bne  $t0, $zero, cond       add  $t3, $t0, $a1
    add  $t0, $t0, $a1          movz $t0, $t0, $t3
cond:                           div  $t4, $t0
    div  $t4, $t0
```

- ב‑x86 יש פקודה דומה, cmov; ב‑ARM יש predication מתקדם.
