## 1

נסמן ב $r_{1},\dots,r_{n}$ את הרדיוסים של המעגלים ואת $p_{1},\dots,p_{n}$ את הנקודות.
קיבלנו את האילוצים הבאים:
$$
\begin{align} \\
&r_{1},\dots,r_{n}\geq0 \\
&r_{1}+r_{2}\leq d(p_{1},p_{2}) \\
&r_{1}+r_{3}\leq d(p_{1},p_{3}) \\
&\dots \\
&r_{n-1}+r_{n}\leq d(p_{n-1},p_{n})
\end{align}
$$
כאשר $d(p_{i},p_{j})= \sqrt{(x_{i}-x_{j})^2+(y_{i}-y_{j})^2 }$
היות והנקודות הן קבועות המרחקים קבועים
יש לנו תוכנית עם n משתנים ו $m= {n\choose2}$ אילוצים, בצורה הסטנדרטית
כאשר פונקציית המטרה היא סכום ההיקפים
$$
max (2\pi r_{1}+\dots+2\pi r_{n})
$$
נסמן את ווקטור המרחקים שבאילוצים ב B, הוא ווקטור מסדר $m \times1$
נסמן את המקדמים בפונקציית המטרה בC הוא ווקטור שכל רכיביו $2\pi$ מסדר $n \times 1$
נסמן את מקדמי $r_{i}$ בשורות האילוצים במטריצה A, היא מסדר $m \times n$

נסדר את הזוגות בסדר $(1,2),(1,3),\dots,(1,n),(2,3),\dots,(n-1,n)$, ואז בשורה של הזוג $(i,j)$ יש $1$ בעמודות $i$ ו‑$j$ ו‑$0$ בשאר:
$$
A =
\begin{pmatrix}
1 & 1 & 0 & \cdots & 0 & 0 \\
1 & 0 & 1 & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & & \vdots & \vdots \\
1 & 0 & 0 & \cdots & 0 & 1 \\
0 & 1 & 1 & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 1 & 1
\end{pmatrix}
$$
$$
B =
\begin{pmatrix}
d(p_{1},p_{2}) \\
d(p_{1},p_{3}) \\
\vdots \\
d(p_{1},p_{n}) \\
d(p_{2},p_{3}) \\
\vdots \\
d(p_{n-1},p_{n})
\end{pmatrix}
,\qquad
C =
\begin{pmatrix}
2\pi \\
2\pi \\
\vdots \\
2\pi
\end{pmatrix}
,\qquad
r =
\begin{pmatrix}
r_{1} \\
r_{2} \\
\vdots \\
r_{n}
\end{pmatrix}
$$
אם כן הצורה הסטנדרטית שלנו היא עם האילוצים $Ar\leq B$ ו $max(C^tr)$
והדואלית היא עם האילוצים $y^tA\geq C$ ו $min(B^ty)$
___
## 2
נסמן ב $y=(y_{1},\dots,y_{m}) = Ax-b$ כלומר 
$$
y_{i} = \sum _{j=1}^{n}a_{i,j}x_{j}- b_{i}
$$
רוצים להביא למינימום את $\epsilon$ כך ש $\lvert \lvert y \rvert \rvert_{1} = \epsilon$
וזה שקול ל $||y||_{1}\leq\epsilon$
$$
||y||_{1} = \sum_{i=1}^{m}|y_{i}|\leq \epsilon
$$

$$

$$