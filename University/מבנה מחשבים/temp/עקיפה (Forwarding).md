**עקיפה** (Forwarding, נקראת גם bypass) היא פתרון ל[[סיכון נתונים (Data Hazard)|סיכוני נתונים]] ב[[צנרת MIPS|צנרת]]: לא מחכים שהתוצאה תיכתב לקובץ הרגיסטרים, אלא משתמשים בה מיד כשהיא מחושבת.

![[Forwarding paths.excalidraw]]

- sub \$2, \$1, \$3 מחשבת את \$2 ב‑EX. הפקודות and ו‑or שאחריה מקבלות את הערך ישר לכניסת ה‑ALU: מ‑EX/MEM ומ‑MEM/WB.
- את העקיפה מ‑WB ל‑ID אפשר לעשות בתוך קובץ הרגיסטרים: [[קובץ רגיסטרים שקוף]].

### יחידת העקיפה
- לפני כל כניסה של ה‑ALU יש MUX עם שלושה מקורות, שנבחר ע"י **ALUSelA** / **ALUSelB**:
	- 0 = הערך שנקרא מקובץ הרגיסטרים (מ‑ID/EX).
	- 1 = תוצאת ה‑ALU של הפקודה הקודמת (מ‑EX/MEM).
	- 2 = הערך שנכתב ב‑WB (מ‑MEM/WB).
- **יחידת העקיפה** (Forwarding Unit) משווה את רגיסטרי המקור של הפקודה ב‑EX (Rs ו‑Rt, שעוברים ב‑ID/EX) לרגיסטרי היעד של הפקודות ב‑MEM וב‑WB (EX/MEM.Rd ו‑MEM/WB.Rd), ומתחשבת ב‑RegWrite שלהן.

### לוגיקת העקיפה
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

### סיבוכים
- שני האופרנדים יכולים להיות מעורבים בסיכון.
- אופרנד אחד יכול להיות מעורב בכמה סיכונים:

```
add $1, $1, $2
add $1, $1, $3
add $1, $1, $4      # $1 is in EX/MEM (from line 2) and in MEM/WB (from line 1)
```

- צריך לעקוף את הערך העדכני ביותר, של הפקודה הקרובה ביותר (מ‑MEM). לכן העקיפה מ‑WB מותנית ב‑ALUSel ≠ 1: היא מתבצעת רק כשאין עקיפה מ‑MEM.

### העתקה מזיכרון לזיכרון
- כש‑load מגיע מיד לפני store של אותו ערך (העתקה מזיכרון לזיכרון), אפשר להימנע מהשהיה בעזרת עקיפה מ‑MEM/WB לכניסת הנתונים של זיכרון הנתונים:

```
lw $1, 4($2)
sw $1, 4($3)
```

### מגבלה
- אי אפשר תמיד לעקוף: lw מוציאה את הנתון רק בסוף MEM, והפקודה שאחריה צריכה אותו כבר באותו מחזור ב‑EX. במקרה כזה צריך [[השהיית צנרת (Stall)|השהיה]].
