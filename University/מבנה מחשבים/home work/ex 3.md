## 1
### א
עיקוב ההתפשטות של המעגל הוא הזמן המקסימאלי של כל הדרכים האפשריות
עבור המעגל השמאלי יש שלושה דרכים לoutput
$$
\begin{align}
&t_{1}=t_{pd}(OR)=30ns \\
&t_{2}=t_{pd}(AND)+t_{pd}(NOT)+t_{pd}(AND)=27ns\\
&t_{3}=t_{pd}(NOT)+t_{2}=34ns
\end{align}
$$
אם כן
$$
t_{pd}=max(t_{1},t_{2},t_{3})=34ns
$$
עבור מעגל 2
$$
\begin{align}
&t_{1}=t_{pd}(AND)=10ns \\
&t_{2}=t_{pd}(AND)+t_{pd}(OR)+t_{pd}(OR)+t_{pd}(AND)=80ns \\
&t_{3}=t_{pd}(NOT)+t_{pd}(AND)+t_{pd}(NOT)+t_{pd}(OR)+t_{pd}(AND)=54ns
\end{align}
$$
לכן

$$
t_{pd}=max(t_{1},t_{2},t_{3})=80ns
$$
___
### ב
עיקוב הזיהום של המעגל הוא הזמן המינימאלי של כל הדרכים האפשריות
עבור המעגל השמאלי
$$
\begin{align}
&t_{1}=t_{cd}(OR)=8ns \\
&t_{2}=t_{cd}(AND)+t_{cd}(NOT)+t_{cd}(AND)=5ns\\
&t_{3}=t_{cd}(NOT)+t_{2}=6ns
\end{align}
$$
אם כן
$$
t_{cd}=min(t_{1},t_{2},t_{3})=5ns
$$
עבור מעגל 2
$$
\begin{align}
&t_{1}=t_{cd}(AND)=2ns \\
&t_{2}=t_{cd}(AND)+t_{cd}(OR)+t_{cd}(OR)+t_{cd}(AND)=20ns \\
&t_{3}=t_{cd}(NOT)+t_{cd}(AND)+t_{cd}(NOT)+t_{cd}(OR)+t_{cd}(AND)=14ns
\end{align}
$$
לכן
$$
t_{cd}=min(t_{1},t_{2},t_{3})=2ns
$$
___
## 2
### א
חייב להתקיים
$$
t_{hold}\le t_{ccq}+t_{cd}\implies t_{hold}\leq8ns+10ns=18ns
$$
אם כן התשובה היא $18ns$

### ב
חייב להתקיים
$$
t_{cycle}\ge t_{pcq}+t_{pd}+t_{setup}\implies t_{cycle}\geq 25ns+70ns+17ns=112ns
$$
אם כן התשובה היא $112ns$
___
### ג
##### לפני ירידת השעון
הערך צריך להגיע לD לפני setup ולכן הוא צריך להחזיק את הקלט לכל הפחות 
$$
t_{pd}+t_{seup} = 70ns+17ns=87ns
$$
לפני ירידת השעון
##### אחרי ירידת השעון
הערך החדש הכי מהיר לא יכול להגיע לפני שנגמר הhold של DFF לכן הוא צריך להחזיק את הקלט לכל הפחות
$$
t_{hold}-t_{cd}=8ns-10ns=-2ns
$$
אחרי הירידה של השעון

אם כן סך הכל נקבל שהIN צריך להחזיק את הערך בין 87ns ל2ns לפני ירידת השעון

### ד
משתנה רק זמן ההחזקה של אחרי ירידת השעון והוא יהיה
$$
t_{hold}-t_{cd}=12ns-10ns=2ns
$$
כלומר סך הכל נקבל שהIN צריך להחזיק את הערך בין 87ns לפני ירידת השעון ל2ns אחרי ירידת השעון
___
## 3
נזכור כי
$$
t_{cycle}\ge t_{pcq}+t_{pd}+t_{setup}\implies F_{max}=\frac{1}{t_{cycle_{min}}}=\frac{1}{ t_{pcq}+t_{pd}+t_{setup}}
$$
ובהכרח
$$t_{cycle_{min}}(total)=max(t_{cycle_{min}}(FF_{1}),t_{cycle_{min}}(FF_{2}),t_{cycle_{min}}(FF_{3}))$$
נסמן את השערים והפליפלופים
![[ex 3 q3 numbered.png]]

