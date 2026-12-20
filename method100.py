"""Verify three seeds and the continued-fraction concatenation rule.

Python 3. No packages. Run as 'python method100.py' or import verify().
"""
from itertools import product
from math import gcd


def check(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def word(p, q):
    check(0 < p < q and gcd(p, q) == 1)
    a, b, w = q, p, []
    while b:
        t, r = divmod(a, b)
        w.append(t)
        a, b = b, r
    check(len(w) >= 2 and max(w) <= 5 and 2 <= w[0] <= 4 and 2 <= w[-1] <= 4)
    return w


def matrix(w):
    a, b, c, d = 1, 0, 0, 1
    for digit in w:
        a, b, c, d = a*digit+b, a, c*digit+d, c
    return a, b, c, d


def splice(x, y, z, s):
    w = x[:-1]+[x[-1]+s, z[0]-s]+z[1:-1]+[z[-1]-s, y[-1]+s]+y[:-1][::-1]
    check(len(w) == len(x)+len(y)+len(z))
    return w


def turns(p, q):
    x, y, t = -1, 1, -q
    for j in range(14):
        if (x < 0) != (t < 0):
            return j
        b = -2 if x < 0 else 3
        x, y = x + b*y, y - b*x
        t += p if t < 0 else p-q
    return 14


def verify(m, p0, j, a, max_k=5, require_turns=True):
    check(a in (-1, 1) and 1 <= j <= m and max_k >= 2)
    q0, h = 7**m, 7**j
    r0 = p0-a*(q0//h)
    print("m =", m, "j =", j, "a =", a, "p0 =", p0, "r0 =", r0)
    for u in (p0, r0):
        w = word(u, q0)
        check(matrix(w)[::2] == (q0, u))
        print("seed", u, "digits", "".join(map(str, w)))
    for k in range(2, max_k+1):
        n = m*(2**k)-j
        nums, lengths = set(), set()
        for signs in product((-1, 1), repeat=k-1):
            p, r, q = p0, r0, q0
            for s in signs[:-1]:
                p, r, q = p*q+s, r*q+s, q*q
            check(p-r == a*(q//h))
            s = signs[-1]
            L = q*q//h
            P = (q*p+s)*L+a
            Q = q*q*L
            w = word(P, Q)
            check(Q == 7**n and matrix(w)[::2] == (Q, P))
            if require_turns:
                check(w[:2] == [2, 5] and turns(P, Q) == 13)
            if k > 2:
                x, y = word(p, q), word(r, q)
                t = signs[-2]
                c, f = p-2*t, r-2*t
                U, V = c*(q//h)+a, f*(q//h)-a
                z = word(U, L)
                check(matrix(x)[:3] == (q, c, p))
                check(matrix(y)[:3] == (q, f, r))
                check(matrix(z) == (L, V, U, (U*V+1)//L))
                check(splice(x, y, z, s) == w)
            nums.add(P)
            lengths.add(len(w))
            if k == 3 and signs == (-1, -1):
                print("example n =", n, "P =", P, "end =", w[-1])
        check(len(nums) == 2**(k-1))
        print("k =", k, "n =", n, "distinct =", len(nums), "lengths =", sorted(lengths))


if __name__ == "__main__":
    for j, a in ((9, -1), (7, 1), (5, 1)):
        verify(13, 44559373030, j, a)
    print("PASS")
