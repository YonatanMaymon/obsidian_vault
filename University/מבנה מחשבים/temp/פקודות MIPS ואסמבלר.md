סקירה של פקודות [[ארכיטקטורת MIPS|MIPS]] לפי קבוצות, ושל ה**אסמבלר** שמתרגם אסמבלי לבינארי ומרחיב pseudo-instructions. בטבלאות, + בעמודה P מסמן pseudo-instruction.

### אריתמטיקה ולוגיקה
| <span class="ltr-table"></span>**P** | **Op** | **Operands** | **Description** |
| --- | --- | --- | --- |
| + | abs | dst, src | dst = \|src\| |
|  | add(iu) | dst, src1, src2 | dst = src1 + src2 |
| + | div(u) | dst, src1, src2 | dst = src1 / src2 |
|  | div(u) | src1, src2 | lo = src1 / src2, hi = src1 % src2 |
|  | mult(u) | src1, src2 | hi:lo = src1 * src2 |
| + | mul | dst, src1, src2 | dst = src1 * src2 |
| + | neg(u) | dst, src | dst = - src |
| + | rem(u) | dst, src1, src2 | dst = src1 % src2 |
|  | sub(u) | dst, src1, src2 | dst = src1 - src2 |

| <span class="ltr-table"></span>**P** | **Op** | **Operands**    | **Description**        |
| ------------------------------------ | ------ | --------------- | ---------------------- |
|                                      | and(i) | dst, src1, src2 | dst = src1 & src2      |
|                                      | nor    | dst, src1, src2 | dst = ~(src1 \| src2)  |
| +                                    | not    | dst, src        | dst = ~src             |
|                                      | or(i)  | dst, src1, src2 | dst = src1 \| src2     |
| +                                    | rol    | dst, src1, src2 | Rotate Left            |
| +                                    | ror    | dst, src1, src2 | Rotate Right           |
|                                      | sll(v) | dst, src1, src2 | Shift Left Logical     |
|                                      | sra(v) | dst, src1, src2 | Shift Right Arithmetic |
|                                      | srl(v) | dst, src1, src2 | Shift Right Logical    |
|                                      | xor(i) | dst, src1, src2 | dst = src1 ^ src2      |

### Set, Jump ו-Branch
| <span class="ltr-table"></span>**P** | **Op** | **Operands** | **Description** |
| --- | --- | --- | --- |
| + | seq(i) | dst, src1, src2 | dst = (src1 == src2) |
| + | sge(i) | dst, src1, src2 | dst = (src1 >= src2) |
| + | sgt(i) | dst, src1, src2 | dst = (src1 > src2) |
| + | sle(i) | dst, src1, src2 | dst = (src1 <= src2) |
|  | slt(iu) | dst, src1, src2 | dst = (src1 < src2) |
| + | sne(i) | dst, src1, src2 | dst = (src1 != src2) |
|  | j | off | Jump |
|  | jr | src | Jump register |
|  | jal | off | Jump and link |
|  | jalr | src | Jump and link register |

| <span class="ltr-table"></span>**P** | **Op** | **Operands** | **Description** |
| --- | --- | --- | --- |
| + | b | label | Branch (unconditional) |
|  | beq | src1, src2, label | Branch if src1 == src2 |
| + | bge | src1, src2, label | Branch if src1 >= src2 |
| + | bgt | src1, src2, label | Branch if src1 > src2 |
|  | bgtz | src, label | Branch if src > 0 |
| + | ble | src1, src2, label | Branch if src1 <= src2 |
|  | blez | src, label | Branch if src <= 0 |
| + | blt | src1, src2, label | Branch if src1 < src2 |
|  | bne | src1, src2, label | Branch if src1 != src2 |

### Load, Store, Move ושונות
| <span class="ltr-table"></span>**P** | **Op** | **Operands**    | **Description**      |
| ------------------------------------ | ------ | --------------- | -------------------- |
|                                      | lb(u)  | dst, src, off   | Load byte            |
|                                      | lh(u)  | dst, src, off   | Load half-word       |
|                                      | lw     | dst, src, off   | Load word            |
|                                      | sb     | src1, src2, off | Store byte           |
|                                      | sh     | src1, src2, off | Store half-word      |
|                                      | sw     | src1, src2, off | Store word           |
|                                      | lui    | dst, imm        | Load upper immediate |
| +                                    | li     | dst, imm        | Load immediate       |
| +                                    | la     | dst, off        | Load address         |

| <span class="ltr-table"></span>**P** | **Op** | **Operands** | **Description** |
| --- | --- | --- | --- |
|  | mfhi | dst | dst = hi |
|  | mflo | dst | dst = lo |
|  | mthi | src | hi = src |
|  | mtlo | src | lo = src |
| + | move | dst, src | dst = src |
| + | nop |  | No operation |
|  | trap | imm | System call |
|  | rfe |  | Return from exception |

### אסמבלר
- בני אדם מעדיפים לקרוא ולכתוב אסמבלי, לא בינארי, ומשתמשים בשמות משתנים וב-labels בקוד.
- ה**אסמבלר** (assembler) מתרגם אסמבלי של MIPS לבינארי של MIPS. התהליך ההפוך נקרא disassembly, ומתבצע ע"י **disassembler**.
- האסמבלר יכול לעשות דברים פשוטים בשביל המתכנת ("syntactic sugar"):
	- לחשב offsets מ-labels של קוד ונתונים.
	- להחליף קבועים סימבוליים בערך שלהם ("#define").
	- לתרגם pseudo-instructions לרצף קצר של פקודות אמיתיות.
- רגיסטר \$1 (= \$at) שמור לשימוש האסמבלר.

### דוגמאות ל-pseudo-instructions
| <span class="ltr-table"></span>**Pseudo-instruction** | **Actual instructions** |
| --- | --- |
| move \$s0, \$s1 | add \$s0, \$s1, \$zero |
| neg \$s0, \$s1 | sub \$s0, \$zero, \$s1 |
| not \$s0, \$s1 | nor \$s0, \$s1, \$zero |
| blt \$s0, \$s1, some_label | slt \$at, \$s0, \$s1<br>bne \$at, \$zero, some_label |
| li \$s0, 0x1234 | ori \$s0, \$zero, 0x1234 |
| li \$s0, 0x12345678 | lui \$at, 0x1234<br>ori \$s0, \$at, 0x5678 |
| nop | sll \$zero, \$zero, 0 |
