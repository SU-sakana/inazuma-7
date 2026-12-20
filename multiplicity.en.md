# Counting numerators for the same denominator

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](multiplicity.md)

Let $N_K(q)$ count the integers $0<p<q$ with $\gcd(p,q)=1$ for which the canonical continued fraction $p/q=[0;a_1,\ldots,a_\ell]$ satisfies $a_i\le K$ for every $i$. The last term is at least two. We impose no condition on the Inazuma turns.

**Result.** For every positive odd $c$ in the indicated range and every integer $j\ge0$,

$$
N_K\!\left(7^{c\,2^j}\right)\ \ge\ 4\cdot2^j.
$$

| Bound $K$ | Odd part $c$ | Number of starting cases |
|---:|---:|---:|
| 3 | 1 through 41 | 21 |
| 4 | 1 through 59 | 30 |
| 5 | 1 through 99 | 50 |

The counting argument and treatment of small denominators follow Ziheng Wang, *Bounded continued fractions for powers of seven*, v1, [Section 2, Lemma 3](https://hexagonmath.org/pdf/2612.03262v1#page=2) and [Section 3](https://hexagonmath.org/pdf/2612.03262v1#page=3). We verify the ranges in the table using the starting values supplied here.

## Proof

Call a word of at least two partial quotients a seed if all its entries lie in $[1,K]$ and both ends lie in $[2,K-1]$. Let $M=\left(\begin{smallmatrix}q&h\\p&r\end{smallmatrix}\right)$ be the product of $A(x)=\left(\begin{smallmatrix}x&1\\1&0\end{smallmatrix}\right)$ in word order.

1. **Reversal gives two numerators.** Reversing the word gives $M^{\mathsf T}$, hence numerator $h$ with the same denominator $q$. Both words are canonical since the endpoints are at least two. If the seed is not a palindrome, uniqueness gives $p\ne h$.
2. **Each squaring doubles the count.** Write the seed as $U,d$. Both $U,d+1,d-1,\operatorname{rev}U$ and its reversal are seeds. Indeed, $A(d+1)A(d-1)=A(d)\left(\begin{smallmatrix}1&-1\\1&0\end{smallmatrix}\right)A(d)$. The new top left entry is $q^2$ and the off-diagonal entries are $pq\pm1$. The two children of each parent are distinct. Different parents give different children since $p<p'$ implies $pq+1<p'q-1$ for these denominators.
3. **Taking complements doubles the final count.** A seed represents a fraction less than $1/2$. Replace $a_1$ with $1,a_1-1$ to obtain the canonical expansion of $1-p/q$ while preserving the bound. Every complement is above $1/2$.

One nonpalindromic seed at denominator $7^c$ therefore yields $2\cdot2^j\cdot2$ numerators after $j$ squarings and the final complements. This works in 100 of the 101 starting cases. The exception is $(K,c)=(3,1)$.

### The exceptional case

Direct enumeration gives $N_3(7)=4$, $N_3(49)=8$ and $N_3(2401)=36$. At denominator 2401 there are twelve seeds with both ends equal to two. Their numerators are

~~~text
863 881 883 909 927 930 932 992 1009 1047 1048 1060
~~~

For $c=1$ and $j\ge2$, apply $j-2$ squarings and take complements. This yields at least $12\cdot2^{j-2}\cdot2=6\cdot2^j$ numerators.

## Verification

Keep [multiplicity.py](multiplicity.py) and [verify100.py](verify100.py) in the same folder. Run the following with Python 3.9 or later.

~~~text
python multiplicity.py
~~~

For bounds 3 and 4 the script uses numerator tables. For bound 5 it uses a formula. It recomputes all partial quotients through the last one. For each ordinary case it checks the bound, both endpoints, nonpalindromicity, the numerator and denominator after reversal, and all sign choices and complements through two squarings. The numeric rows list $K,c,p,h$, length, first term and last term. The proof above handles arbitrary $j$.
