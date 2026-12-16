from flint import arb as A,ctx
from scipy.stats import f,norm
from scipy.integrate import quad
from math import sqrt,log,exp
ctx.prec=224
def out(*a):return ' '.join('%.10g'%float(x) for x in a)
s=A('13.2910390806844')
w=A('8.6179417323')
def five(q):
    total=A(0)
    for y,n,d in [(1,64,0),(2,0,64),(4,84,0),(8,0,11),(16,2,0)]:
        r=q/(2*y+q)
        i=r.sqrt().atanh()/r.sqrt()
        for p in [2,4,6]:
            i=(i-A(1)/(p-1))/r
            if p==4:total+=5*d*i/(2*y+q)
            if p==6:total+=(n-2*d)*i/(2*y+q)
    return 2*total/(80*A(2).log())
print('q atom_s4 atom_s50 continuum_s4 continuum_s50')
for x in ['.1','1','10','100']:
    q=A(x)
    z=[]
    for v in (w/(s+q),five(q)):
        for h in (4,50):
            u=w/(100*(q+h))
            z.append(u/(v+u))
    assert all(0<d<1 and d.rad()<A('1e-35') for d in z)
    print(x,out(*z))
# Unit residues for B, gravity ratio one, q=1, s=1,4
print('pointwise rank one, raw O integrated coherence',out((A(1)/2+4*A(1)/5)**2/((A(1)/2+16*A(1)/5)*(A(1)/2+A(1)/5))))
alpha=norm.sf(3)
r0=.8
def lam(r):return (1-r)/(1+r)
def power(n,r):
    # log ratio of two independent χ². Same test as an F statistic.
    return f.sf(f.isf(alpha,n,n)*lam(r0)/lam(r),n,n)
for delta in [.01,.001]:
    r=.8*sqrt(1-delta)
    n=10
    while power(n,r)<.90:n*=2
    low=n//2
    while low+1<n:
        m=(low+n)//2
        if power(m,r)<.9:low=m
        else:n=m
    assert power(n-1,r)<.9<=power(n,r)
    # scale-invariant F likelihood at its median under alternative
    T=lam(r)
    def bf(d):
        t=T/lam(.8*sqrt(1-d))
        return -n*log(1+(t-1)**2/(4*t))/2
    # integrate the sharp part on standardized domain
    scale=1/sqrt(n)
    integ=quad(lambda t:exp(bf(t*scale)),0,100,epsabs=1e-12)[0]*scale
    print('delta, N per pair, power, z-scale info per draw for delta, BF point, uniform deficit BF',delta,n,
          out(power(n,r),(.4/sqrt(1-delta)/(1-r*r))**2,exp(-bf(0)),integ*exp(-bf(0))))
    assert n>10000 and exp(bf(100*scale))<1e-30
    # Distribution-free-of-scale rigorous concentration under iid Gaussian draws
    a=lam(r)/lam(r0)
    z=sqrt(a)
    print('Chernoff sufficient trials for both tails',int(2*log(1/alpha)/log((1+z)**2/(4*z)))+1)
