---
epoch: 1796057000093
mode: agent
backendId: claude
sessionId: "5ada93a6-b6b8-4108-a6b4-829c203bd8f0"
topic: "how do i do the latex of a function with two options, for ex…"
tags:
  - copilot-conversation
usage: '{"usedTokens":36311,"contextWindow":1000000,"inputTokens":2,"outputTokens":4,"cacheReadTokens":0,"cacheWriteTokens":36305,"updatedAt":1796057011859}'
lastAccessedAt: 1796121466789
---

**user**: how do i do the latex of a function with two options, for example diferent values for bigger or smaller then zero
[Timestamp: 2026/11/30 18:43:24]

**ai**: Use the `cases` environment. `&` lines up the conditions, and `\\` starts a new line:

```
$$
f(x) = \begin{cases}
x^2 & \text{if } x > 0 \\
-x & \text{if } x \le 0
\end{cases}
$$
```

Renders as:

$$
f(x) = \begin{cases}
x^2 & \text{if } x > 0 \\
-x & \text{if } x \le 0
\end{cases}
$$

- **More options:** add more `value & condition \\` lines, for example a separate `x = 0` case:
  ```
  $$
  \text{sign}(x) = \begin{cases}
  1 & x > 0 \\
  0 & x = 0 \\
  -1 & x < 0
  \end{cases}
  $$
  ```
- **Inline:** it also works inside a single `$...$`, but it's smaller and can squeeze the line, so `$$...$$` usually looks better.
- **Comparison symbols:** `>`, `<`, `\ge` (≥), `\le` (≤), `\ne` (≠).
- **"otherwise":** use `\text{otherwise}` for the last line.
- **Hebrew text:** you can write Hebrew inside `\text{}`, like `\text{אם } x > 0`, but MathJax can show it in the wrong direction. Keeping the condition in English or as pure math avoids that.
[Timestamp: 2026/11/30 18:43:31]