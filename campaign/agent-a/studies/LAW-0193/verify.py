"""Separate integer and rational verifier. No candidate imports. No floating arithmetic."""
from fractions import Fraction as F
from math import factorial,prod
import sys,csv
from functools import lru_cache
# Weight in u=s^2. Integral of u^(a/2+j) (1-u)^n is
# n! 2^(n+1) / [(2j+a+2)...(2j+a+2n+2) step 2].
# Enclose series terms with a common fixed decimal scale. The omitted
# positive tail starting after j=2n+80 is bounded by the last term.
@lru_cache(None)
def moment(n,a):
    L=2*n+80
    scale=10**36
    num=scale*factorial(n)*2**(n+1)
    den=prod(range(a+2,a+2*n+3,2))
    total=0
    for j in range(L+1):
        term=num//den
        total+=term
        # update separate numerator/denominator, no small-integer overflow
        num*=n
        den=(den//(2*j+a+2))*(2*j+a+2*n+4)*(j+1)
    assert 2*n<L+1
    return total,total+(L+1)+term+1
def log_lt(z,b):
    # exp lower Taylor polynomial at b
    assert b>0 and sum(F(b**i,factorial(i)) for i in range(100))>z
def guard(k,n,mean,old,q,B,c,r,p,status):
    assert all(0<v<10000 for v in (mean,old,q))
    cap={10:5,20:6,40:8,80:9}[k]
    log_lt(1+k*k,cap)
    log_lt(1+1000*k*k,F(B,2))
    m=F(1,k)
    y=n*cap*m**4
    d=moment(n,0)[0]
    assert F(mean,10000)>=F(moment(n,1)[1],d)+y
    assert F(q-mean,10000)>=(F(3612,1000) if '--tight' in sys.argv else 8)*m*m
    assert (F(old,10000)/(1+2*m*m))**4>=F(moment(n,4)[1],d)+y
    assert F(c,10000)>=4*n*m**4*B
    for z,x in [(r,q),(p,old)]:
        if z:
            assert c<10000 and 0<z<2000
            # gamma=2*m*z/1000. sinh(gamma/4) Taylor majorant with
            # ratio <= (gamma/4)^2/6 for every consecutive pair.
            a=F(z,2000)*m
            assert m*m*(1-F(x,10000)-F(1,1000))>(6*a/(6-a*a))**2
        else:assert 4*n*m**4*B>=1
    assert status==('no_bound' if not r else 'excluded' if r>=1501 else 'open')
    return r,p
path=sys.argv[1] if len(sys.argv)>1 else 'bounds.csv'
rows=list(csv.reader(open(path)))[1:]
assert [(int(a),int(b)) for a,b,*_ in rows]==[(k,2**j) for k in (10,20,40,80) for j in range(11)]
z=[guard(*map(int,r[:-1]),r[-1]) for r in rows]
print('certified rows',len(z),'positive',sum(r>0 for r,p in z),'above 1.500',sum(r>1500 for r,p in z),'fourth root',sum(p>1500 for r,p in z))
for k in (10,20,40,80):
    print('k',k,'clears 1.500',[int(n) for j,n,*a in rows if int(j)==k and a[-1]=='excluded'])
