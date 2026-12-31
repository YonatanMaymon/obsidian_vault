**MESI** הוא [[קוהרנטיות זיכרון (Memory Coherence)#פרוטוקולי קוהרנטיות|פרוטוקול קוהרנטיות]] שמגדיר ארבעה מצבים לכל [[שורת מטמון (Cache Line)|שורת מטמון]], Modified, Exclusive, Shared ו‑Invalid, ואת המעברים ביניהם.

### המצבים
| <span class="ltr-table"></span>**State** | **Valid?** | **Owned?** | **Modified?** |
| --- | --- | --- | --- |
| Invalid (I) | NO | NA | NA |
| Shared (S) | YES | NO | NO |
| Exclusive (E) | YES | YES | NO |
| Modified (M) | YES | YES | YES |

### כללים
- כדי לשנות שורה, צריך קודם לקבל עליה **בעלות** (ownership).
- אסור ששורה תהיה modified ב‑cache אחד ובו-זמנית תימצא ב‑caches אחרים.

### מעברים
![[MESI state diagram.excalidraw]]

האירועים:
- **read, write:** קריאה או כתיבה של הליבה עצמה.
- **snoop:** קריאה של ליבה אחרת.
- **request ownership:** בקשת בעלות של ליבה אחרת.

המעברים:
- מ‑Invalid, read עובר ל‑Shared אם השורה משותפת (read shared), ול‑Exclusive אם לא (read not shared).
- write מכל מצב עובר ל‑Modified.
- snoop מעביר את Modified ואת Exclusive ל‑Shared.
- request ownership מכל מצב עובר ל‑Invalid.
- read ב‑Shared, Exclusive או Modified לא משנה את המצב.

### דוגמה
שתי ליבות עם cache מקומי ו‑cache משותף:

```
1. Memory: Mem[X] ≡ 25
2. Core 0: a = Mem[X]   # a = 25
3. Core 0: Mem[X] ≡ 35
4. Core 1: b = Mem[X]   # b = 35
     Snoop [X]  →  Core 0 writeback [X]
5. Core 1: Mem[X] ≡ 45
     Request ownership for [X]  →  Core 0 invalidate [X]
```

- בשלב 4 ליבה 0 רואה snoop, וכותבת את X (35) בחזרה ל‑cache המשותף.
- בשלב 5 ליבה 1 מבקשת בעלות, וליבה 0 מבטלת את העותק שלה.
- בסוף: אצל ליבה 0 השורה במצב I, אצל ליבה 1 במצב M עם 45, ב‑cache המשותף 35 ובזיכרון הראשי עדיין 25.
