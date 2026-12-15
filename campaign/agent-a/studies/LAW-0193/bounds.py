"""Candidate radii from positive beta sums. Results are checked by an independent implementation."""
import sys
tight="--tight" in sys.argv
from fractions import Fraction as F
from math import factorial,prod,ceil,sqrt
from functools import lru_cache
def lncap(z):
    n=0
    while sum(F(n**j,factorial(j)) for j in range(80))<=z:n+=1
    return n
def moments(n,a):
    v=prod(F(2*j,2*j+a) for j in range(1,n+1))*F(2,2*n+2+a)
    y=v
    for j in range(1,2*n+41):
        v*=F(n*(2*j+a),j*(2*j+2*n+a+2))
        y+=v
    return y,y+v
@lru_cache(None)
def radial(n):
    d=moments(n,0)[0]
    return [moments(n,a)[1]/d for a in (1,4)]
print("k,N,mean10000,oldq10000,q10000,row,c10000,r1000,oldr1000,gate")
for k in (10,20,40,80):
    L=lncap(1+k*k)
    B=2*lncap(1+1000*k*k)
    for n in (1,2,4,8,16,32,64,128,256,512,1024):
        x,y=radial(n)
        shift=F(n*L,k**4)
        mean=ceil((x+shift)*10000)
        q=mean+ceil(F(36120 if tight else 80000,k*k))
        old=ceil(10000*float(y+shift)**.25*(1+2/k**2))+1
        c=F(4*n*B,k**4)
        def threshold(q):
            if c>=1 or q>=9990:return 0
            t=int(2000*sqrt(.999-q/10000))
            while t:
                a=F(t,2000)
                if (a/(1-a*a/(6*k*k)))**2<F(999,1000)-F(q,10000):return t
                t-=1
            return 0
        r=threshold(q)
        print(k,n,mean,old,q,B,ceil(c*10000),r,threshold(old),('excluded' if r>=1501 else 'open' if r else 'no_bound'),sep=',')
