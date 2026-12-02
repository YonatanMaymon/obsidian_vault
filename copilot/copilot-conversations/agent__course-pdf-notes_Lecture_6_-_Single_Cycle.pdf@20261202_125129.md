---
epoch: 1796208689882
mode: agent
backendId: claude
sessionId: "1e378061-3075-4bd1-8177-1403bc84f4b3"
topic: "/course-pdf-notes Lecture 6 - Single Cycle.pdf"
tags:
  - copilot-conversation
usage: '{"usedTokens":128492,"contextWindow":1000000,"inputTokens":2,"outputTokens":4,"cacheReadTokens":127595,"cacheWriteTokens":891,"updatedAt":1796208842508}'
---

**user**: /course-pdf-notes [[Lecture 6 - Single Cycle.pdf]]
[Timestamp: 2026/12/02 12:51:29]

**ai**: Reading the rendered slides now (7 of 28 done); the plan comes next.I've read all 28 slides; checking the drawing spec format and existing notes before I post the plan.The slides are read. Here's the plan. Nothing has been written yet.

## Planned notes, all under a new hub section ##### מיקרו‑ארכיטקטורה

**New notes** (in `University/מבנה מחשבים/temp/`):

| Note | What it holds |
|---|---|
| **מסלול נתונים (Datapath)** | Definition: all the units and connections needed to implement an ISA. The building blocks: combinational (ALU with Op, adder, MUX with selector, control) and sequential (PC, GPR file with RegWrite, memory with MemWrite). The memory appears twice, Harvard‑style. Lines are 32 bits wide. |
| **מחזור ביצוע פקודה** | The F/D/X/M/W stages plus Update PC: what each stage does, and `PC = PC + InstrLength` or `BranchOrJumpTarget`. Figure: the loop. |
| **מונה התוכנית (PC)** | The register that holds the current instruction's address. The CPU fetches in an endless loop, and PC goes up by 4 because instructions are 4 bytes. Figure: the fetch circuit (PC, +4 adder, instruction memory). |
| **מימוש חד‑מחזורי של MIPS** | Definition: no overlap between instructions, and every instruction takes one cycle. The supported subset (add/sub/or/and/slt, addi, lw, sw, beq). Short step lists for how R‑type, I‑type arithmetic, sw, lw and beq use the datapath, with the new MUXes and sign extend. The beq formula. Figure: the final datapath, plus a table mapping each stage to its components. A short jump extension from slide 27. Timing: the critical path, $t_{cycle} \ge t_{fetch}+\dots+t_{writeback}$, and the shorter paths for R‑type, branch and jump. |
| **יחידת בקרה (Control Unit)** | Inputs: opcode I[31‑26] and funct I[5‑0] (12 bits), plus CondCode. What each of the 7 output signals selects in the datapath. The full control signal table (left to right, as in the PDF) with the notes under it. |

**Extensions to existing notes in `temp/`:**
- **מכונת מצבים סופית (FSM)**: add a section on the computer as an FSM. Registers, memory and disks are the state, and the CPU reads and updates it according to the program. Small CPU⇄State figure.
- **יחידה אריתמטית‑לוגית (ALU)**: add a section on the condition code. The ALU compares by subtraction and outputs Zero (==, != and so on), and the branch logic uses it.

**Figures** (`Assets/Excalidraw/`): `MIPS single-cycle datapath`, `Instruction execution cycle`, `MIPS instruction fetch`, `Computer as FSM`.

**Left out on purpose:**
- the reminder slides (3–6: running MIPS programs, load‑store design, registers, instruction formats)
- the "next week / today" roadmap slide
- section and title slides, photos, acknowledgements
- the beq example with −0x0040, which I'll reduce to the general formula

**Hub change:** `שיעורים.md` is still organized by lecture and tirgul. Following the skill's rules, I'd regroup it by topic and cut the first line down to the index line:
- לוגיקה בוליאנית
- טרנזיסטורים ו‑CMOS
- מעגלים צירופיים
- אריתמטיקה
- מעגלים סדרתיים
- מכונות מצבים
- ארכיטקטורה
- MIPS
- מיקרו‑ארכיטקטורה

Every existing note stays, listed once (מכונות Moore ו‑Mealy is currently listed twice).

**Older notes elsewhere that overlap** (I'd only link to them, not edit them): [[ISA ומיקרו-ארכיטקטורה]], [[תזמון מעגלים צירופיים]] (critical path), [[רגיסטרים ומערכי זיכרון]] (MIPS register file), [[ייצוג מספרים מסומנים]] (sign extension), [[ארגון זיכרון ב-MIPS]] (Harvard).

Should I go ahead with this list, or do you want changes?
[Timestamp: 2026/12/02 12:51:29]

**user**: you can eddit older notes if it fits
[Timestamp: 2026/12/02 12:56:57]

**ai**: 
[Timestamp: 2026/12/02 12:56:57]