נרשום את העיקובים לכל שער

$$
\begin{align}
&t_{pd}(G_{1})=t_{pd}(G_{6})+2=6 \\
&t_{pd}(G_{2})=2 \\
&t_{pd}(G_{3})=max(t_{pd}(G_{2}),t_{pd}(G_{5}))+2=5 \\
&t_{pd}(G_{4})=max(0,t_{pd}(G_{6}))+4=8 \\
&t_{pd}(G_{5})=3 \\
&t_{pd}(G_{6})=t_{pd}(G_{5})+1=4
\end{align}
$$
$$
\begin{align}
&t_{cd}(G_{1})=min(0,t_{cd}(G_{6}))+1=1 \\
&t_{cd}(G_{2})=1 \\
&t_{cd}(G_{3})=min(t_{cd}(G_{2}),t_{cd}(G_{5}))+1=2 \\
&t_{cd}(G_{4})=min(0,t_{cd}(G_{6}))+1=1 \\
&t_{cd}(G_{5})=1 \\
&t_{cd}(G_{6})=t_{cd}(G_{5})+0.2=1.2
\end{align}
$$

| **gate** | **$G_1$** | **$G_2$** | **$G_3$** | **$G_4$** | **$G_5$** | **$G_6$** |
| -------- | --------- | --------- | --------- | --------- | --------- | --------- |
| $t_{pd}$ | 6         | 2         | 5         | 8         | 3         | 4         |
| $t_{cd}$ | 1         | 1         | 2         | 1         | 1         | 1.2       |
קבלנו
$$
\begin{align}
&t_{cycle_{min}}(FF_{1})=t_{pcq}+t_{pd}(G_{1})+t_{setup}=5+6+7=18 \\
&t_{cycle_{min}}(FF_{2})=t_{pcq}+t_{pd}(G_{3})+t_{setup} =5+5+7=17\\
&t_{cycle_{min}}(FF_{3})=t_{pcq}+t_{pd}(G_{4})+t_{setup}=5+8+7=20
\end{align}
$$
ולכן
$$
t_{cycle_{min}}(total)=20ns \implies F_{max}=\frac{10^9}{20}Hz=50MHz
$$
נבדוק האם המעגל יציב
$$
t_{hold_{max}}(total)=min(t_{hold_{max}}(FF_{1}),t_{hold_{max}}(FF_{2}),t_{hold_{max}}(FF_{3}))
$$
על מנת שהמעגל יהיה יציב לכל FF 
$$
t_{hold}(FF)\leq t_{cd}+t_{ccq}\implies t_{hold_{max}}(FF)=t_{cd}+t_{ccq}
$$
$$
\begin{align}
&t_{hold_{max}}(FF_{1})=t_{cd}(G_{1})+t_{ccq} = 1+2 =3 \\
&t_{hold_{max}}(FF_{2})=t_{cd}(G_{3})+t_{ccq} = 2+2 =4 \\
&t_{hold_{max}}(FF_{3})=t_{cd}(G_{4})+t_{ccq} = 1+2 =3
\end{align}
$$
אם כן
$$
t_{hold_{max}}(total)=3<3.5=t_{hold}
$$
אם כן המעגל לא יציב בתדר ובכל תדר אחר היות וhold לא תלוי בתדר
___
## 4
### א
נחשב את $t_{pd}(logic)$ על ידי חישוב $t_{pd}$ של המסלול הארוך ביותר
$$
t_{pd}(logic) = 2t_{pd}(AND)+t_{pd}(BOR)+2t_{pd}(XOR)= 14+9+16=39ns
$$
$$
t_{cycle_{min}}= t_{pcq}+t_{pd}(logic)+t_{setup} = 15+39+5= 59ns
$$
___
### ב
![[Screenshot 2026-11-16 164758.png]]
הוספתי את הAND מימין למטה על מנת שהמעגל הישאר יציב 
עכשיו המסלול בעל ה$t_{pd}$ הקטן ביותר הוא
$$
t_{pd}(logic)= t_{pd}(XOR)+t_{pd}(AND)+t_{pd}(BOR)= 8+7+9=24ns
$$
אם כן זמן המחזור המינימאלי הוא

$$
t_{cycle_{min}}= t_{pcq}+t_{pd}(logic)+t_{setup} = 15+24+5= 44ns
$$
___
## 5
![[Pasted image 20261117121356.png]]