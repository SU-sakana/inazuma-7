"""Finite, exact template comparison at n = 95, 97 and 99. Python 3.9+.
An initial search supplied the fixed continuation. No test of all possible
continuations before the fixed portion is claimed. All tails AFTER it are free.
"""
from math import isqrt
from itertools import combinations
from verify100 import verify
# Digits from position 82 onward of a previously found solution at 95.
SAMPLE = "131131131123221524111111222311212332112153112125212111334113241112121213131121111131321124131111112543511322121322512214221411124111312251222411521331155141111331215133512131115112"

def matrix(w):
    a,b,c,d=1,0,0,1
    for t in w:
        a,b,c,d=t*a+b,a,t*c+d,c
    return a,b,c,d

def mul(u,v):
    a,b,c,d=u
    x,y,z,t=v
    return a*x+b*z,a*y+b*t,c*x+d*z,c*y+d*t

ones=[matrix([1]*i) for i in range(131)]
start=matrix([2,5])
front=[[mul(mul(start,ones[i]),matrix([t])) for i in range(130)] for t in range(6)]
two=matrix([2])

def run(n):
    Q=7**n
    cap=isqrt(Q//512)
    stats={k:[0,0,0] for k in [2,3,4,5,52]}
    def test(key,w,tag):
        a,b,c,d=w
        lo=Q//(6*a+b)+1
        hi=(Q-1)//(a+b)
        first=lo+((b*c-a*d)*c*Q-lo)%a
        stat=stats[key]
        stat[0]+=1
        for y in range(first,hi+1,a):
            stat[1]+=1
            x=(Q-b*y)//a
            i,j=x,y
            while j and i<6*j:
                i,j=j,i%j
            if not j and i==1:
                p=c*x+d*y
                w=verify(n,p)
                width,pos,sec=tag
                block=[1]*width
                block[pos-1]=key if key<6 else 5
                if sec:block[sec-1]=2
                if w[:len(bridge)+width+2]!=[2,5]+block+bridge:
                    raise ArithmeticError('incorrect prefix')
                print("WIN",n,"width/first/second",tag,"type",key,"P",p,"length",len(w),flush=True)
                stat[2]+=1
    for m in range(5,131):
        a,b,_,_=mul(start,ones[m])
        bridge=[]
        for z in map(int,SAMPLE):
            if a>=cap:break
            bridge.append(z)
            a,b=z*a+b,a
        if a<cap:raise ArithmeticError('need longer bridge')
        suffix=matrix(bridge)
        end=[mul(ones[i],suffix) for i in range(m)]
        for i in range(m):
            for t in range(2,6):
                test(t,mul(front[t][i],end[m-1-i]),(m,i+1,0))
        right=[mul(two,e) for e in end]
        for i,j in combinations(range(m),2):
            test(52,mul(mul(front[5][i],ones[j-i-1]),right[m-j-1]),(m,i+1,j+1))
    print(n,"type, [patterns, exact pairs, solutions]",stats,flush=True)
    return stats

if __name__=="__main__":
    for n in (95,97,99):
        run(n)
