"""Exact inverse-side interval search for two successful auxiliary steps.

Only the final fraction must have H<=5 and match the first 13 turns.
Run with Python 3, no arguments, to test all m=1..9 and both signs twice.
"""
from itertools import product
from math import gcd


def check(ok):
    if not ok:
        raise ArithmeticError("failed verification")


def word(a, b):
    check(0 < a < b and gcd(a, b) == 1)
    w = []
    while a:
        d, r = divmod(b, a)
        w.append(d)
        a, b = r, a
    check(w[-1] >= 2)
    u, v = 0, 1
    for d in reversed(w):
        u, v = v, d*v + u
    return w, u, v


def turns(a, b):
    x, y, z = -1, 1, -b
    for j in range(14):
        if (x < 0) != (z < 0):
            return j
        t = -2 if x < 0 else 3
        x, y = x+t*y, y-t*x
        z += a if z < 0 else a-b
    return 14


def jump(a, b, step):
    """If a/b fails, skip all (a+step*j)/b in its first forbidden interval.

    A forbidden complete quotient t >= 6 gives (u*t+U)/(v*t+V),
    between u/v (excluded) and (6u+U)/(6v+V) (included).
    The exact endpoint u/v is skipped only when its denominator is < b,
    as all candidates used here have reduced denominator b.
    """
    x, y = a, b
    u, v, U, V = 0, 1, 1, 0
    while x:
        d, r = divmod(y, x)
        if d > 5:
            if step * (U*v - u*V) > 0:
                c, f = 6*u+U, 6*v+V
            else:
                c, f = u, v
                check(f < b)
            return (c*b - a*f) // (step*f) + 1
        u, v, U, V = d*u+U, d*v+V, u, v
        x, y = r, x
    return 0


def search(m):
    q = 7**m
    b = 7*q**4
    step = q**3
    hits = []
    visited = 0
    for s0, s1 in product((-1, 1), repeat=2):
        c = q*q*s0 + s1
        # 5/11 <= (step*p+c)/b < 6/13 is necessary for H<=5 and 13 matching turns.
        p = (5*b-11*c-1)//(11*step)+1
        last = (6*b-13*c-1)//(13*step)
        check(0 < p <= last+1 <= 7*q)
        while p <= last:
            if not p % 7:
                p += 1
                continue
            a = step*p + c
            # The two possible signs of the inverse give complementary
            # fractions. Only the one below 1/2 can be the reversed word.
            r = a-s1*(q**4+2)
            if s1 < 0:
                r = b-r
            check(0 < 2*r < b and (a*r+s1) % b == 0)
            visited += 1
            k = jump(r, b, s1*step)
            if not k:
                k = jump(a, b, step)
            if not k:
                w, u, v = word(a, b)
                check((u, v) == (a, b) and max(w) <= 5 and turns(a, b) == 13)
                check(word(r, b)[0] == w[::-1])
                hits.append((p, s0, s1))
                k = 1
            check(k > 0)
            p += k
    print("m", m, "visited", visited, "solutions", hits)
    return hits


if __name__ == "__main__":
    for m in range(1, 10):
        h = search(m)
        check(not h if m < 9 else (129008615, 1, 1) in h)
    a, q = 129008615, 7**9
    for n in (10, 19, 37):
        w, u, v = word(a, 7*q)
        check((u, v) == (a, 7**n) and max(w) == 5 and turns(a, 7*q) == 13)
        print(n, "numerator", a, "digits", len(w), "H", max(w), "end", w[-1])
        print("".join(map(str, w)))
        a, q = q*a+1, q*q
