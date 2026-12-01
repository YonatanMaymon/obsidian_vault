---
epoch: 1795972637469
mode: agent
backendId: claude
sessionId: "57aa7107-4c8d-47e5-88a6-1c5802a54444"
topic: "/course-pdf-notes Tirgul7.pdf"
tags:
  - copilot-conversation
usage: '{"usedTokens":164844,"contextWindow":1000000,"inputTokens":2,"outputTokens":3,"cacheReadTokens":164098,"cacheWriteTokens":741,"updatedAt":1795973181200}'
---

**user**: /course-pdf-notes [[Tirgul7.pdf]]
[Timestamp: 2026/11/29 19:17:17]

**ai**: I'm reading Tirgul 7's 10 rendered pages to plan the notes.All planned names are free. Now I'm reading the related existing notes so I can link to the right headings.Here's the plan for **תרגול 7**. I'll wait for your approval before writing anything.

**New notes** (in `University/הסתברות/temp/`):

| Note | What it holds |
|---|---|
| [[התפלגות פואסון]] | Informal meaning (many rare independent events, $\lambda$ is the expected count), the definition $\operatorname{Poi}(\lambda)$, proof that it sums to 1, and a remark that the number of fixed points of a random permutation tends to $\operatorname{Poi}(1)$ (links to [[פרמוטציות]]) |
| [[משפט גבול פואסון]] | $X_n\sim\operatorname{Bin}(n,p_n)$ with $np_n\to\lambda$ gives $\mathbb P(X_n=k)\to e^{-\lambda}\lambda^k/k!$, plus the intuition (a sum of $n$ Bernoulli($\lambda/n$) variables). No proof, since the PDF only points to the lecture |
| [[סכום פואסונים הוא פואסון]] | Independent $X_i\sim\operatorname{Poi}(\lambda_i)$ give $\sum X_i\sim\operatorname{Poi}(\sum\lambda_i)$. Proof for $n=2$, then induction |
| [[פיצול פואסון]] | If a $\operatorname{Poi}(\lambda)$ count of events is split at random into $m$ types with probabilities $p_i$, the counts are independent and $X_i\sim\operatorname{Poi}(p_i\lambda)$. Written as statement + proof (the proof conditions on $X=n$ and uses the multinomial distribution) |
| [[התפלגות בינומית שלילית]] | Meaning (number of trials until $r$ successes), definition $NB(r,p)$ with its support, proof that it's a distribution, and a remark on the other convention (counting successes until $r$ failures) |
| [[התפלגות היפרגיאומטרית]] | Meaning (the without‑replacement version of the binomial), definition $HG(N,D,n)$ with its support, and the claim that it's symmetric in $n$ and $D$, with both the algebraic and the probabilistic proof |
| [[וקטור מקרי]] | Definition $X:\Omega\to\mathbb R^k$, the coordinates $X_i=\pi_i\circ X$, and why a random vector is the same thing as a $k$‑tuple of random variables |
| [[התפלגות משותפת]] | Definition $\mu_{(X_1,\dots,X_k)}(x_1,\dots,x_k)$ and remarks: it's the distribution of the random vector, and it holds the marginals and decides independence |
| [[התפלגות שולית]] | Short definition: the distribution of each $X_i$ when the joint distribution is given; the joint distribution determines it |
| [[משתנה מקרי מותנה]] | Definition of $X\mid A$: the same function, viewed on the space $(\Omega,\mathbb P_A)$ (links to [[הסתברות מותנית]]) |

