Find-Blocking-Flow (FBF) הוא אלגוריתם דמוי [[חיפוש לעומק (DFS)|DFS]] שמוצא **זרימה חוסמת** ברשת אציקלית $H=L(G_f)$ בזמן $O(|E||V|)$; זהו הצעד המרכזי בכל פאזה של [[אלגוריתם דיניץ]].

### מציאת זרימה חוסמת בגרף אציקלי
נאתחל $\hat h\leftarrow0$.

האלגוריתם מתחזק מסלול $p:s\rightsquigarrow u$ לאורך ריצתו. צמתי המסלול יישמרו ב[[Stack|מחסנית]] שראשה $u$. לפיכך הארכת $p$ בקשת $(u,v)$ מתבצעת ע"י $\text{push}(v)$ למחסנית, וקיצור $p$ ע"י ויתור על הקשת האחרונה בו מתבצע ע"י pop.

ננסה להגיע ל-$t$ ע"י אלגוריתם דמוי DFS, שיש לו 4 מצבים:
- **Init:** מאתחלים מסלול ריק $s\rightsquigarrow s$ (כלומר במחסנית רק $s$ עצמו).
- **Advance:** אם יש קשת $(u,v)$ בגרף $H$ אז נוסיף אותה למסלול $p$ (ע"י $\text{push}(v)$) וננסה להתקדם עוד.
- **Retreat:** אם אין קשתות יוצאות מ-$u$, נסיר את הקשת האחרונה $(w,u)$ מ-$p$ (ע"י pop), ונמחוק את $(w,u)$ **מהגרף** $H$.
- **Breakthrough/BT:** אם הגענו ל-$t$, $u=t$, נשפר לאורך $p$: $\hat h\leftarrow\hat h+\hat g_p$, נקטין את הקיבול של קשתות $p$ (ב-$H$), ונמחוק מ-$H$ קשתות רוויות. (**לא** מגדילים קיבול שיורי של קשתות הפוכות לקשתות $p$.) בסיום BT חוזרים ל-Init.

כאשר עושים Retreat מהצומת $s$ נעצור את האלגוריתם ונחזיר את $\hat h$ הנוכחית (אליה צברנו מסלולים).

### האלגוריתם
*(הרצאה 12)*
```
procedure Find-Blocking-Flow(H, s, t, c)
 1    ĥ ← 0
 2    Stack ← (s)                                  // Init
 3    if Stack.top = t:                            // Breakthrough
 4        Compute c_f(p : s ⇝ t)
          Reduce capacities along p
          Delete saturated edges from H
 5        ĥ ← ĥ + ĝ_p
 6    else if Adj[Stack.top] is empty:             // Retreat
 7        v ← pop(Stack)
          Delete v from Adj[Stack.top]
 8    else:                                        // Advance
 9        Pick v ∈ Adj[Stack.top]
          push(v) to Stack
10    if Stack is empty:
11        return ĥ
12    else:
13        Go to step 3
end procedure
```
**הערה:** המחסנית מכילה מסלול $s\rightsquigarrow u$ ב-$H$, כאשר ראש המחסנית הוא $u$.

### משימה 1 – FBF מחזירה זרימה חוסמת
נוכיח כי FBF מחזירה זרימה חוסמת ב-$H=L(G_f)$.

יהי $p:s\rightsquigarrow t$ ב-$H$ (המקורי). בסיום FBF אין קשתות יוצאות מ-$s$ ובפרט לא כל קשתות $p$ נותרו ב-$H$. נתבונן בקשת הראשונה מ-$p$ להימחק במהלך ריצת FBF. היא בהכרח נמחקה ע"י BT ולא ע"י Retreat. כיוון שכך, הקשת הרוותה ע"י המסלול שצברנו באיטרציה זו. לכן יש על $p$ קשת ש-$\hat h$ המוחזרת מרווה. ∎

### משימה 2 – ניתוח סיבוכיות
- נסמן $d=\delta_H(s,t)$ (זו עלות Breakthrough).
- נסמן את מספר ה-Breakthrough בתור $b$.
- נסמן את מספר ה-Retreat בתור $r$.
- נסמן את מספר ה-Advance בתור $a$.

זמן הריצה של FBF הוא $O(r+bd+a)$. מתקיים:
- $r+b\le|E|$ כי כל BT או Retreat מוחק לפחות קשת אחת.
- $\underbrace{a}_{\#\text{Push}}\le\underbrace{r+bd}_{\#\text{Pop}}$ כי בסיום המחסנית ריקה.
- $d\le|V|-1$ כי זה מרחק.

לכן זמן הריצה חסום ע"י $O(|E||V|)$, לפי ההנחות $[r,b\le|E|\ \wedge\ d\le|V|]$.
