"""Experiments for the removal of the partial quotient 6 (Python 3.9+).
Run python erase_six.py. All positive examples are verified from the integers.
Use --search to repeat the interval search for the three successive offsets.
"""
from argparse import ArgumentParser
from collections import Counter
from math import gcd
from random import Random

P39 = 417605338464866924348561812173757
P77 = 54074207715605054781525582170406763515745179770616876100101539888


def check(b):
    if not b:
        raise ArithmeticError("certificate failed")


def word(p, q):
    check(0 < p < q)
    w = []
    while p:
        d, r = divmod(q, p)
        w.append(d)
        p, q = r, p
    check(q == 1 and w[-1] >= 2)
    return w


def good(p, q):
    while p:
        if q >= 6*p:
            return False
        q, p = p, q % p
    return q == 1


def row(w):
    x, y = 1, 0
    for a in w:
        x, y = a*x+y, x
    return x, y


def check_pair(p, q):
    w = word(p, q)
    check((row(w[1:])[0], row(w)[0]) == (p, q))
    check(max(w) <= 5 and gcd(p, q) == 1)
    return w


def simple_examples():
    check_pair(2, 7)
    check_pair(3, 7)
    for r in (1, 2, 4):
        if r != 1:
            check_pair(r, 7)
        print("q = 7, p = 3, shift", r, "->", 147+r, "/ 343", word(147+r,343))
    q = 7**7
    before = word(7*343*157+1, q)
    after = check_pair(379058, q)
    check(before[:2] == after[:2] and before[-3:] == after[-3:])
    check(before[6] == 6 and len(before) == len(after) == 14)
    print("7^7 local patch:", before[:2], before[2:-3], before[-3:])
    print("                 ", after[:2], after[2:-3], after[-3:])
    for m,p in enumerate((3,22,157,1098,7738,53852,379053),1):
        q = 7**m
        check_pair(p,q)
        pool = [r for r in range(1,q) if good(r,q)]
        hits = [r for r in pool if good(7*q*p+r,7*q*q)]
        print("fixed seed",m,p,"admissible offsets",len(pool),"successes",len(hits))


