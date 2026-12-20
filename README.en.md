# Inazuma numbers and powers of seven

**[English PDF · 9 pages](inazuma-7-en.pdf)** · [Offline checker](check100-en.html) · [Python verifier](verify100.py) · [All 100 examples](records.json) · [Search history](history.en.md)

[日本語版](README.md) · [Japanese PDF](inazuma-7.pdf) · [Zenn article in Japanese](https://zenn.dev/0629/articles/ea4144fc66542c)

Can you choose a numerator so that every quotient in the Euclidean algorithm is at most five? Take the denominator 343. With the numerator 157 the quotients are 2, 5, 2, 2, 2, 2, including the final exact division. In continued fraction notation,

$$
\frac{157}{343}=[0;2,5,2,2,2,2].
$$

We study this version of Zaremba's conjecture for denominators that are powers of seven. **For each exponent from 1 through 100, the repository gives at least one numerator that works.** We also prove results for several infinite families. Whether the bound five holds for every positive exponent remains open in this work.

S.U. proposed the Inazuma number model and chose the problem. ChatGPT (Codex) assisted with the search, proof drafts, verification code and writing. This research note has not undergone independent peer review or formal verification. We make no claim of priority.

## Run a check

Download the repository using **Code → Download ZIP** and extract it. Open [check100-en.html](check100-en.html) locally in a browser with JavaScript and BigInt support. It works offline. Alternatively, run these commands in the extracted folder using Python 3.9 or later. The scripts use only the standard library.

~~~sh
python verify100.py
python verify100.py 100
~~~

The first command checks all 100 examples and every sign choice for 95, 97 and 99. The second prints the example at exponent 100. Its 232 partial quotients have maximum 5 and end in 2. The [data file](records.json) stores numerators and denominators as decimal strings to preserve every digit.

## What the examples establish

For every integer $1\le n\le100$, the supplied numerator $p$ satisfies

$$
0<p<7^n,\qquad \gcd(p,7^n)=1,\qquad
\frac{p}{7^n}=[0;a_1,\ldots,a_\ell],
$$

$$
1\le a_i\le 5\quad(1\le i\le\ell),\qquad 2\le a_\ell\le4.
$$

We use the canonical regular continued fraction, whose last partial quotient is at least two. Lengths omit the leading zero. For $3\le n\le100$, the first 13 turns of the rational rotation model agree with the original Inazuma rule.

| Range of exponents | Result | Argument |
|---|---|---|
| $n=c\,2^j$ with $c$ odd, $1\le c\le99$, $j\ge0$ | At least $4\cdot2^j$ distinct numerators with bound 5, without a turn constraint | [Counting proof and bounds 3 and 4](multiplicity.en.md) |
| $n=13\cdot2^k-j$ with $j\in\{9,7,5\}$, $k\ge2$ | At least $2^{k-1}$ distinct numerators per exponent with bound 5 and 13 matching turns | [Two starting fractions](method100.en.md) |
| Every integer $n\ge1$ | Bound 6. Between consecutive sixes there are at least 162 other terms. The proportion of sixes is strictly below $1/164$. | [Spacing and frequency](sparse.en.md) |

### The last six examples

| Exponent | Length | Maximum | Last term | Construction |
|---:|---:|---:|---:|---|
| 95 | 220 | 5 | 2 | Common formula, subtract 1 |
| 96 | 192 | 5 | 2 | Fold from 48 |
| 97 | 238 | 5 | 2 | Common formula, add 1 |
| 98 | 232 | 5 | 2 | Fold from 49 |
| 99 | 232 | 5 | 2 | Common formula, add 1 |
| 100 | 232 | 5 | 2 | Fold from 50 |

### A single starting point for 95, 97 and 99

Set $q=7^{13}=96\,889\,010\,407$ and $p_0=44\,559\,373\,030$. These are the 29 partial quotients of $p_0/q$, one digit each.

~~~text
25121334425111312111152211154
~~~

Choose $s,t$ independently from $\{-1,+1\}$ and set

$$
B=(p_0q+s)q^2+t,\qquad
P_n=B\,7^{n-52}+a_n,\qquad
(a_{95},a_{97},a_{99})=(-1,+1,+1).
$$

Each of these exponents has four distinct numerators $P_n$. The examples in the table use $s=t=-1$. Two folds take the exponent from 13 to 26 and then 52. The final step scales the denominator to its target and adjusts the numerator by one. The choice of starting fraction controls the partial quotients.

[find_seed.py](find_seed.py) starts from the prefix $[0;2,5,\ldots]$ and denominator $7^{13}$. Write each target exponent as $13\cdot8-j$. For each $j=9,7,5$, the program checks a shifted starting fraction and two fractions at exponent $52-j$. The **103,096th candidate** in this enumeration met all three sets of conditions. The program takes no target numerator as input.

The [induction](method100.en.md) extends the same checks to every $k\ge2$. At $k=4$, the exponents 199, 201 and 203 each give eight numerators. At $k=5$, the exponents 407, 409 and 411 each give sixteen. The [run log](method100.txt) covers 90 fractions in total for $2\le k\le5$.

### Constructing the example at exponent 100

The numerator at exponent 50 is $p_{50}=825770097619878300769883875906197073042483$. Computing $p_{100}=7^{50}p_{50}+1$ gives

~~~text
1485118653832892119743921697560916181201324865193939748678008691346131998698417811268
~~~

Run the Euclidean algorithm on $7^{100}$ and this integer to recover the last row of the table. The [even fold](sparse.en.md) also works beyond 100 whenever repeatedly dividing the exponent by two leaves an odd part at most 99.

## Searching with runs of ones

Our first solution for exponent 95 has 261 terms. It starts with 2, 5, then 25 ones, a 5 and 53 ones. Its numerator is

~~~text
88360117076948371026247244457016330541605351503724332312111263711505843096741303
~~~

After finding this solution we ran a [controlled comparison](templates.py). Following 2, 5, we placed a block of length 5 through 130. We used ones except for either one entry from 2, 3, 4, 5 or two entries in the order 5, 2. This gives 8,505 placements for each single digit and 366,135 ordered pairs, hence 400,155 patterns per exponent.

We appended a segment starting at term 82 of the first solution for exponent 95. For each exponent and block length, we fixed the length of this segment using the all-ones block. We appended terms until the prefix denominator reached $\lfloor\sqrt{7^n/512}\rfloor$. We then kept that segment length for every variant and left the tail free.

Write the prefix matrix as $\left(\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right)$ and the first column of the remaining matrix as $(x,y)^{\mathsf T}$. The condition on the denominator is $Ax+By=7^n$. The tail must have $1<x/y<6$, so

$$
\frac{7^n}{6A+B}<y<\frac{7^n}{A+B},\qquad
y\equiv(BC-AD)C\,7^n\pmod A.
$$

Across 95, 97 and 99, we examined 12,063,646 integer pairs. The [log](templates.txt) records a single hit at 95 with one 5. We had fixed part of a known solution, so this experiment cannot establish a general advantage for 5. The common formula above also handles 97 and 99.

[Why a 6 can be hard to remove](erase_six.en.md) covers local substitutions and changes to the numerator. [Two successful steps](twice91.en.md) and [the obstruction at three steps](other91.en.md) analyze a different rule with an auxiliary denominator.

## How Inazuma numbers enter the search

Start on a number line, rise by a fixed height and aim an arrow at the origin. Rotate it according to the input. If it points down, follow it to the number line and read the landing coordinate. If it points horizontally or upward, keep its direction and wait for the next input. See [page 2 of the PDF](inazuma-7-en.pdf#page=2).

At position 1 and height 1, take right and down as positive. The arrow begins at $(x,y)=(-1,1)$. For $x<0$ choose R with $b=-2$. Otherwise choose L with $b=3$. Update $(x,y)$ to $(x+by,y-bx)$. This turns the arrow clockwise by $-\arctan b$ and rescales its length. The first 14 choices are RRRLRLRLRLRLRL.

The two angle magnitudes add to $135^\circ$. Keep this sum and let the clockwise fraction be $\rho=p/q$. Measure clockwise from vertical up in units of $135^\circ/q$. Start with $h_0=-q$. For $h_i<0$ choose R and add $p$. Otherwise choose L and add $p-q$. We compare turn directions only.

After the first turn, $p-q\le h_i<p$. In these examples $1/3<\rho<2/3$, so the direction stays within $90^\circ$ of vertical up. The arrow remains in the air.

### Why the prefix 2, 5 gives 13 matching turns

The number of L choices in the first $j\ge1$ steps is $\lfloor(j-1)\rho\rfloor$. Indeed, $h_j=jp-q-q\lfloor(j-1)\rho\rfloor$. The condition $h_j\ge0$ means that the floor increases by one at the next step.

A continued fraction starting with $[0;2,5,\ldots]$ equals $5/11$ if it stops there. With a remaining complete quotient $T>1$, its value is $(5T+1)/(11T+2)$. Thus $5/11\le\rho<6/13$. Throughout this interval the values $\lfloor i\rho\rfloor$ for $i=1,\ldots,13$ are

~~~text
0 0 1 1 2 2 3 3 4 4 5 5 5
~~~

The first 13 turns agree and the 14th differs. The examples $3/7$ and $22/49$ agree for nine and eleven turns respectively.

### Why the period is exactly the denominator

After the first turn, the state adds $p$ modulo $q$ using the representative in $[p-q,p)$. Since $\gcd(p,q)=1$, its least period is $q$. The turn sequence also has period $q$. If any period $T$ contains $v$ left turns, their limiting frequency is $v/T=p/q$. Thus $q$ divides $T$. The claim concerns the rational model after its first turn. The original Inazuma process has its own dynamics.

## Reproduction guide

| Command | What it checks |
|---|---|
| [python verify100.py](verify100.py) | Generates the numerators, recomputes every quotient from the integer part through the last term and reconstructs the fraction |
| [python find_seed.py](find_seed.py) | Searches again for the common starting fraction at exponent 13 |
| [python method100.py](method100.py) | Tests the four initial fractions and the matrix identities for three infinite families |
| [python templates.py](templates.py) | Repeats the comparison for 95, 97 and 99 |
| [python sparse.py](sparse.py) | Checks the construction with bound 6 for 1 through 512, then 999, 2026 and 8191 |
| [python multiplicity.py](multiplicity.py) | Verifies the starting cases for bounds 3, 4 and 5 |
| [python history.py](history.py) | Checks seven earlier solutions and the exact gap at exponent 415 |

The [English offline checker](check100-en.html) obtains each quotient by repeated subtraction, compares the results with the saved digits and computes turn directions using floors. This gives a separate check of the Python results.

## Prior work

- [T. Komatsu, *On a Zaremba’s Conjecture for Powers*](https://sjm.anubih.ba/index.php/sjm/article/view/448) gives the bound 3 for powers of seven when the odd part of the exponent is at most 11.
- [N. Shulga, *Radical bound for Zaremba's conjecture*](https://arxiv.org/abs/2310.09801) implies the bound 6 for every power of seven. The construction here also controls the gaps and proportion of sixes.
- [Z. Wang, *Bounded continued fractions for powers of seven*, v1](https://hexagonmath.org/2612.03262v1) gives at least $4\cdot2^j$ numerators for bound 5 and odd part $c\le73$, and reports a Lean formalization. We use integer checks of the initial cases up to $c=99$ and both signs of the folding operation. The Lean formalization cited here refers to Wang's work.
