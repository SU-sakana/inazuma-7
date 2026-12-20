# At least 162 intervening terms between sixes

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](sparse.md)

## Statement

For every integer $n\ge1$ we construct a regular continued fraction with reduced denominator exactly $7^n$ and the following properties.

- The integer part is zero. All subsequent partial quotients lie between 1 and 6. The final one is at least 2.
- At least **162 terms at most five** lie strictly between any two consecutive occurrences of 6. Their indices differ by at least 163.
- Among the terms after the leading zero, the proportion of sixes is strictly less than $1/164$, or less than **0.610%**.
- For $n\ge3$, the first 13 turns of the [rational rotation model](README.en.md) agree with the original Inazuma rule.

## Where the 6 comes from

Write the word as $w=(U,d)$, with $U$ nonempty, the first term equal to 2, and $2\le d\le4$. Set $A(x)=\left(\begin{smallmatrix}x&1\\1&0\end{smallmatrix}\right)$. Multiply these matrices in word order to get $M$ with first column $(q,p)^{\mathsf T}$ and determinant $\epsilon=(-1)^{\ell}$, where $\ell$ denotes the length of $w$. Then

$$
M\begin{pmatrix}z&-1\\1&0\end{pmatrix}M^{\mathsf T}
=\begin{pmatrix}zq^2&zqp-\epsilon\\zqp+\epsilon&zp^2\end{pmatrix}.
$$

We want the numerator $zqp+1$, so transpose the whole product if $\epsilon=-1$. The result has determinant 1, hence gives a reduced fraction. For $q=7^m$, setting $z=7^e$ with $e=0,1$ produces the exponent $2m+e$.

We need only rewrite $A(d)\left(\begin{smallmatrix}z&-1\\1&0\end{smallmatrix}\right)A(d)$ as a product of ordinary continued fraction matrices. Direct multiplication gives the two rows below.

| Next exponent | $z$ | Central entries before transposition | New length |
|---|---:|---|---:|
| $2m$ | 1 | $d+1,\ d-1$ | $2\ell$ |
| $2m+1$ | 7 | $d,\ 6,\ 1,\ d-1$ | $2\ell+2$ |

The left word is $U$ and the right word is its reversal. Transposing reverses the central entries. For odd target exponents this construction introduces a 6 through $7-1$. Other constructions may avoid it. Both outside entries of the new word equal 2.

## Starting points and algorithm

Use the [100 verified examples](verify100.py) for $n\le100$. For larger $n$, repeatedly divide by two and round down until the result is at most 100. If this takes $h$ steps and ends at $m$, then $50\le m\le100$ and $n=2^h m+r$ with $0\le r<2^h$.

For these 51 possible starting points, use the seed function in [sparse.py](sparse.py). We replace 16 representative examples with longer alternatives. All 51 have bound 5, begin with 2, 5 and end in 2 through 4. The shortest has 162 terms at exponent 51. One can verify them by applying the Euclidean algorithm to the numerators and denominators.

Read the discarded binary remainders in reverse order. For each bit $e$, perform the fold in the corresponding row above. These long seeds keep their first two entries throughout.

## Gaps and frequency

We maintain the following invariant. Every pair of successive sixes has at least 162 intervening terms. If the word contains a 6, at least 162 terms also precede the first 6 and follow the last one. Initially the word contains no 6 and has length at least 162.

Each fold removes the last term from each copy of the original word. Each end of the central block contributes at least one term at most five, replacing the lost margin on both sides. Even if a new 6 appears in the center, at least 162 terms separate it from the closest existing 6 on either side. If the previous word had no 6, each side of the new 6 contains at least the entire previous length. This proves the invariant after any finite number of folds.

The count $b$ of sixes and the length $L$ change by $b'=2b+e$ and $L'=2L+2e$. With initial length $L_m$, reading the bits in reverse gives

$$
b=r,\qquad L=2^h L_m+2r,\qquad
L-164b\ge162(2^h-r)>0.
$$

Thus $b/L<1/164$. The examples at $n\le100$ have $b=0$.

## An application using only even folds

If the odd part of $n$ is at most 99, we can halve even exponents until we reach 100 or less. Starting with the representative there and reversing the steps with even folds introduces no 6. If the original exponent exceeds 100, the starting exponent is at least 51, so the first two entries persist. For instance, $99,198,396,792,\ldots$ all admit bound 5.

The two procedures may select different fractions. At 102 one even fold from 51 suffices. At 101 the uniform procedure takes an odd fold from 50.

## Sharpness for this construction

For $n=415$ the sixes occupy positions 163, 327, 492, 655, 819, 984 and 1148. Exactly 162 terms separate positions 492 and 655.

For $n=52\cdot2^h-1$ with $h\ge1$, we have $m=51$, $L_m=162$ and $r=2^h-1$. The frequency is

$$
\frac{2^h-1}{164\cdot 2^h-2}\longrightarrow \frac{1}{164}.
$$

Thus 162 and $1/164$ are the best uniform gap and frequency bounds for this procedure. A different choice of fractions could improve them.
