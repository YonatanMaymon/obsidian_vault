**תרגום כתובות** (address translation) הוא המעבר מכתובת וירטואלית (VA) לכתובת פיזית (PA) ב[[זיכרון וירטואלי (Virtual Memory)|זיכרון וירטואלי]]: מספר הדף הווירטואלי מוחלף במספר הדף הפיזי, וה‑offset בתוך הדף נשאר.

### מבנה הכתובת
- **כתובת וירטואלית** (64 ביט): VPN (Virtual Page Number) בביטים 63–12, ו‑page offset בביטים 11–0.
- **כתובת פיזית** (32 ביט): PPN (Physical Page Number) בביטים 31–12, ואותו page offset בביטים 11–0.
- ה‑VPN הוא אינדקס ב‑[[טבלת דפים (Page Table)|טבלת הדפים]], וה‑PPN נלקח מה‑PTE שנמצא שם.

![[Virtual to physical address translation.excalidraw]]

### המסלול המלא
- קודם מחפשים את התרגום ב‑[[TLB (Translation Lookaside Buffer)|TLB]]; בהחטאה ב‑STLB (ה‑TLB של "L2"); ובהחטאה גם שם ניגשים לטבלת הדפים בזיכרון.
- עם הכתובת הפיזית ניגשים ל‑[[מטמון רב-רמתי (Multi-level Cache)|cache]]: ל‑L1, בהחטאה ל‑L2, ובהחטאה גם שם לזיכרון הראשי.

![[TLB and cache access flow.excalidraw]]

- כשהתרגום נכשל: [[Page Fault ו-Segmentation Fault]].
- כדי לא לחכות לתרגום לפני הגישה ל‑cache: [[גישה חופפת ל-TLB ולמטמון]], [[מטמון וירטואלי (VIVT)]].
