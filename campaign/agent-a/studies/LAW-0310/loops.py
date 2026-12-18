"""Exact geometric test and interval evaluation of count-dependent observables."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as F
from math import factorial
from flint import arb as A,ctx
ctx.prec=150
def paths(v):
    high=[];low=[];n=len(v)
    for i,y in enumerate(v):
        if not high or y>v[high[-1]]:high.append(i)
        while low and v[low[-1]]>y:low.pop()
        low.append(i)
    return high,low
def marked(v,seq):
    y=0;seen=[]
    for i in seq+[len(v)]:
        t=v[i] if i<len(v) else len(v)+1
        assert not any(y<a<t for a in v[last+1:i] ) if y else not any(a<t for a in v[:i])
        seen.extend(j for j in range(i) if y<v[j]<=t)
        last=i;y=t
    return sorted(seen)
if __name__=="__main__":
    a=[1]
    for n in range(9):
        counts=Counter()
        for v in permutations(range(1,n+1)):
            high,low=paths(v)
            assert marked(v,high)==[]
            assert marked(v,low)==[j for j in range(n) if j not in low]
            counts[len(low)]+=1
        assert list(map(lambda j:counts[j],range(n+1)))==a
        for q in [F(0),F(1,3),F(3,4),F(1)]:
            z=F(1)
            for j in range(1,n+1):z*=q+(1-q)/j
            assert z==sum(q**(n-k)*v for k,v in counts.items())/factorial(n)
        print('permutations n total record distribution',n,sum(counts.values()),a)
        a=[(n*a[k] if k<=n else 0)+(a[k-1] if k else 0) for k in range(n+2)]
    # Exact-count formula integrated over N. Exponential tail bounded by geometric ratios.
    def average(mu,q):
        p=(-A(mu)).exp()
        z=A(1);e=ey=e2=A(0)
        for n in range(2*mu+150):
            e+=z*p;ey+=n*z*p;e2+=n*n*z*p
            p=p*mu/(n+1)
            z*=q+(1-q)/(n+1)
        assert 0<q<1
        # p is first omitted probability, subsequent ratios <=1/2.
        assert p*(2*mu+152)**2*8<A('1e-22')
        err=A(0,'1e-22')
        return e+err,ey-mu*e+err,e2+err
    for mu in [4,16,64,256,1024,4096]:
        p=A(1)/mu
        for label,q in [('3',1-p),('8',1-A(9)/4*p+A(9)/8*p*p),('6A',1-5*p/6)]:
            e,c,_=average(mu,q)
            lam=mu*(1-q)
            ideal=(-lam).exp()
            assert e>ideal
            bound=(1-q)*(1+A(mu).log())
            assert e-ideal<bound
            print('count rep, tension, ideal, envelope, bias, covariance',mu,label,*[x.str(11) for x in (lam,ideal,e,e-ideal,c)])
    # Conditional on count, matched 3 and 8, mismatched 6.
    for n in [4,16,64,256]:
        q=F(n-1,n);a=1-F(5,6*n)
        print('fixed-count A B difference',n,float(a**n-q**n))
    # Clock/ruler split in a uniform 1+1 diamond. Two diamonds simultaneous spatial separation d.
    for eta in [F(1),F(1,2),F(1,4)]:
        print('thinning',eta,'clock',float(eta)**.5,'d/T',1-(eta*F(9,16)/eta)**.5,
              'tag count covariance',(-A(eta.numerator)/eta.denominator/A(1).exp()).str(9))
