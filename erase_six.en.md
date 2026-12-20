# Experiments on removing a partial quotient of 6

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](erase_six.md)

Fix the denominator and allow the numerator to change. For a reduced fraction $0<p/q<1$, use the canonical regular continued fraction $[0;a_1,\ldots,a_\ell]$ with $a_\ell\ge2$. Write $H(p,q)$ for its largest partial quotient. The [Python verifier](erase_six.py) needs only the standard library. Add the option **--search** to repeat the search for the three successive offsets.

## Why a 6 appears

Let $b/h$ be the convergent immediately preceding $p/q$. Then $bq-ph=(-1)^\ell$. Appending a complete quotient $x>1$ gives

$$
\frac{xp+b}{xq+h}.
$$

Set $x=7-h/q$. This gives $(7pq+(-1)^\ell)/(7q^2)$. Since $0<h<q$, we have $6<x<7$. The next partial quotient is necessarily 6. Splitting the last entry $d$ into $d-1,1$ changes the sign and replaces the preceding denominator with $q-h$. The 6 persists. Replacing 7 by $7^k$ while keeping a unit offset introduces $7^k-1$. See also [Wang's folding formula](https://hexagonmath.org/pdf/2612.03262v1#page=3).

For example, take $p/q=3/7$, so $h=2$. Recompute the quotients at denominator 343.

| Numerator | First three divisions | Full word |
|---:|---|---|
| 148 | $343=2\cdot148+47$, $148=3\cdot47+7$, $47=6\cdot7+5$ | 2, 3, 6, 1, 2, 2 |
| 149 | $343=2\cdot149+45$, $149=3\cdot45+14$, $45=3\cdot14+3$ | 2, 3, 3, 4, 1, 2 |

The second uses $7pq+2$. The auxiliary fraction $2/7=[0;3,2]$ also meets the bound. So does $4/7$, yet $7pq+4=151$ gives 2, 3, 1, 2, 6, 2.

## Adding the numerator of another solution

For $q=7^m$, choose $p,r$ with $H(p,q),H(r,q)\le5$. Form $P=7qp+r$ and $Q=7q^2$. Since $7\nmid r$, the fraction is reduced. Each output $P$ becomes the next input $p$.

| $m$ | $p$ | $r$ | Next exponent | $P$ | Position of 6 with offset 1 | Maximum and length with offset $r$ |
|---:|---:|---:|---:|---:|---:|---|
| 3 | 157 | 131 | 7 | 377088 | 7 | 5, 16 terms |
| 7 | 377088 | 311987 | 15 | 2173837591475 | 17 | 5, 33 terms |
| 15 | 2173837591475 | 1663922341721 | 31 | 72242993747079001614093196 | 35 | 5, 75 terms |

At every step $q/3<r<q/2$. Every output starts with $[0;2,5,\ldots]$ and matches the first 13 Inazuma turns. In a separate trial with $m=15$, $p=2186000732233$ and $r=2165264304930$, both inputs and the output started with $[0;2,5,\ldots]$ and had maximum 5.

For each step we tracked intervals of possible integers $r$ and ran the Euclidean algorithms for $r/q$ and $P/Q$ together. While the quotients agree across an interval, each remainder is affine in $r$. Equal endpoint quotients certify the quotient throughout the interval. If either fraction has a quotient at least 6 throughout, discard that interval. Bisect the remaining intervals and verify each success from the integers.

For fixed $p=22$ and $q=49$, none of the sixteen positive candidates with $H(r,q)\le5$ worked. Three successful steps give no universal extension rule. Bound 5 was already known for exponents 7, 15 and 31.

## Replacing a short block

For $7^7=823543$, one can keep the first two and last three terms and change a nine-term block centered at the 6. The vertical bars mark the boundaries.

~~~text
376958 / 823543    2 5 | 2 2 2 2 6 1 1 2 2 | 2 5 2
379058 / 823543    2 5 | 1 3 1 5 2 4 1 2 2 | 2 5 2
~~~

An earlier example for $7^{79}$ had 252 terms with a 6 at position 127. We took three windows, extending by three, four or five entries on each side. Each replacement used only digits 1 through 5 and had length 1 through 11. This gives $\sum_{j=1}^{11}5^j=61\,035\,155$ candidates per window. The respective counts with denominator divisible by $7^{12}$ were 25, 25 and 20. None had denominator divisible by $7^{79}$.

To count the candidates, multiply continued fraction matrices from the two ends toward the center. Let $(x,y)$ and $(u,v)$ be the resulting first rows. The denominator is $xu+yv$. Modulo $7^k$, match $(x,y)$ with unit multiples of $(-v,u)$. Each pair has at least one unit coordinate. Normalize a unit coordinate to 1 with a consistent choice of coordinate, add multiplicities for identical results and fix one split point per length.

### Allowing a middle block of any length

**In this example, keeping the first and last 92 terms forces a 6 for every middle length if the denominator must equal $Q=7^{79}$.**

Write $A(a)=\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)$ and multiply from left to right. The original word has the form $U C_0 U^R$, where $U$ consists of the first 92 terms and $U^R$ is its reversal. The first row of the matrix of $U$ is

$$
(v,h)=(26736027924865001909440,\ 18832514760818733218599).
$$

Here $\gcd(v,h)=1$ and $v^3>2Q$. Replace the middle by $C$, with matrix $N=\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)$. Use subscript zero for the original middle matrix $N_0$ and its entries.

1. The denominator condition is $Q=v^2a+vh(b+c)+h^2d$. For positive digits, $0\le b,c,d\le a\le Q/v^2$, and the same bounds apply to the original matrix.
2. Comparing the equations modulo $v$ gives $d\equiv d_0\pmod v$. Both entries are below $v$, so they agree. Divide the difference by $v$ and compare again modulo $v$. Since $2Q/v^2<v$, this gives $b+c=b_0+c_0$, hence $a=a_0$. Thus $S=(N+N^{\mathsf T})/2$ is unchanged.
3. The folding identity gives $N_0=W B W^{\mathsf T}$. Here $W$ represents the word for $7^{39}$ after removing its initial 92 entries. The matrix $B$ is $\left(\begin{smallmatrix}7&-1\\1&0\end{smallmatrix}\right)$ or its transpose. Hence $S=7uu^{\mathsf T}$ for the first column $u$ of $W$, so $\det S=0$.
4. Write $N=S+\left(\begin{smallmatrix}0&t\\-t&0\end{smallmatrix}\right)$. Then $\det N=t^2$. The determinant must be $\pm1$, forcing $t=\pm1$. Only $N_0$ and its transpose remain. The whole word is the original word or its reversal. Both have final digit 2, so canonical uniqueness forces the 6 to remain.

This conclusion depends on keeping those particular ends fixed. Other fractions with denominator $7^{79}$ do achieve bound 5.

## Larger seeds and higher powers

With the earlier seeds at $m=39,77,78$, we tried $Q=7^kq^2$ and $P=7^kqp+t$. For $k=1,2,3$ and $t=1$ the respective maxima were 6, 48 and 342. For each $k$, none of the offsets $1\le t<7^k$ with $7\nmid t$ achieved bound 5.

We also held $2m+k=79$ fixed. For $(m,k)=(39,1),(38,3),(37,5)$, we tried both signs with $0<\lvert t\rvert<7^k$ and $7\nmid t$. None of the respective 12, 588 and 28,812 candidates succeeded. These tests cover only the specified seeds and offset ranges.
