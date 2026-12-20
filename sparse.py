"""Construct and check a sparse sequence for denominator 7**n. Python 3.9+."""
from math import gcd
from sys import argv
from verify100 import check, verify, numerator, turns

# Alternative, longer starting words for the bound on the spacing.
REPLACE = {
    50: 825767996566710149869881512178343338231327,
    51: 5779724047818179659337763772712046935548091,
    52: 40522452445317509741653959355842745592243531,
    53: 283061676985440430867290678226239739846697786,
    54: 1975515609109591777909033540496305668439675748,
    55: 13878249217383303038115210957407750878368520031,
    56: 97168550673238566717298419799997527653884647563,
    57: 680034184755108972517002924434746314602737126595,
    58: 4760182735136390060406910921235942560347142615832,
    59: 33321676424703840295500069461323262855800711274131,
    60: 233301847763711962616299727570263065352549196958973,
    61: 1632494988337140577190919305432116783080055682983477,
    63: 80005344974186507430300320881308459256691059193334753,
    64: 560157748502028291931200996842808821408292137331631447,
    66: 27441833326149057357733920142255241776692333352312811695,
    72: 3228205386217636022671872678828095973101780918659534759088012,
}


def seed(m):
    p = REPLACE[m] if m in REPLACE else numerator(m)
    w = verify(m, p)
    check(50 <= m <= 100 and len(w) >= 162 and w[:2] == [2, 5])
    return p, w


def construct(n):
    if n < 1:
        raise ValueError("n must be a positive integer")
    if n <= 100:
        p = numerator(n)
        return p, verify(n, p)
    m, steps = n, []
    while m > 100:
        steps.append(m % 2)
        m //= 2
    p, w = seed(m)
    base, length = m, len(w)
    for bit in reversed(steps):
        d = w[-1]
        join = [d, 6, 1, d-1] if bit else [d+1, d-1]
        if len(w) % 2:
            join.reverse()
        w = w[:-1] + join + w[:-1][::-1]
        p, m = p * 7**(m+bit) + 1, 2*m + bit
    q = 7**n
    check(m == n and 0 < p < q and gcd(p, q) == 1 and turns(p, q) == 13)
    a, b, digits = q, p, []
    while b:
        d, r = divmod(a, b)
        digits.append(d)
        a, b = b, r
    check(a == 1 and digits == w and 1 <= min(w) <= max(w) <= 6 and w[-1] == 2)
    index = [i for i, d in enumerate(w) if d == 6]
    scale = 1 << len(steps)
    r = n - scale * base
    check(len(index) == r and len(w) == scale*length + 2*r and 164*r < len(w))
    if index:
        check(min(index[0], len(w)-1-index[-1]) >= 162)
        check(all(j-i-1 >= 162 for i, j in zip(index, index[1:])))
    return p, w


if __name__ == "__main__":
    if len(argv) == 2:
        n = int(argv[1])
        p, w = construct(n)
        print("n =", n, "length =", len(w), "sixes =", w.count(6), "H =", max(w))
        if n <= 1000:
            print("p =", p)
        print("PASS")
    else:
        print("Minimum seed length and exponent =", min((len(seed(m)[1]), m) for m in range(50, 101)))
        for n in list(range(1, 513)) + [999, 2026, 8191]:
            construct(n)
        print("PASS: 1..512, 999, 2026, 8191")
