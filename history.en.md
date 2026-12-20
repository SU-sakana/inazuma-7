# How the search developed

[English guide](README.en.md) · [English PDF](inazuma-7-en.pdf) · [日本語版](history.md)

We fixed the denominator $7^n$ and varied the numerator. Throughout, the canonical regular continued fraction ends in a term of at least two, and lengths exclude the integer part. The [early examples](history.json) and the [100 representative examples](records.json) are separate collections. Both work. The same denominator can admit several numerators with different lengths.

## Why removing a 6 is hard

The ordinary fold from exponent $m$ to $2m+1$ inserts $7-1=6$ at the center. We tested whether we could preserve the denominator and change only nearby entries. See the [examples and local replacements](erase_six.en.md).

In a [near miss at exponent 93](pivot93.py), the only 6 occurred at position 223 among 273 terms. We kept just the first 143 terms and allowed every later term and the length to change. None of the 23,866,838 integer pairs produced a fraction with bound 5. The enumeration uses the same fixed matrix and denominator equation as the [template comparison](README.en.md). For this candidate at least one of the first 143 terms must change, at least 80 positions before the 6.

We also tried changing $p/(7q)$ to $(qp\pm1)/(7q^2)$. See [the example at exponents 10, 19 and 37](twice91.en.md) and [why three steps fail](other91.en.md). This restriction applies to this particular rule with both the bound 5 and 13 matching turns.

## Long runs of ones

After the prefix 2, 5, each additional 1 makes the next convergent denominator the sum of the previous two. Replacing a 1 changes the remaining integer pairs. In the table, $1^r$ denotes a run of $r$ ones. The displayed block fixes only the beginning, so more ones may follow.

| Exponent | Block immediately after 2, 5 | Total terms |
|---:|---|---:|
| 77 | First eleven entries only, 2, 1, 1, 3, 3, 1, 3, 2, 3, 1, 3 | 186 |
| 85 | $1^{85}$ | 234 |
| 87 | $1^{34},2,1^{55}$ | 247 |
| 89 | $1^{102},2,1^7$ | 257 |
| 91 | $1^5,2,1^{97}$ | 257 |
| 93 | $1^{80},5$ | 245 |
| 95 | $1^{25},5,1^{53}$ | 261 |

For exponent 93, we fixed terms 84 through 129 of the discovered solution. We filled positions 3 through 83 with ones and optionally replaced one of them with 2, 3, 4 or 5. All terms after position 129 were free. The 325 patterns yielded 12,579,143 pairs. Only one succeeded, with a 5 at position 83. To reproduce this result use the 46-term run of [compare93.py](compare93.py) with the full option. The 48-term run overlaps it and is excluded from the count.

For 95, 97 and 99, we also tried replacing a single entry or placing a 5 followed later by a 2. The experiment reproduced the earlier solution for 95 and found none for 97 or 99. We returned to smaller denominators and found a [common starting point at exponent 13](method100.en.md) for all three. A comparison conditioned on part of a known solution cannot tell us which digit works best in general.

## Reproducing the experiments

Use Python 3.9 or later. The first command checks the seven early numerators. The rest reproduce individual experiments.

~~~sh
python history.py
python erase_six.py
python twice91.py
python other91.py
python pivot93.py
python compare93.py --full
python templates.py
~~~
