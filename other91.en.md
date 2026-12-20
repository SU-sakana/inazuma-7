# An auxiliary denominator and the limit of 13 matching turns

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](other91.md)

Let $q=7^m$, $m\ge1$, $0<p<7q$ and $7\nmid p$. Starting with $p/(7q)$, form $P/Q$ by

$$
P=qp+s,\quad Q=7q^2,\quad s=\pm1
$$

The exponent changes from $m+1$ to $2m+1$. The parent denominator differs from that of the ordinary odd fold. For instance, $q=343$, $p=1098$ and $s=1$ give $376615/7^7$, with maximum 5, final term 3 and 13 matching turns. At $q=7^{45}$ we tested three known numerators with both signs and found no example with bound 5.

In what follows we require the final fraction to match the first 13 Inazuma turns and to have maximum partial quotient $H\le5$. We allow unrestricted intermediate fractions. The obstruction concerns only the stated rule.

## Two necessary inequalities

Suppose $x=P/Q$ meets both conditions. The [turn counts](README.en.md) give $5/11\le x<1/2$. The first partial quotient is 2, and the second is at most 5, so $x<6/13$. Since $Q$ is a power of seven, equality at $5/11$ is impossible. Thus the prefix is $[0;2,5,\ldots]$. The third complete quotient is less than 6, giving $31/68<x<6/13$.

For $0<\lvert b\rvert<Q$ and $e\equiv bP\pmod Q$, we also have $7\lvert be\rvert/Q>1$. To see this, take the last convergent $u/v$ with $v\le\lvert b\rvert$ and the next convergent $u'/v'$. Set $a=(\lvert b\rvert P-\operatorname{sgn}(b)e)/Q$. Express $(a,\lvert b\rvert)$ as an integer combination of $(u,v)$ and $(u',v')$. Since $0<\lvert b\rvert<v'$, either the second coefficient is zero or the two coefficients have opposite signs. Convergent errors alternate in sign, with zero at the end. Hence

$$
\frac{\lvert e\rvert}{Q}=\bigl|\lvert b\rvert x-a\bigr|\ge\lvert vx-u\rvert.
$$

With next complete quotient $\alpha<6$ and preceding denominator $v_-$, we have $0\le v_-/v\le1$ and $v\lvert vx-u\rvert=1/(\alpha+v_-/v)>1/7$. This proves the inequality.

## A restriction on one step

Assume $q\ge49$. Since $7q^2$ divides $q^3$,

$$
P^{-1}\equiv s-qp+s q^2p^2\pmod Q.
$$

Take $t\equiv-sp^2\pmod7$. Then $-P^{-1}/Q\equiv x+t/7-2s/Q\pmod1$. Write $\lVert\cdot\rVert$ for distance to the nearest integer. Using the interval for $x$ gives the following bounds.

| $t$ | Test integer $k$ | Upper bound for $7k\lVert k(x+t/7)\rVert$ |
|---:|---:|---:|
| 1 | 5 | $10/13$ |
| 2 | 4 | $16/17$ |
| 3 | 1 | $55/68$ |
| 4 | 1 | $3/13$ |

Even adding $14k^2/Q$ for the displacement leaves each bound below 1. Choosing $b$ as the least absolute representative of $kP^{-1}$ modulo $Q$ and $e=k$ contradicts the second inequality.

Only $t=5,6$ remain. The nonzero square residues modulo 7 then require $s=+1$ and $p\equiv\pm1,\pm3\pmod7$. [other91.py](other91.py) directly checks $q=7$, for which no one-step solution exists.

## The obstruction at three or more steps

Consider just the last three steps, $q_{j+1}=q_j^2$ and $p_{j+1}=q_jp_j+s_j$. Assume $q_0\ge49$. The same script exhausts the case $q_0=7$. Introduce a temporary shift $p_j(r)=p_j+q_jr$ with $r$ taken modulo 7. Then

$$
p_{j+1}(r)=q_jp_j(r)+s_j,\qquad
p_{j+1}(r+s_jp_j^2)^{-1}\equiv -q_jp_j(r)+s_j\pmod {7q_{j+1}}.
$$

At each step either keep $r$ or add $s_jp_j^2$. To finish at $r=0$, the possible initial shifts are subset sums of $-s_jp_j^2$ modulo 7. The last two contributions are each $\pm1$. If either is $+1$, we can start at 1. If both are $-1$, they produce $0,-1,-2$. Adding the first nonzero contribution to these three residues gives a set containing either 1 or 4. We can therefore begin with $r_0=1$ or $4$.

To preserve $b\,p_j(r)\equiv e\pmod{7q_j}$, use the following two updates in the same order as the two shift choices.

$$
(b',e')=(b,q_j e+s_j b),\qquad (b',e')=(-q_j e+s_j b,b)
$$

Let $X=\lvert b\rvert/q_j$, $Y=\lvert e\rvert/q_j$, $S=X+Y$ and $Z=\lvert be\rvert/q_j$. Both updates satisfy

$$
Z'\le Z+X^2,\qquad S'\le S-(1-2/49)X.
$$

Consequently $\sum X_j^2\le S_0\sum X_j\le S_0^2/(1-2/49)$.

Choose $b_0=5$ for $r_0=1$ and $b_0=1$ for $r_0=4$. Take $e_0$ to be the least absolute residue. Each change in the unshifted fraction is $s_j/(7q_j^2)$. Hence the initial and final fractions differ by at most $1/(7(q_0^2-1))$. It follows that $Y_0\le 2/13+5/(49^2-1)$ or $Y_0\le3/13+1/(49^2-1)$, respectively. Both cases give $S_0<1$ and

$$
Z_3\le b_0Y_0+(b_0/49+Y_0)^2/(1-2/49)<1.
$$

The transformations are nonsingular, so $(b,e)$ never becomes $(0,0)$. Since $S<1$ and the shifted numerator is coprime to 7, the congruence prevents exactly one coordinate from vanishing. At the final step $r=0$, so $Z_3<1$ contradicts $7\lvert be\rvert/Q>1$.

Thus three consecutive applications of the auxiliary rule cannot give both 13 matching turns and maximum partial quotient at most five. The [two-step example](twice91.en.md) shows that two is attainable. Reducing $p_j$ modulo $q_j$ recovers ordinary square folding. This relates the argument to [Wang, Section 7](https://hexagonmath.org/pdf/2612.03262v1#page=5), which discusses the factor seven and residue classes.
