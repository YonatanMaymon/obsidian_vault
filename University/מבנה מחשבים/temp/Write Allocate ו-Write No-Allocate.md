**Write Allocate** ו‑**Write No-Allocate** הן שתי מדיניות לכתיבה (store) שמחטיאה ב‑[[זיכרון מטמון (Cache)|cache]].

### Write Allocate
- טוענים את השורה ל‑cache (כמו בהחטאה בקריאה), ואז כותבים ל‑cache.
- ההנחה הסמויה: צפויות עוד כתיבות.
- מתאים ל‑[[Write-Through ו-Write-Back#Write-Back|Write-Back]].

### Write No-Allocate
- כותבים ישר לזיכרון הראשי.
- מתאים ל‑[[Write-Through ו-Write-Back#Write-Through|Write-Through]].

בניגוד להחטאה בקריאה, בהחטאה בכתיבה המעבד יכול להמשיך בביצוע.
