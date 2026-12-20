"""Reproduce all 100 examples from small seeds with integer arithmetic.
Python 3.9+, standard library. No network, data files, or GPU needed.
Run python verify100.py, or python verify100.py 99 for a single example.
"""
import sys
from math import gcd
from itertools import product

SMALL = (None, 3, 22, 157, 1098, 7738, 53852)
# n: (m, seed numerator, k, last sign), j = m*2**k - n.
SEEDS = {
     7: ( 4,        1098, 1,  1),
     9: ( 3,         157, 2, -1),
    11: ( 6,       53654, 1,  1),
    13: ( 7,      376767, 1,  1),
    15: ( 8,     2637797, 1,  1),
    17: (10,   129695527, 1,  1),
    19: ( 6,       54098, 2, -1),
    21: ( 3,         157, 3, -1),
    23: ( 7,      377898, 2, -1),
    25: ( 7,      378132, 2,  1),
    27: ( 8,     2646991, 2,  1),
    29: ( 8,     2647857, 2,  1),
    31: ( 9,    18527448, 2,  1),
    33: ( 9,    18533139, 2,  1),
    35: (10,   129702526, 2,  1),
    37: (10,   129698854, 2,  1),
    39: (11,   907849868, 2,  1),
    41: (11,   907855999, 2,  1),
    43: ( 6,       54098, 3, -1),
    45: ( 3,         157, 4, -1),
    47: (13, 44484818961, 2,  1),
    49: ( 7,      378072, 3,  1),
    51: ( 7,      377898, 3, -1),
    53: ( 7,      378132, 3,  1),
    55: ( 9,    18517391, 3, -1),
    57: ( 8,     2647857, 3,  1),
    59: ( 8,     2646991, 3,  1),
    61: ( 8,     2647857, 3,  1),
    63: ( 9,    18527449, 3,  1),
    65: ( 9,    18528714, 3,  1),
    67: ( 9,    18527448, 3,  1),
    69: ( 9,    18533139, 3,  1),
    71: (10,   129694711, 3,  1),
    73: (10,   129694918, 3,  1),
    75: (10,   129702526, 3,  1),
    77: (10,   129698854, 3,  1),
    79: (11,   907865183, 3,  1),
    81: (11,   907870266, 3, -1),
    83: (11,   907849868, 3,  1),
    85: (11,   907855999, 3,  1),
    87: (12,  6355050465, 3, -1),
    89: (12,  6354912843, 3,  1),
    91: ( 6,       54098, 4, -1),
    93: ( 3,         157, 5, -1),
    95: (13, 44559373030, 3, -1),
    97: (13, 44559373030, 3,  1),
    99: (13, 44559373030, 3,  1),
}


def check(b):
    if not b:
        raise ArithmeticError("verification failed")


def numerator(n):
    if not 1 <= n <= 100:
        raise ValueError("use an exponent in 1..100")
    if n <= 6:
        return SMALL[n]
    if n % 2 == 0:
        return numerator(n//2)*7**(n//2)+1
    m, p, k, a = SEEDS[n]
    check(1 <= m <= 13 and 0 < p < 7**m and m*2**(k-1) < n < m*2**k)
    for _ in range(k-1):
        p = p*7**m-1
        m *= 2
    return p*7**(n-m)+a


def turns(p,q):
    # Compare the original recurrence with the rotation of ratio p/q.
    x,y,h = -1,1,-q
    for j in range(14):
        if (x<0) != (h<0):
            return j
        b = -2 if x < 0 else 3
        x,y = x+b*y,y-b*x
        h += p if h<0 else p-q
    return 14


def verify(n,p):
    q = 7**n
    check(0 < p < q and p%7 != 0 and gcd(p,q)==1)
    # Euclid starts with the integer part. Include the final exact division.
    x,y,w = p,q,[]
    while y:
        d,r = divmod(x,y)
        w.append(d)
        x,y = y,r
    check(x==1 and w[0]==0 and min(w[1:])>=1 and max(w)<=5 and 2<=w[-1]<=4)
    u,v = 1,0
    for d in reversed(w):
        u,v = d*u+v,u
    check((u,v)==(p,q))
    if n>=3:
        check(w[1:3]==[2,5] and turns(p,q)==13)
    return w[1:]


def main():
    if len(sys.argv)>1:
        n = int(sys.argv[1])
        p = numerator(n)
        w = verify(n,p)
        print("n =",n,"p =",p,"q =",7**n)
        print("H =",max(w),"length =",len(w),"last =",w[-1],"turns =",turns(p,7**n))
        print("a0 = 0, remaining digits =", "".join(map(str,w)))
        return
    for n in range(1,101):
        p = numerator(n)
        w = verify(n,p)
        print(n,p,len(w),max(w),w[-1],turns(p,7**n))
    q = 7**13
    for n,a in ((95,-1),(97,1),(99,1)):
        nums = set()
        for s,t in product((-1,1),repeat=2):
            p = ((44559373030*q+s)*q*q+t)*7**(n-52)+a
            verify(n,p)
            nums.add(p)
        check(len(nums)==4 and numerator(n) in nums)
    print("PASS: n = 1..100, H <= 5. Exactly 13 matching turns for n = 3..100.")
    print("PASS: four distinct numerators for each of 95, 97, 99.")


if __name__=="__main__":
    main()
