from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import comb
import z3
from flint import arb as A,ctx
ctx.prec=192

def split(k,c):
    return ((1+c)**(k+1)+(1-c)**(k+1))/2
def pauli(W):
    a=b=c=0
    for u,v in W:
        a,b,c=(a+u)%3,(b+v)%3,(c+b*u)%3
    return a,b,c
def check():
    for k in range(5):
        sums=Counter()
        for W in product(list(product(range(3),repeat=2)),repeat=k):
            x,y,z=pauli(W)
            for mask in product([0,1],repeat=k):
                a,b,c=pauli([j for j,u in zip(W,mask) if u])
                d,e,f=pauli([j for j,u in zip(W,mask) if not u])
                if a==b==0 and (d,e)==(x,y):
                    sums[mask,(z-c-f)%3]+=1
        tot=F(0)
        for mask in product([0,1],repeat=k):
            h=(0,)+mask+(0,)
            switches=sum(a!=b for a,b in zip(h,h[1:]))
            assert sums[mask,1]==sums[mask,2]
            score=F(sums[mask,0]-sums[mask,1],9**k)
            assert score==F(1,3)**switches
            tot+=score
        assert tot==split(k,F(1,3))
        print('splits, order-27, center',k,tot,2**k)
    for n in range(1,65):
        ratio=sum(comb(n,k)*split(k,F(1,3)) for k in range(n+1))/2**n
        assert ratio==F(2,3)*F(7,6)**n+F(1,3)*F(5,6)**n
        if n in [1,2,4,8,16,32,64]:
            print('diamonds, relative second moment',n,round(float(ratio),8),round(float(F(3,2)**n),8))
    print('clock-shift Wilson fourth',sum((9 if a==b==0 else 0)**2 for a,b in product(range(3),repeat=2))//9)
    assert sum((9 if a==b==0 else 0)**2 for a,b in product(range(3),repeat=2))==81
    N=4096
    err=2*(-2*N*(A(7)/162)**2).exp()
    print('N, upper Hoeffding error',N,err.str(12))
    assert err<A('1e-6')
    # 2x1 and 3x1 rectangle probes at .5 plaquette trace.
    a,p=z3.Reals("a p")
    s=z3.Solver()
    s.add(a==z3.Q(1,2),p>=0,p<=1,p**4==a,p**6==a*a)
    assert s.check()==z3.unsat
    print('matching one-face perimeter and two-face area',s.check())
    for x,y in [(1,1),(1,2),(1,3),(2,2),(2,3)]:
        print('rectangle area perimeter',x,y,F(1,2)**(x*y),(A(1)/2)**(A(x+y)/2))
if __name__=='__main__':check()
