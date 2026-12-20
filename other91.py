"""Auxiliary denominator Q=7*q^2, P=q*p+s. CPU only, no packages."""
from fractions import Fraction as F
from itertools import product


def word(p,q):
    out=[]
    while p:
        d,r=divmod(q,p)
        out.append(d)
        p,q=r,p
    if q!=1:
        raise ArithmeticError("not reduced")
    return out


def small(m,j):
    q=7**m
    hits=[]
    # If the final angle is in (31/68,6/13), the initial numerator
    # differs from 7*q times that angle by less than q/(q*q-1) < 1.
    for p in range(31*7*q//68-1,42*q//13+2):
        if p%7==0:
            continue
        for signs in product((-1,1),repeat=j):
            a,b=p,q
            for s in signs:
                a,b=a*b+s,b*b
            if 11*a>=5*(7*b) and 13*a<6*(7*b):
                w=word(a,7*b)
                if max(w)<=5:
                    if signs[-1]!=1:
                        raise ArithmeticError("wrong sign")
                    hits.append((p,signs,a,w[-1]))
    return hits


def check():
    q=7**45
    for p in (343915940519869426997022244634184327478,
              343915958127129470669486396775083871768,
              343915953255324984292485050875031638705):
        if max(word(p,7*q))>5:
            raise ArithmeticError("parent")
        print("m=45 p",p,"mod7",p%7,"H(-1), H(+1)",
              [max(word(q*p+s,7*q*q)) for s in (-1,1)])
    for t,k,z in [(1,5,3),(2,4,3),(3,1,1),(4,1,1)]:
        b=max(7*k*abs(k*(x+F(t,7))-z) for x in (F(31,68),F(6,13)))
        if not b+F(2*k*k,49**2)<1:
            raise ArithmeticError("bound")
        print("residue",t,"test k",k,"upper",b)
    for r,k,z in [(1,5,3),(4,1,1)]:
        y=max(7*abs(k*(x+F(r,7))-z) for x in (F(31,68),F(6,13)))+F(k,49**2-1)
        if not k*y+(F(k,49)+y)**2/(1-F(2,49))<1:
            raise ArithmeticError("propagation")
    for t,b,c in product(range(1,7),(-1,1),(-1,1)):
        reachable={i*t+j*b+k*c for i,j,k in product((0,1),repeat=3)}
        if not ({r%7 for r in reachable}&{1,4}):
            raise ArithmeticError("coverage")
    for m in range(1,7):
        for j in (1,2,3):
            hits=small(m,j)
            if (j==3 or m==1) and hits:
                raise ArithmeticError("three-step violation")
            print("m",m,"steps",j,"hits",len(hits),"sample",hits[:1])


if __name__=="__main__":
    check()
