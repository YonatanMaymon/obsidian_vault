**עקיפה** (Forwarding, נקראת גם bypass) היא פתרון ל[[סיכון נתונים (Data Hazard)|סיכוני נתונים]] ב[[צנרת MIPS|צנרת]]: במקום לחכות שהתוצאה תיכתב לקובץ הרגיסטרים, משתמשים בה מיד כשהיא מחושבת.

![[Forwarding paths.excalidraw]]

- `sub $2, $1, $3` מחשבת את `$2` ב‑EX.
- הפקודות `and` ו‑`or` שאחריה מקבלות את הערך ישר לכניסת ה‑ALU: מ‑EX/MEM ומ‑MEM/WB.
- את העקיפה מ‑WB ל‑ID עושים בתוך קובץ הרגיסטרים: [[קובץ רגיסטרים שקוף]].

### יחידת העקיפה
לפני כל כניסה של ה‑ALU יש MUX עם שלושה מקורות. **ALUSelA** ו‑**ALUSelB** בוחרים ביניהם:

| **ALUSel** | **מקור** | **הערך** |
| --- | --- | --- |
| $0$ | ID/EX | הערך שנקרא מקובץ הרגיסטרים |
| $1$ | EX/MEM | תוצאת ה‑ALU של הפקודה הקודמת |
| $2$ | MEM/WB | הערך שנכתב ב‑WB |

**יחידת העקיפה** (Forwarding Unit) קובעת את ALUSel:
- משווה את רגיסטרי המקור של הפקודה ב‑EX (ReadReg1, ReadReg2 ב‑ID/EX).
- לרגיסטרי היעד של הפקודות ב‑MEM וב‑WB (WriteReg ב‑EX/MEM וב‑MEM/WB).
- עוקפת רק מפקודה שה‑RegWrite שלה דלוק.

```
procedure ForwardingUnit
    // from MEM to EX
    if EX/MEM.RegWrite and EX/MEM.WriteReg = ID/EX.ReadReg1 then
        ALUSelA ← 1
    if EX/MEM.RegWrite and EX/MEM.WriteReg = ID/EX.ReadReg2 then
        ALUSelB ← 1

    // from WB to EX
    if MEM/WB.RegWrite and ALUSelA ≠ 1
            and MEM/WB.WriteReg = ID/EX.ReadReg1 then
        ALUSelA ← 2
    if MEM/WB.RegWrite and ALUSelB ≠ 1
            and MEM/WB.WriteReg = ID/EX.ReadReg2 then
        ALUSelB ← 2
end procedure
```

### כמה סיכונים על אותו אופרנד
- שני האופרנדים יכולים להיות מעורבים בסיכון באותו זמן.
- גם אופרנד אחד יכול להיות מעורב בשני סיכונים:

```
add $1, $1, $2
add $1, $1, $3
add $1, $1, $4
```

- בפקודה השלישית, `$1` נמצא גם ב‑EX/MEM (מהשנייה) וגם ב‑MEM/WB (מהראשונה).
- עוקפים את הערך העדכני ביותר, של הפקודה הקרובה ביותר: מ‑MEM.
- לכן העקיפה מ‑WB מותנית ב‑$\text{ALUSel} \neq 1$.

### העתקה מזיכרון לזיכרון
כש‑`lw` מגיעה מיד לפני `sw` של אותו ערך, עוקפים מ‑MEM/WB לכניסת הנתונים של זיכרון הנתונים, וכך אין השהיה:

```
lw $1, 4($2)
sw $1, 4($3)
```

### מגבלה
אי אפשר תמיד לעקוף:
- `lw` מוציאה את הנתון רק בסוף MEM.
- הפקודה שאחריה צריכה אותו באותו מחזור, בתחילת EX.
- במקרה כזה צריך [[השהיית צנרת (Stall)|השהיה]].
