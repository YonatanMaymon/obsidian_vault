**EPC** (Exception Program Counter) ו‑**Cause** הם הרגיסטרים שבהם [[ארכיטקטורת MIPS|MIPS]] שומר, ב[[טיפול בחריגות (Exception Handling)|טיפול בחריגה]], את הכתובת של הפקודה שגרמה לחריגה ואת סוג החריגה.

### EPC
- החומרה שומרת בו את הכתובת של הפקודה שגרמה לחריגה.
- ה‑handler קורא אותו כדי לדעת לאן לחזור:

```
mfc0 $k0, $14   # $k0 = EPC value
```

### Cause
החומרה שומרת בו את קוד החריגה:

| <span class="ltr-table"></span>**Number** | **Name** | **Description** |
| --- | --- | --- |
| 0 | INT | Interrupt |
| 1–3 | | Virtual Memory related (TLB exceptions) |
| 4 | ADDRL | Load from illegal address |
| 5 | ADDRS | Store to illegal address |
| 8 | SYSCALL | syscall instruction executed |
| 9 | BKPT | break instruction executed |
| 12 | OVF | Arithmetic overflow |
| 13–… | | Floating point exceptions |

- קודים 1–3: חריגות של [[TLB (Translation Lookaside Buffer)|TLB]] ב‑[[זיכרון וירטואלי (Virtual Memory)|זיכרון וירטואלי]].
- קוד 8: [[קריאת מערכת (Syscall)|syscall]]; קוד 9: [[נקודת עצירה (Breakpoint)|break]].
