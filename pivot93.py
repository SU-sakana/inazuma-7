"""A separate pivot experiment for 7**93. Standard library, Python 3.9+.
For each prefix examine every continuation of arbitrary length and last
quotient up to 5, even allowing the suffix to change.
"""
from math import gcd
P=1803267695447413303855502517326596634097265552060609858772998628810100240149969
Q=7**93

def check(flag):
    if not flag: raise ArithmeticError("verification failed")

def digits(p):
    q=Q
    result=[]
    while p:
        t,r=divmod(q,p)
        result.append(t)
        q,p=p,r
    check(q==1 and result[-1]>=2)
    return result

def mat(w):
    a,b,c,d=1,0,0,1
    for z in w:
        a,b,c,d=z*a+b,a,z*c+d,c
    return a,b,c,d

def cutoff(w):
    a,b=1,0
    for k,h in enumerate(w,1):
        a,b=h*a+b,a
        if a*(a+b)>=Q:return k
    raise ArithmeticError("cutoff")

def test(prefix):
    a,b,c,d=mat(prefix)
    check(a<Q and abs(a*d-b*c)==1)
    lo=Q//(6*a+b)+1
    hi=(Q-1)//(a+b)
    lo+=(Q*pow(b,-1,a)-lo)%a
    hits=[]
    count=0
    for y in range(lo,hi+1,a):
        x=(Q-b*y)//a
        s,t=x,y
        count+=1
        while t and s<6*t:s,t=t,s%t
        if not t and s==1:
            p=c*x+d*y
            w=digits(p)
            check(gcd(p,Q)==1 and max(w)<=5 and w[:len(prefix)]==prefix)
            hits.append(p)
    return count,hits

if __name__=='__main__':
    w=digits(P)
    i=w.index(6)+1
    L,R=cutoff(w),len(w)+1-cutoff(w[::-1])
    check(max(w)==6 and w.count(6)==1 and L<=R<=i)
    print("P",P,"length",len(w),"six",i,"pivot",L,R)
    print("delta window_start window_end retained_prefix pairs unrestricted_suffix_hits")
    for delta in range(11):
        n=L-1-delta
        count,hits=test(w[:n])
        print(delta,L-delta,i+delta,n,count,len(hits),flush=True)
        if hits:print("numerators",hits)
