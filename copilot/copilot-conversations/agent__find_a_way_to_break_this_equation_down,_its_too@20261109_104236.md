---
epoch: 1794213756483
mode: agent
backendId: claude
sessionId: "276f459d-4bd7-4bd1-bd97-6696b81dee93"
topic: "find a way to break this equation down, its too ling for one…"
tags:
  - copilot-conversation
usage: '{"usedTokens":33357,"contextWindow":1000000,"inputTokens":2,"outputTokens":155,"cacheReadTokens":32762,"cacheWriteTokens":438,"updatedAt":1794213856459}'
---

**user**: find a way to break this equation down, its too ling for one line
[Timestamp: 2026/11/09 10:42:36]

**ai**: I split the formula in [[מעגלים סדרתיים]] into three lines with `aligned`, one line per nesting level:

$$
\begin{aligned}
Q_t=F\big(&x_t,y_t,z_t,\dots,\\
&F(x_{t-1},y_{t-1},z_{t-1},\dots,\\
&\quad F(x_{t-2},y_{t-2},z_{t-2},\dots,Q_{t-3}))\big)
\end{aligned}
$$

The arguments line up after the first `F(`, and the extra indent on the last line shows it sits one level deeper.

I haven't checked how it renders in Obsidian. Your notes are right-to-left, so look at it once to make sure the alignment comes out right.

Another option is to write the recursion in its short form, $Q_t = F(x_t, y_t, z_t, \dots, Q_{t-1})$, and say that unrolling it gives the nested form. I didn't do that, because your notes only use what's on the slides and this line isn't on them.
[Timestamp: 2026/11/09 10:42:36]

**user**: yes do that, its much cleaner
[Timestamp: 2026/11/09 10:44:06]

**ai**: I've added the short form to [[מעגלים סדרתיים]] as the main formula:

$$Q_t=F(x_t,y_t,z_t,\dots,Q_{t-1})$$

Under it, after a "פריסת הנוסחה:" label, is the three-line nested version. It shows how the formula unrolls back to $Q_{t-3}$, the way it appears on the slides.

If you'd rather have only the short form, I can delete the unrolled version.
[Timestamp: 2026/11/09 10:44:06]