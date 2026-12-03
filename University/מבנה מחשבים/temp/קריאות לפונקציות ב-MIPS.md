קריאה לפונקציה ב-[[ארכיטקטורת MIPS|MIPS]] משתמשת ב-jal וב-jr \$ra, ברגיסטרים \$a0–\$a3 ו-\$v0–\$v1 להעברת ארגומנטים וערכי החזרה, ובמחסנית כדי לשמור רגיסטרים.

### קפיצה וחזרה
- **ניסיון 1:** f קופצת ל-g עם j L_g, ו-g חוזרת עם j L_back.
- **ניסיון 2:** f שמה את כתובת החזרה ב-\$ra (la \$ra, L_back) ואז קופצת עם j L_g; g חוזרת עם jr \$ra.
- **בפועל:** jal L_g קופצת ומעדכנת את \$ra בפקודה אחת:

```
       …
       jal  L_g        # update $ra
       …
-------------------------
L_g:   …
       jr   $ra
```

- **ארגומנטים:** f מעבירה אותם ב-\$a0, \$a1, …. למשל g(x, y) כש-\$s0, \$s1 שומרים את x, y: move \$a0, \$s0, move \$a1, \$s1, ואז jal L_g.
- **ערך החזרה:** g מחזירה אותו ב-\$v0. למשל return 17 הוא li \$v0, +17 ואז jr \$ra.

### Caller-saved מול callee-saved
f הייתה באמצע חישוב כשקראה ל-g. באילו רגיסטרים g יכולה להשתמש?
- **כולם?** אז f צריכה לשמור הכול לפני הקריאה ולשחזר אחריה.
- **אף אחד?** אז g צריכה לשמור כל מה שהיא משנה ולשחזר לפני החזרה.
- **חלק!**
	- \$t0–\$t9 הם **caller-saved**: באחריות f.
	- \$s0–\$s7 הם **callee-saved**: באחריות g.
	- \$a0–\$a3 ו-\$v0–\$v1 משמשים להעברת ארגומנטים וערכי החזרה, ומטופלים כ-caller-saved.
	- \$ra נדרס ע"י jal, ולכן מטופל כ-caller-saved.
	- \$sp, \$gp, \$fp הם מצביעים חשובים, והם callee-saved.

### המחסנית
- שומרים במחסנית (סגמנט ה-Stack, LIFO). \$sp מצביע לראש המחסנית (= המילה האחרונה שהוקצתה).
- אי אפשר לסמוך על שום דבר מעבר ל-\$sp:
	- קודם מקצים, אחר כך שומרים.
	- קודם טוענים, אחר כך משחררים.
- המחסנית גדלה **כלפי מטה**.

```
# push $ra
addi $sp, $sp, -4
sw   $ra, ($sp)

# pop $ra
lw   $ra, ($sp)
addi $sp, $sp, +4
```

### מבנה טיפוסי של פונקציה
- **Prologue:** מקצים מקום במחסנית ושומרים את \$ra ואת רגיסטרי ה-callee-saved שהפונקציה משנה.
- **Epilogue:** משחזרים אותם, משחררים את המחסנית וחוזרים עם jr \$ra.
- לכל פונקציה יש **frame** משלה במחסנית: ה-frame של func1 (\$ra, \$s0, \$t3) נמצא מתחת ל-frame של func0, וה-frame של func2 יהיה מתחתיו.

```
L_func1: addi $sp, $sp, -12   # allocate 3 words on the stack
         sw   $ra, +8($sp)    # $ra will be overwritten by jal
         sw   $s0, +4($sp)    # $s0 is callee-saved, 
						      #so func1 must save it
         …
         sw   $t3, ($sp)      # $t3 is caller-saved, 
					          #so func1 should save it
         move $a0, $s2        # prepare arguments for call
         jal  L_func2
         move $s0, $v0        # do something with return value
         lw   $t3, ($sp)      # func2 might have changed it
         …
         lw   $s0, +4($sp)    # restore $s0, we changed it
         lw   $ra, +8($sp)    # restore $ra, we need it shortly
         addi $sp, $sp, +12   # restore stack
         jr   $ra             # Adiós! Continue executing func0
```

### דוגמה: strlen
```
unsigned int i = 0;
while (s[i] != 0)
    ++i;
return i;
```

```
strlen: addi $sp, $sp, -8
        sw   $ra, +4($sp)
        sw   $s0, ($sp)
        move $s0, $zero          # the loop index i
L_loop: add  $t0, $a0, $s0       # pointer to s[i]
        lb   $t1, ($t0)          # read s[i]
        beq  $t1, $0, L_done     # end of string?
        addi $s0, $s0, +1        # no, continue
        b    L_loop
L_done: move $v0, $s0            # return value
        lw   $s0, ($sp)
        lw   $ra, +4($sp)
        addi $sp, $sp, +8
        jr   $ra
```

- למה לשמור (ולשחזר) את \$ra? strlen לא קוראת לאף פונקציה.
- \$s0 הוא callee-saved. אם משתמשים במקומו ברגיסטר caller-saved (למשל \$t2), אפשר לוותר על כל הטיפול במחסנית, ושימוש ב-\$v0 במקום \$t2 חוסך move.

##### אופטימיזציות
מספר הפקודות שמתבצעות עבור מחרוזת באורך $n$:

| **גרסה** | **פקודות** | **מה השתנה** |
| --- | --- | --- |
| take #1 | $5+5n$ | בלי מחסנית, \$v0 משמש כ-i. יש שתי קפיצות בכל איטרציה (חוץ מהאחרונה), ואפשר לבטל אחת. |
| take #2 | $6+4n$ | קפיצה אחת לבדיקה (b L_start), ו-bne בסוף הלולאה. |
| take #3 | $6+4n$ | מתחילים מ-li \$v0, -1, וההגדלה בתחילת הלולאה. |
| סופית | $6+3n$ | מקדמים מצביע (\$t0) במקום אינדקס, ובסוף מחסרים ממנו את \$a0. |

```
strlen: addi $t0, $a0, -1
L_inc:  addi $t0, $t0, +1
        lb   $t1, ($t0)
        bne  $t1, $0, L_inc
        sub  $v0, $t0, $a0
        jr   $ra
```
