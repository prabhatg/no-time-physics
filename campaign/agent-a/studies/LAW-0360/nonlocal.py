"""Conditional scale conversions and BD single-mark variance. No fitted data."""
from flint import arb as R,ctx
from math import factorial,comb
ctx.prec=192
hc=R('6.62607015e-34')*299792458/(R('1.602176634e-19')*10**12*2*R.pi())
lp=R('1.616255e-35')
for tev in ('4.7','4.2','4.9'):
    L=hc/R(tev)
    print('TeV, length in m, standard Planck units',tev,L.str(10),(L/lp).str(10))
    if tev=='4.7':
        assert R('4.198e-20')<L<R('4.199e-20')
        assert R('2.597e15')<L/lp<R('2.599e15')
        print('varying lp by one standard uncertainty',(L/R('1.616255e-35 +/- 1.8e-40')).str(9))
c=[1,-9,16,-8]
def powi(x,n):return x**n if n else R(1)
def H(x,r=0):
    return sum(c[k]*powi(x,k-r)/factorial(k-r) for k in range(r,4))
def stats(x,e):
    mu=(-x).exp()*H(x)
    u=x*e
    raw=(u-2*x).exp()*sum(powi(u,r)/factorial(r)*H(x-u,r)**2 for r in range(4))
    return mu,raw-mu**2
x=R(1)
for ratio in [1,2,10,100,1000]:
    e=1/R(ratio)**4
    mu,var=stats(x,e)
    assert var>0
    print('Lk/ell mean var relvar',ratio,mu.str(10),var.str(10),(var/mu**2).str(10))
    if ratio<=2:
        # Interior Poisson count. Truncated directly after 199.
        lam=x/e
        p=(-lam).exp()
        E=R(0);Q=R(0)
        for n in range(200):
            f=sum(c[j]*comb(n,j)*powi(e,j)*powi(1-e,n-j) for j in range(min(n,3)+1))
            E+=p*f;Q+=p*f*f;p*=lam/(n+1)
        assert 256*p/(1-lam/201)<R('1e-45')
        assert abs(E-mu)<R('1e-45') and abs(Q-mu**2-var)<R('1e-45')
lo,hi=R(0),R(1)
for i in range(100):
    eps=(hi+lo)/2
    m,v=stats(x,eps)
    if v/m**2<R('1e-6'):lo=eps
    else:
        assert v/m**2>R('1e-6')
        hi=eps
bound=lo.union(hi).sqrt().sqrt()
assert R('.01754')<bound<R('.01755')
print('hypothetical relative RMS <=.001 gives ell/Lk <=',bound.str(12))
