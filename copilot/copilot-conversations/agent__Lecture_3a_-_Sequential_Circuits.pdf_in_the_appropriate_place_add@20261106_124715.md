---
epoch: 1793962035482
mode: agent
backendId: claude
sessionId: "197cd2f7-cf14-486c-9dc9-90d90e875ce1"
topic: "Lecture 3a - Sequential Circuits.pdf in the appropriate plac…"
tags:
  - copilot-conversation
usage: '{"usedTokens":81495,"contextWindow":1000000,"inputTokens":2,"outputTokens":4,"cacheReadTokens":78388,"cacheWriteTokens":3101,"updatedAt":1793962521394}'
---

**user**: [[Lecture 3a - Sequential Circuits.pdf]] 
in the appropriate place add a section about flipflops
[Timestamp: 2026/11/06 12:47:15]

**ai**: 
[Timestamp: 2026/11/06 12:47:15]

**user**: [[Lecture 3a - Sequential Circuits.pdf]] 
[[Lecture 3b - Timing Circuits.pdf]] 

based on the lectures shown here i had in my computer structure class, what notes should i add here and where
[Timestamp: 2026/11/06 12:48:36]

**ai**: I'd add one new folder for Lecture 3a and split Lecture 3b's timing material between that folder and the one you already have.

### New folder: `computer structure/sequential circuits/`

Lecture 3a fits next to `combinational circuits/`, with its own hub:

| **Note** | **What goes in it** |
|---|---|
| **Sequential circuits** (hub) | Definition: the output depends on the input and the previous state, $Q_t = F(x_t, Q_{t-1})$. A "### Categories:" list of the notes below. |
| **SR latch** | Two cross-coupled NOR gates, the truth table, and why $S=R=1$ is not allowed (a race between the two outputs). |
| **D latch** | An SR latch plus a decoder. It stores 1 bit, writes while WE is high, and has no forbidden state. |
| **Flip-flop** | D flip-flop built from 2 D latches, writes only on a rising or falling edge. Include the shift-register example of why level-triggering fails. Short sections for T-FF ($Q_t = Q_{t-1} \oplus T$) and JK-FF ($J=K=1$ toggles). |
| **Register** | A group of flip-flops read and written together, with the increment-loop example. |
| **Memory array** | A $2^M \times N$ single-port array. A [[Decoder]] controls writes and a [[MUX]] selects reads, so link both. |
| **Register file** | The MIPS register file: 32 registers of 32 bits, 2 read ports (32→1 MUX), 1 write port (5→32 decoder), and `$0` wired to 0. |

### Lecture 3b timing, split by topic

- **`combinational circuits/Propagation and contamination delay.md`**: $t_{pd}$ (the maximum time until the output settles) vs. $t_{cd}$ (the minimum time until it starts to change), plus the critical path and the MUX example. A one-line reminder of $\tau = RC$ can go here too. Add it to [[Combinational circuits]].
- **`sequential circuits/Sequential timing.md`**: what $t_{setup}$, $t_{hold}$, $t_{pcq}$ and $t_{ccq}$ mean, and the two constraints:
  $$t_{cycle} \ge t_{pcq} + t_{pd} + t_{setup} \qquad t_{hold} \le t_{ccq} + t_{cd}$$
  Use the T-FF and full adder example for both $f_{max} \approx 30\,MHz$ and the failing hold check on `Out`. Add it to the Sequential circuits hub.

### Small changes to existing notes

- [[Combinational circuits]]: its definition already says "no memory and no clock." Linking [[Sequential circuits]] there would show the contrast.
- `computer structure/` has no hub of its own. [[Gates]], [[NMOS and PMOS]], [[Karnaugh map]] and the two circuit hubs aren't linked from any parent note. A `Computer structure.md` hub with a Categories list would fix that.

### Excalidraw drawings worth making

- SR latch (cross-coupled NOR gates)
- D flip-flop made of two D latches
- A timing diagram showing setup, hold and $t_{pcq}$ around a clock edge

Want me to create these notes, or start with only some of them?
[Timestamp: 2026/11/06 12:48:36]

**user**: yes do all
[Timestamp: 2026/11/06 12:51:00]

**ai**: Writing the notes now, and after that I'll make the three drawings.Notes are done. Next I'll check the format of your existing drawings so the three new ones match it.Now I'll generate the three Excalidraw drawings with a script, in the same uncompressed format your other drawings use.
[Timestamp: 2026/11/06 12:51:00]

**user**: make sure you only add what was thought in the lecture
[Timestamp: 2026/11/06 12:54:42]

**ai**: I added 9 notes, one new hub and 3 drawings, and edited [[Combinational circuits]]. After your message I checked every note against the two slide decks and removed anything they don't cover.

### New: `computer structure/sequential circuits/`
- [[Sequential circuits]]: the hub, with the definition, the button and lamp example, and the memory / combinational logic / clock structure.
- [[SR latch]]: the cross-coupled NOR latch, its truth table, why it holds its value, and the forbidden state.
- [[D latch]]: built with a 1-to-2 decoder, written while WE is high (level-triggered), used as the memory cell.
- [[Flip-flop]]: the shift-register problem with latches, the D flip-flop made from 2 latches, T and JK flip-flops, and enable, set/reset and double data rate.
- [[Register]]: the adding loop example.
- [[Memory array]]: a $2^M \times N$ array, with a decoder for writing and a MUX for reading, and the 4x2 example.
- [[Register file]]: the MIPS register file.
- [[Sequential timing]]: setup, hold, $t_{pcq}$ and $t_{ccq}$, the two constraints, and the lecture's full worked example (34 ns, about 30 MHz, the Out path fails hold).

### Other changes
- New: `combinational circuits/`[[Propagation and contamination delay]], covering $\tau = RC$, $t_{pd}$ vs. $t_{cd}$, and the critical path.
- New hub: [[Computer structure]], linking the notes that weren't in any hub plus both circuit hubs.
- [[Combinational circuits]]: added a link to Sequential circuits and the new delay note.

### Removed after your message
- A "Shift register" section in [[Register]]. The lecture only uses the shift register to show why latches fail, and [[Flip-flop]] already covers that.
- "Small, fast, reads two operands…" in [[Register file]]. That was my wording, not from the slides.
- "A slower clock can't fix it" in [[Sequential timing]]. It now says what the slide says: an unstable circuit is fixed by adding delays.

### Drawings
They're in `Assets/Excalidraw/`: `SR latch`, `D flip-flop` and `Flip-flop timing`. I generated them with a script and haven't opened them in Obsidian, so please check how they look. If an embed doesn't render, open the drawing file once in Excalidraw view.

The text I extracted from the register example slide was messy. "Adds 5 each clock" is my reading of its values (0, 5, A, F, 4, 9), so check it against the slide.
[Timestamp: 2026/11/06 12:54:42]