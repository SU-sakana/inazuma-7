# Two successful steps with an auxiliary denominator

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](twice91.md)

Let $q=7^m$, $m\ge1$, $0<p<7q$ and $7\nmid p$. Apply the following rule twice.

$$
\frac{p}{7q}\longmapsto \frac{qp+s_0}{7q^2}
\longmapsto \frac{q^3p+s_0q^2+s_1}{7q^4},\qquad s_0,s_1\in\{-1,1\}
$$

Require the final fraction to agree with the first 13 Inazuma turns and to have canonical partial quotients at most five.

Take $m=9$, $q=40353607$, $p=129008615$ and $s_0=s_1=1$.

| Denominator | Numerator | Length after the leading zero | Maximum | Last term | Matching turns |
|---|---:|---:|---:|---:|---:|
| $7^{10}$ | 129008615 | 26 | 5 | 2 | 13 |
| $7^{19}$ | 5205962949324306 | 44 | 5 | 3 | 13 |
| $7^{37}$ | 8477460856897685614238047073395 | 86 | 5 | 3 | 13 |

In this example the starting and intermediate fractions also satisfy both conditions. The [verifier](twice91.py) recomputes each continued fraction with the Euclidean algorithm and reconstructs the original fraction from it. It also compares the turn directions directly with the original rule through turn 14.

## Why the search covers all candidates

Write the final fraction as $A/B$. The two conditions imply $5/11\le A/B<6/13$. This gives an interval of possible starting numerators $p$ for each of the four sign choices. We impose no bound or matching requirement on earlier fractions during the search.

Within that interval $A/B$ begins with $[0;2,\ldots]$. Its last term is at least two, so reversing the digits gives another canonical fraction $0<R/B<1/2$. The determinant gives $AR\equiv\pm1\pmod B$. With $A=q^2(qp+s_0)+s_1$, we get

$$
-A^{-1}\equiv A-s_1(q^4+2)\pmod B
$$

Indeed, $(qp+s_0)^2\equiv1\pmod7$ and $B=7q^4$. Write $D$ for the right side. For $s_1=1$ we have $R=D$, and for $s_1=-1$ we have $R=B-D$. Increasing $p$ by one increases $A$ by $q^3$ and changes $R$ by $s_1q^3$.

In either direction we can skip entire intervals whose maximum partial quotient is at least six. For a candidate with a first offending digit, let $t$ denote the complete quotient there and let $u/v,U/V$ be the two preceding convergents, most recent first. The entire range of

$$
\frac{ut+U}{vt+V}\quad(t\ge6)
$$

fails the condition. The endpoints are $(6u+U)/(6v+V)$ and $u/v$. The latter is excluded, and its reduced denominator is smaller than $B$, so it cannot be a candidate. Since the numerator moves in an arithmetic progression, a single integer division gives the smallest positive step count that leaves the interval.

Scanning $1\le m\le9$ this way yields no solutions for $m\le8$ and just the displayed solution for $m=9$. The [obstruction at three steps](other91.en.md) proves that the maximum possible run is exactly two for this rule with both conditions. Other rules and the problem without a turn constraint remain outside its scope.
