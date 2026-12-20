# Infinite families from two starting fractions

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](method100.md)

## Theorem

Let $q_0=7^m$, $h=7^j$, $1\le j\le m$ and $a\in\{-1,1\}$. Put

$$
r_0=p_0-aq_0/h
$$

Call a reduced fraction in $(0,1)$ **admissible** if its canonical regular continued fraction $[0;b_1,\ldots,b_\ell]$ has $\ell\ge2$, every $b_i$ lies between 1 and 5, and both $b_1$ and $b_\ell$ lie between 2 and 4.

Assume that all four of the following fractions are admissible.

$$
\frac{p_0}{q_0},\quad\frac{r_0}{q_0},\quad
\frac{(q_0p_0+1)q_0^2/h+a}{q_0^4/h},\quad
\frac{(q_0p_0-1)q_0^2/h+a}{q_0^4/h}.
$$

For any sequence of signs $s_1,s_2,\ldots\in\{-1,1\}$, define

$$
q_i=q_{i-1}^2,\quad p_i=q_{i-1}p_{i-1}+s_i,\quad
r_i=q_{i-1}r_{i-1}+s_i=p_i-aq_i/h
$$

Then, for every $k\ge2$, the following fraction is admissible.

$$
C_k=\frac{(q_{k-1}/h)p_{k-1}+a}{q_{k-1}^2/h}
$$

Its reduced denominator is $7^{2^k m-j}$. For fixed $k$, the $2^{k-1}$ choices of the first $k-1$ signs give distinct numerators.

## Proof

### The two outer words

Use the matrices

$$
A(x)=\begin{pmatrix}x&1\\1&0\end{pmatrix},\qquad
B_s=\begin{pmatrix}1&-s\\s&0\end{pmatrix}\qquad (s=\pm1)
$$

For a word $w=(b_1,\ldots,b_\ell)$ of partial quotients, write $M(w)=A(b_1)\cdots A(b_\ell)$. Its first column gives the denominator above the numerator. Reversing a word transposes its matrix. Direct multiplication gives

$$
A(x)B_s A(y)=A(x+s) A(y-s).
$$

When both entries at a join lie between 2 and 4, the adjusted entries lie between 1 and 5.

Let $X$ be the matrix of an admissible fraction $p/q$ and let $e=\det X=\pm1$. An ordinary fold gives

$$
X B_{et} X^{\mathsf T}
=\begin{pmatrix}q^2&qp-t\\qp+t&p^2\end{pmatrix}\qquad (t=\pm1).
$$

The two outer entries equal the original first entry. The identity above handles the join. It follows that $p_i/q_i$ and $r_i/q_i$ are admissible at every stage, with determinant 1 for $i\ge1$.

### Identifying the middle word

Suppose $C_k$ is admissible for every sign choice. The last two fractions in the hypothesis give the base case $k=2$. To construct $C_{k+1}$, write

$$
q=q_{k-1},\quad p=p_{k-1},\quad r=r_{k-1},\quad
t=s_{k-1},\quad s=s_k,\quad L=q^2/h
$$

Write the matrices of $p/q$ and $r/q$ as

$$
X=\begin{pmatrix}q&c\\p&d\end{pmatrix},\qquad
Y=\begin{pmatrix}q&f\\r&g\end{pmatrix}
$$

By the ordinary fold, $c=p-2t$ and $f=r-2t=c-aq/h$. Put

$$
U=cq/h+a,\qquad V=fq/h-a
$$

Then $U/L$ is $C_k$ with its last sign $t$ replaced by $-t$. The induction hypothesis makes it admissible.

We claim that the canonical matrix of $U/L$ is

$$
Z=\begin{pmatrix}L&V\\U&(UV+1)/L\end{pmatrix}
$$

First,

$$
UV+1=(q/h)^2(cf-1)
$$

Both $c$ and $f$ are congruent to $-t$ modulo $h$, since $h$ divides $q_{k-2}$. Thus $h$ divides $cf-1$, and $L$ divides $UV+1$.

Next, $f/q$ comes from reversing the most recent sign for $r_{k-1}/q$. It is admissible, so $1/5<f/q<1/2$. Since $L\ge q\ge49$ and $q/h\ge7$, we have $0<V/L=f/q-a/L<1/2$. For the upper bound, use $q/2-f\ge1/2>h/q$.

The upper right entry of the canonical matrix must be congruent to either $U^{-1}$ or $-U^{-1}$ modulo $L$. It is positive and below $L/2$ because the last digit is at least two and the word has at least two digits. Of the two complementary residues, only $V$ meets these conditions. The determinant then fixes the lower right entry as written.

### Joining the three words

Form the product

$$
K=X B_s Z B_s^{\mathsf T}Y^{\mathsf T}.
$$

The middle word has length at least two, so the two joins affect different entries. On the left, add $s$ to the last entry of $X$ and subtract $s$ from the first entry of $Z$. On the right, subtract $s$ from the last entry of $Z$ and add $s$ to the last entry of $Y$ before reading that word in reverse. The two outside entries remain unchanged.

Substitute $U=cL/q+a$ and $V=fL/q-a$ into the first column of the product. Multiplication gives

$$
K_{11}=\frac{q^2}{L}\big((L-sa)(L+sa)+1\big)=q^2L,\qquad
K_{21}-\frac pq K_{11}=sL+a.
$$

The numerator is $(qp+s)L+a$ and the denominator is $q^2L$. This gives $C_{k+1}$, in lowest terms since $\det K=1$. The joins preserve admissibility, completing the induction.

Finally, the numerator of $C_k$ determines $p_{k-1}$ by subtracting $a$ and dividing by $q_{k-1}/h$. The residue of $p_i$ modulo $q_{i-1}$ determines $s_i$ uniquely, and then $p_{i-1}$ follows. Different initial sign strings therefore give distinct numerators.

## Three applications

Take $m=13$ and $p_0=44559373030$. The first two partial quotients of $p_0/q_0$ are 2 and 5. The last is 4. [method100.py](method100.py) checks all four initial fractions for each row with integer arithmetic. The last three columns give denominator exponents.

| $j$ | $a$ | $r_0$ | Length of $C_2$ for either sign | $k=3$ | $k=4$ | $k=5$ |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | −1 | 44559375431 | 102 | 95 | 199 | 407 |
| 7 | +1 | 44559255381 | 112 | 97 | 201 | 409 |
| 5 | +1 | 44553608229 | 110 | 99 | 203 | 411 |

All six base cases $C_2$ start with 2, 5. The common starting word has 29 entries. Ordinary folding and the construction above change only the final entry of the left word, so the first two entries persist for all $k\ge3$. Consequently every $C_k$ here agrees with the [Inazuma rule](README.en.md) for the first 13 turns.

These three families leave other exponents open. Applying the theorem to new data requires checking both $C_2$ fractions as well as the two starting fractions.
