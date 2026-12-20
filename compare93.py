"""Exhaustive position comparison, integer arithmetic only (Python 3.9+).
The numerator and the position of the 5 are NOT inputs. An earlier search
suggested this bridge. All continuations after the bridge are free.
"""
import sys
from math import gcd


Q = 7**93
WIDTH = 81
BRIDGE = '213532242232513532211145422211141133111131424323'


def require(condition):
    if not condition:
        raise ArithmeticError("inconsistent witness")


def matrix(word):
    a,b,c,d=1,0,0,1
    for h in word:
        a,b,c,d=h*a+b,a,h*c+d,c
    return a,b,c,d


def enumerate_tail(head):
    a,b,c,d=matrix(head)
    require(0<b<a<Q and abs(a*d-b*c)==1)
    lo=Q//(6*a+b)+1
    hi=(Q-1)//(a+b)
    first=lo+(Q*pow(b,-1,a)-lo)%a
    count=0
    found=[]
    # All pairs a*x+b*y=Q with y<x<6y. The prefix alone has a<Q.
    x=(Q-b*first)//a
    for y in range(first,hi+1,a):
        u,v=x,y
        count+=1
        while v and u<6*v:
            u,v=v,u%v
        if not v and u==1:
            p=c*x+d*y
            r,s=Q,p
            w=[]
            while s:
                digit,rem=divmod(r,s)
                w.append(digit)
                r,s=s,rem
            require(r==1 and gcd(p,Q)==1 and w[:len(head)]==head)
            require(matrix(w)[::2]==(Q,p) and max(w)<=5 and w[-1]>=2)
            found.append((p,len(w),w[-1]))
        x-=b
    return count,found



def test(bridge):
    for digit in (1,2,3,4,5):
        total=hits=0
        spots=range(1,WIDTH+1) if digit!=1 else (0,)
        for spot in spots:
            block=[1]*WIDTH
            if spot:block[spot-1]=digit
            count,found=enumerate_tail([2,5]+block+list(map(int,bridge)))
            total+=count
            hits+=len(found)
            for p,m,end in found:
                print("digit",digit,"spot",spot,"p",p,"length",m,"last",end)
        print("bridge",len(bridge),"digit",digit,"patterns",len(spots),"pairs",total,"hits",hits,flush=True)

if __name__=="__main__":
    test(BRIDGE)
    if "--full" in sys.argv:
        test(BRIDGE[:-2])
