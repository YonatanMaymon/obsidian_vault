---
epoch: 1794214043839
mode: agent
backendId: claude
sessionId: "90e86c65-db69-41f7-85f4-49d59b08566f"
topic: "can you add a excalidraw diagram of the WE signal and markin…"
tags:
  - copilot-conversation
usage: '{"usedTokens":64263,"contextWindow":1000000,"inputTokens":2,"outputTokens":3,"cacheReadTokens":62467,"cacheWriteTokens":1791,"updatedAt":1794214371919}'
---

**user**: can you add a excalidraw diagram of the WE signal and marking whats an edge and whats a level
[Timestamp: 2026/11/09 10:47:23]

**ai**: Now embed it in the note, right after the intro definition.I made the drawing and embedded it in [[פליפ-פלופ (Flip-Flop)]], right under the opening definition. I haven't opened it in Excalidraw, so check that no labels overlap.

The new file is `Assets/Excalidraw/WE edge vs level.excalidraw.md`:
- **The signal:** the WE square wave, with 0 and 1 marked on the left and a time axis underneath.
- **Edges (red):** the jumps between 0 and 1, each with an arrow and a label above it: "rising edge (0→1)", "falling edge (1→0)", and one more "rising edge".
- **Levels (blue):** the flat parts of the wave. Arrows below mark how long each lasts: "level 1 (high)" and "level 0 (low)".

It follows your Excalidraw style: hand-drawn font, roughness 1, stroke width 2, labels at size 20 or larger, on a white background.
[Timestamp: 2026/11/09 10:47:23]

**user**: i am now using an extention called rtl support and i set this note to rtl with it, why is the english tiltes aligned to the left and how to i fix that
[Timestamp: 2026/11/09 10:51:46]

**ai**: Your English-first headings sit on the left because of a gap in the RTL Support plugin. I wrote a CSS snippet to fix it, but you need to turn it on, and I haven't seen it working in Obsidian yet.

### Why it happens
Obsidian decides each block's direction from its first letter. The plugin's CSS overrides that for normal text and list items, but not for headings. So a heading that starts with an English word, like `D Flip-Flop (edge-triggered)`, `T-FF (Toggle)` or `JK-FF ("RS משופר")`, is treated as left-to-right and sticks to the left. Headings that start in Hebrew, like `הבעיה עם level-triggering`, already sit on the right.

### The fix
I added a snippet at `.obsidian/snippets/rtl-headings.css`. In notes you've set to RTL, it moves every heading to the right edge, including the note title at the top. It keeps the left-to-right order of English text inside a heading, so the brackets in `D Flip-Flop (edge-triggered)` don't end up on the wrong side.

To turn it on:
1. Go to **Settings → Appearance → CSS snippets**.
2. Click the refresh icon.
3. Switch on **rtl-headings**.

It applies to every note you set to RTL with the plugin, in both reading view and live preview. If a heading still sits on the left after that, tell me which view you're in and I'll adjust the snippet.
[Timestamp: 2026/11/09 10:51:46]