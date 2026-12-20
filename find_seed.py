"""Search for a common seed at m=13. Uses no stored numerators."""
from method100 import verify

M = 13
Q = 7**M


def admissible(p, q):
    if not (0 < p < q and 2 <= q//p <= 4):
        return False
    while p:
        d, r = divmod(q, p)
        if d > 5:
            return False
        q, p = p, r
    return q == 1 and 2 <= d <= 4


def candidates(a=11, b=2, c=5, d=1):
    # Start at [0;2,5]. Extend the prefix, then solve a*x + b*y = Q
    # for the first column (x,y) of a potential remaining word, x/y in (1,6).
    if 10*a*a < Q:
        for digit in range(1,6):
            yield from candidates(digit*a+b, a, digit*c+d, c)
        return
    lo, hi = Q//(6*a+b)+1, (Q-1)//(a+b)
    first = lo + ((b*c-a*d)*c*Q-lo) % a
    for y in range(first, hi+1, a):
        x = (Q-b*y)//a
        u, v, last = x, y, 0
        while v and u < 6*v:
            last, r = divmod(u, v)
            u, v = v, r
        if v or u != 1 or last > 4:
            continue
        yield c*x+d*y


def works(p, j, a):
    h = 7**j
    if not admissible(p-a*(Q//h), Q):
        return False
    L = Q**2//h
    return all(admissible((Q*p+t)*L+a, Q**2*L) for t in (-1,1))


def find():
    for i, p in enumerate(candidates(), 1):
        choices = []
        for j in (9,7,5):
            a = next((a for a in (-1,1) if works(p, j, a)), None)
            if a is None:
                break
            choices.append((j,a))
        if len(choices) == 3:
            print("candidate", i, "p =", p, "choices =", choices)
            for j,a in choices:
                verify(M, p, j, a, max_k=3)
            return
    raise ArithmeticError("no common seed found")


if __name__ == "__main__":
    find()