def interval_search(p, q):
    # A node represents r <= r+t <= s. The Euclidean remainders are
    # (x+u*t, y+v*t) and (a+g*t, b+h*t) for the two fractions.
    # A common endpoint quotient extends throughout the interval by linearity.
    # Skip an interval only when one of the two tests fails throughout.
    rnd = Random(1111)
    r, s = q//3+1, (q-1)//2
    stack = [(r,s,q,0,r,1,7*q*q,0,7*p*q+r,1)]
    while stack:
        r,s,x,u,y,v,a,g,b,h = stack.pop()
        w = s-r
        if w <= 12:
            for t in range(w+1):
                if (r+t)%7 and good(y+v*t,x+u*t) and good(b+h*t,a+g*t):
                    return r+t
            continue
        while y and (z:=x//y)<6 and (yy:=y+w*v) and z==(x+w*u)//yy:
            x,y,u,v = y,x-z*y,v,u-z*v
        if x>=6*y and x+w*u>=6*(y+w*v):
            continue
        while b and (z:=a//b)<6 and (bb:=b+w*h) and z==(a+w*g)//bb:
            a,b,g,h = b,a-z*b,h,g-z*h
        if a>=6*b and a+w*g>=6*(b+w*h):
            continue
        t = (w+1)//2
        left = (r,r+t-1,x,u,y,v,a,g,b,h)
        right = (r+t,s,x+t*u,u,y+t*v,v,a+t*g,g,b+t*h,h)
        stack.extend((left,right) if rnd.getrandbits(1) else (right,left))
    raise ArithmeticError("offset not found")


def chain(search):
    p = 157
    for m,r in ((3,131),(7,311987),(15,1663922341721)):
        q = 7**m
        if search:
            check(interval_search(p,q) == r)
        check_pair(p,q)
        check_pair(r,q)
        check(2*r < q < 3*r)
        base, Q = 7*q*p, 7*q*q
        old = word(base+1,Q)
        new = check_pair(base+r,Q)
        check(old.count(6)==1 and max(old)==6)
        check(old[:2] == new[:2] == [2,5] and 5*Q < 11*(base+r) and 13*(base+r) < 6*Q)
        print("n",2*m+1,"p",p,"r",r,"P",base+r,"Q",Q)
        print("old 6 at",old.index(6)+1,"new maximum",max(new),"new length",len(new))
        p = base+r
    # Separate example with all three fractions beginning [0;2,5,...].
    q = 7**15
    p,r = 2186000732233,2165264304930
    for x,y in ((p,q),(r,q),(7*q*p+r,7*q*q)):
        check(check_pair(x,y)[:2]==[2,5])


def bigger_blocks():
    for m,p in ((39,P39),(77,P77),(78,7**39*P39+1)):
        q = 7**m
        w = check_pair(p,q)
        h = row(w)[1]
        print("parent n",m)
        for k in (1,2,3):
            z = 7**k
            H = max(word(z*q*p+1,z*q*q))
            check(H==z-1)
            hits = [t for t in range(1,z) if t%7 and good(z*q*p+t,z*q*q)]
            print("k",k,"H at +1",H,"hits with 1 <= shift < 7^k",len(hits))
        other = (p,q-p,h,q-h)
        for r in other:
            check_pair(r,q)
        print("H at offsets p, q-p, h, q-h:", [max(word(7*q*p+r,7*q*q)) for r in other])
    for m,p in ((39,P39),(38,7**19*5240137720802576+1),(37,8469265326140423292324363389393)):
        q,z = 7**m,7**(79-2*m)
        check_pair(p,q)
        trials = [t for t in range(1-z,z) if t%7]
        hits = [t for t in trials if good(z*q*p+t,7**79)]
        print("target n=79, m",m,"signed offsets tested",len(trials),"hits",hits)


def grow(pair,m):
    rows = [pair]
    yield rows
    for _ in range(m):
        rows = [(a*x+y,x) for x,y in rows for a in range(1,6)]
        yield rows


def key(x,y,mod):
    # Projective key modulo a power of 7. At least one entry is a unit.
    if x%7:
        return (pow(x,-1,mod)*y)%mod
    check(y%7)
    return mod+(pow(y,-1,mod)*x)%mod


def patches():
    q = 7**39
    w = word(7*q*P39+1,7**79)
    pos = w.index(6)
    check(len(w)==252 and pos==126 and w.count(6)==1)
    # The short proof in erase_six.md excludes even unbounded lengths at
    # the exact denominator when these two exterior blocks are kept.
    v,h = row(w[:92])
    check(w[:92] == w[::-1][:92] and gcd(v,h)==1)
    check(v == 26736027924865001909440 and v**3 > 2*7**79)
    core = w[92:-92]
    a,b = row(core)
    c,d = row(core[1:])
    check(a*v*v+(b+c)*v*h+d*h*h==7**79)
    check(4*a*d == (b+c)**2 and abs(b-c)==2 and a*d-b*c==1)
    print("length-independent obstruction: v =",v,"h =",h)
    print("7^79 old window", w[pos-5:pos+6])
    for rad in (3,4,5):
        left = list(grow(row(w[:pos-rad]),5))
        right = list(grow(row(w[pos+rad+1:][::-1]),6))
        # If the two exterior rows extended towards the middle are (x,y),(u,v),
        # the denominator is xu+yv. Match (x,y) with (-v,u) projectively.
        for k in (12,79):
            mod = 7**k
            L = [Counter(key(x,y,mod) for x,y in rows) for rows in left]
            R = [Counter(key(-y,x,mod) for x,y in rows) for rows in right]
            sums = []
            for size in range(1,12):
                i = size//2
                sums.append(sum(cnt*R[size-i][v] for v,cnt in L[i].items()))
            print("radius",rad,"mod 7^"+str(k),"tested",sum(5**j for j in range(1,12)),"hits",sum(sums))
            if k==79:
                check(sum(sums)==0)


if __name__=="__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--search", action="store_true")
    args = parser.parse_args()
    simple_examples()
    chain(args.search)
    bigger_blocks()
    patches()
    print("PASS")
