**גישה חופפת ל‑TLB ול‑cache** (overlapped TLB and cache access) היא אופטימיזציה שבה ניגשים ל‑[[זיכרון מטמון (Cache)|cache]] במקביל ל[[תרגום כתובות (Address Translation)|תרגום הכתובת]] ב‑[[TLB (Translation Lookaside Buffer)|TLB]], כשמספר ה‑set נמצא כולו בתוך ה‑page offset.

### הרעיון
- מניחים שמספר ה‑set (set#) נמצא בתוך ה‑page offset.
- **התצפית:** ה‑set# ידוע מיד, לפני התרגום.
- לכן אפשר לגשת ל‑cache במקביל לתרגום.
- כשהתרגום מסתיים, משווים את הביטים העליונים (הפיזיים) ל‑tags.

![[Overlapped TLB and cache address views.excalidraw]]

- בציור: כתובת פיזית של 32 ביט. מבחינת הזיכרון הווירטואלי היא PPN (ביטים 31–12) ו‑page offset (11–0); מבחינת ה‑cache היא tag (31–12), set (11–6) ו‑disp (5–0). ראו [[חלוקת הכתובת במטמון (Tag, Set, Offset)]].
- בחומרה: ה‑VPN מתחלק ל‑TLB tag ול‑TLB index, וה‑page offset ל‑index (ה‑set# של L1) ול‑offset. ה‑TLB וה‑L1 נבדקים במקביל, וה‑PPN שיוצא מה‑TLB מושווה ל‑tags של ה‑set ב‑L1.

### המגבלה
$$
\text{Way size} = \text{Line size} \times \#\text{sets} \le \text{Page size}
$$

כלומר:

$$
\text{Cache size} \le \text{Page size} \times \text{Associativity}
$$
