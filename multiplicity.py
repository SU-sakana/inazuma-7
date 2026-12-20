"""Check multiplicity certificates. Run beside verify100.py, Python 3.9+.

The proof handles arbitrarily many squarings. This script checks every
odd starting exponent, the exceptional small denominators, and two full
levels of signed folding and complements for each starting pair.
"""
from math import gcd
from verify100 import numerator


# Independent integer inputs indexed by the bound K and odd part c.
SEEDS = {
    3: {
         1: 3,
         3: 145,
         5: 7384,
         7: 358752,
         9: 17710143,
        11: 868617384,
        13: 42268123125,
        15: 2059735493199,
        17: 102048453387488,
        19: 5007299881362088,
        21: 245540911411022077,
        23: 11948003029144694671,
        25: 589522322961483382242,
        27: 28622036054168842403659,
        29: 1422238233370642998749703,
        31: 69180950997132659406440146,
        33: 3391797849622972768744629252,
        35: 167340289821167819874312798233,
        37: 8199674201892360923267005379695,
        39: 401784035910183864415213372437817,
        41: 19687417759614298871556459143870796,
    },
    4: {
         1: 3,
         3: 155,
         5: 7541,
         7: 368138,
         9: 18259700,
        11: 887487973,
        13: 43820371507,
        15: 2130493628454,
        17: 104866097275108,
        19: 5094075027304363,
        21: 252799311285675411,
        23: 12339029916733471851,
        25: 601946823700560882800,
        27: 29639801482154101499342,
        29: 1455289700483751125644432,
        31: 71181731254182790136283085,
        33: 3463815722755572259561721328,
        35: 170052412734584365460043237979,
        37: 8312829803687747462932344301669,
        39: 406688326379852985713755005836603,
        41: 20153864570696572512938608934683513,
        43: 988322548752357796599542193524817416,
        45: 48030085903984075960597840473164601447,
        47: 2348931583683738061804048222609886078037,
        49: 116407407067690566558697205329323998982509,
        51: 5703962946345578466931074626907509545688496,
        53: 279494184369677242748714462516646921468408791,
        55: 13695215034192877815040810871474379013216947769,
        57: 671065536675451012854201740644351396070156698797,
        59: 32882211297097099633913053509582172127858344827598,
    },
}


def check(ok):
    if not ok:
        raise ArithmeticError("multiplicity certificate failed")


def word(p, q):
    check(0 < p < q and gcd(p, q) == 1)
    x, y, digits = p, q, []
    while y:
        a, r = divmod(x, y)
        digits.append(a)
        x, y = y, r
    check(x == 1 and digits[0] == 0 and digits[-1] >= 2)
    return tuple(digits[1:])


def fraction(w):
    p, q = 0, 1
    for a in reversed(w):
        p, q = q, a*q+p
    return p, q


def admissible(w, k):
    return (len(w) >= 2 and min(w) >= 1 and max(w) <= k
            and 2 <= w[0] < k and 2 <= w[-1] < k)


def levels(k, q, seeds, depth=2):
    size = len(seeds)
    for j in range(depth+1):
        check(len(seeds) == size*2**j)
        full = seeds | {q-p for p in seeds}
        check(len(full) == 2*size*2**j)
        children = set()
        for p in seeds:
            w = word(p, q)
            check(2*p < q and admissible(w, k))
            v = (1, w[0]-1) + w[1:]
            check(word(q-p, q) == v and max(v) <= k)
            if j == depth:
                continue
            u, d = w[:-1], w[-1]
            folded = u + (d+1, d-1) + u[::-1]
            expected = {folded, folded[::-1]}
            pair = {q*p-1, q*p+1}
            check({word(x, q*q) for x in pair} == expected)
            children.update(pair)
        q, seeds = q*q, children


def exceptional():
    for q, expected in ((7, 4), (49, 8), (2401, 36)):
        good = {p for p in range(1, q) if p % 7 and max(word(p, q)) <= 3}
        starts = {p for p in good if admissible(word(p, q), 3)}
        print("K=3 c=1 q=", q, "total=", len(good), "starts=", sorted(starts))
        check(len(good) == expected)
    check(len(starts) == 12)
    levels(3, 2401, starts)


def main():
    exceptional()
    for k, limit in ((3, 41), (4, 59), (5, 99)):
        odd = range(1, limit+1, 2)
        if k < 5:
            check(set(SEEDS[k]) == set(odd))
        pairs = 0
        for c in odd:
            q = 7**c
            p = numerator(c) if k == 5 else SEEDS[k][c]
            w = word(p, q)
            check(fraction(w) == (p, q) and max(w) <= k)
            if (k, c) == (3, 1):
                check((p, w) == (3, (2, 3)))
                continue
            check(admissible(w, k) and w != w[::-1])
            h, den = fraction(w[::-1])
            check(den == q and p != h and word(h, q) == w[::-1])
            levels(k, q, {p, h})
            pairs += 1
            print(k, c, p, h, len(w), w[0], w[-1])
        check(pairs == len(odd) - int(k == 3))
        print("PASS K =", k, "odd parts =", len(odd), "ordinary pairs =", pairs)
    print("PASS: 101 starting cases, including the exception K=3, c=1.")


if __name__ == "__main__":
    main()