**Changes to existing notes** (in `computer science/Math/הסתברות/`; I'll make these only if you approve them):
- **[[התפלגויות נפוצות]]:** add the three new distributions to its "### ההתפלגויות" list. I'll also list it in the hub under תרגול 7 as "– השלמה: פואסון, בינומית שלילית, היפרגיאומטרית".
- **[[משתנה מקרי]]:** turn the bold "וקטור מקרי" in its remarks into a link to the new note.

**Left out (exercises and examples):**
- the parity of a Poisson variable
- the urn with 9 white balls and 1 black
- the fish pond
- the joint distribution of two dice
- the ice‑cream shop with $n$ children. Its point, that multinomial counts aren't independent, is already in [[התפלגות מולטינומית]].
- the exam question about random words

**Also left out: the optional homework solution** (section 4). It shows that the variables $X_v$ over $\mathbb F_2$ are independent exactly when the vectors $v_i$ are linearly independent. It's a nice result, but it's an exercise. Tell me if you want a note for it anyway.

**Figures:** none. The only figure is the Bin vs. Poi histogram example, which is a set of data charts and not something to redraw in Excalidraw.

**Hub:** I'll add a new `##### תרגול 7` section to [[שיעורים]] and won't change the existing sections.

Should I go ahead, or do you want changes to the list?
[Timestamp: 2026/11/29 19:17:17]

**user**: ok go ahead
[Timestamp: 2026/11/29 19:20:58]

**ai**: Writing the 10 notes now.Now the approved edits to the two existing notes and the hub.The user already linked [[וקטור מקרי]] in [[משתנה מקרי]], so only [[התפלגויות נפוצות]] needs the edit.The vault changed while I was writing: the notes were split into many smaller ones, and a [[וקטור מקרי]] note now exists. I'll check the current notes before fixing anything.Merging my [[וקטור מקרי]] content into the existing note instead of keeping a duplicate, and pointing my links at the new split notes.Now updating the links in the temp notes to point at the split notes.I wrote the Tirgul 7 notes and added a new **תרגול 7** section to [[שיעורים]]. The checker finds no errors and no warnings.

**One change from the plan:** while I was writing, the probability notes in `computer science/Math/הסתברות` were split into smaller notes, and a [[וקטור מקרי]] note appeared there. So I didn't keep my own [[וקטור מקרי]] in `temp`. Instead I added its new part to the existing note: the coordinates $X_i=\pi_i\circ X$, why a random vector is the same as a $k$‑tuple of random variables, and a link to [[התפלגות משותפת]]. In the hub it's listed as "– השלמה: קואורדינטות". I also pointed my links at the new split notes: [[נקודת שבת]], [[פרמוטציות ללא נקודות שבת]], [[משפט הבינום]] and [[אי-תלות של משתנים מקריים]].

**New notes in `University/הסתברות/temp/`:**
- [[התפלגות פואסון]]
- [[משפט גבול פואסון]] (stated without a proof, because the PDF only points to the lecture)
- [[סכום פואסונים הוא פואסון]]
- [[התפלגות בינומית שלילית]]
- [[התפלגות היפרגיאומטרית]]
- [[התפלגות משותפת]]
- [[התפלגות שולית]]
- [[משתנה מקרי מותנה]]
- [[פיצול פואסון]]

**Existing notes I edited:**
- [[התפלגויות נפוצות]]: added the 3 new distributions to its list.
- [[משתנה מקרי]]: it already linked to [[וקטור מקרי]], so I didn't change it.

**Two typos in the PDF that I fixed in the notes:**
- In the sum‑of‑Poissons proof, the PDF writes $\lambda_1^k\lambda_2^{k-i}$; the correct term is $\lambda_1^i\lambda_2^{k-i}$.
- In the algebraic proof of hypergeometric symmetry, the PDF's second line starts with $\frac{n!}{k!N!}$; the correct factor is $\frac{(N-D)!\,(N-n)!}{k!\,N!}$. With the typo, the line doesn't equal the line above it.

**Left out on purpose:**
- the exercises: Poisson parity, the urn, the fish pond, the two dice, the ice‑cream shop, and the exam question
- the optional homework solution on $X_v$ over $\mathbb F_2$
- the Bin vs. Poi histograms, which I summarized in one line in [[משפט גבול פואסון]]

**Figures:** none.

**Not done yet:** the main hub [[הסתברות]] doesn't list the new notes. That happens when you move them out of `temp`.

**Checks:** I ran `check_notes.py` on `temp` and the hub, and searched the new notes for normal hyphens after Hebrew prefixes; none were found.
[Timestamp: 2026/11/29 19:20:58]