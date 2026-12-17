from score import A,B0,XX,S,D,weights,tick
from math import factorial
from fractions import Fraction as F

def test(L,add):
    Y,T,W,det,_,_=weights(L)
    fields=[(x+t,s,d,l) for t,l in zip(T,W) for x,s,d in zip(XX,S,D)]
    if add:
        fields.extend((t,2,1,l) for t,l in zip(T,W) if t!=0)
    nmax=40
    coef=[None,sum((s+3*d)*l*(x.log()+1)/30 for x,s,d,l in fields)]
    tail=A(0)
    for n in range(2,nmax+2):
        r=A(str(F(factorial(n)**2,factorial(2*n+1)*n*(n-1)*(2*n+3))))
        terms=[l*(s+(2*n+1)*d)*r/x**(n-1) for x,s,d,l in fields]
        if n<=nmax:
            coef.append((-1)**n*sum(terms))
        else:
            tail=sum(abs(t) for t in terms)/2**n
    def kernel(Q):
        assert Q>0 and Q<=A(1)/2
        val=coef[-1]
        for c in coef[-2:0:-1]:
            val=c+Q*val
        if add:
            val+=Q.log()/6-A(5)/18
        return B0+Q*val+A(0,tail)
    # Bounded integer bisection. Return adjacent lower and upper ticks of k.
    def first(p):
        a,b=0,5*10**11
        def examine(i):return kernel((A(i)/10**12)**2)-p*B0/100
        assert examine(b)<0
        while b-a>1:
            m=(a+b)//2
            t=examine(m)
            assert t>0 or t<0
            if t>0:a=m
            else:b=m
        assert examine(a)>0 and examine(b)<0
        return a
    k=first(99)
    z=first(0)
    q=A(1)/16
    p=kernel(4*q)-4*kernel(q)+3*B0
    print(L,add,k,z,tick(kernel(q)/B0),tick(kernel(4*q)/B0),tick(p/B0),sep=',')
print('Lambda,neutral,k_1pct,k_zero,A(.25)/A0,A(.5)/A0,p(.25)')
for L in [4,8,16,64,128]:
    for add in (0,1):test(L,add)
