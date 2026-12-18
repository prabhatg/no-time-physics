"""Gauge inverse on a physical transverse mode. Sum coefficients by cyclic distance."""
from itertools import product,combinations
from collections import Counter
from functools import lru_cache
from flint import arb as A,ctx
ctx.prec=192
roots=[tuple(a*(t==i)+b*(t==j) for t in range(4))
       for i,j in combinations(range(4),2) for a,b in product([-1,1],repeat=2)]
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def edge(r):return next(i for i in range(3) if r[i])
zero=(0,0,0,0)
steps={0:Counter({zero:1})}
for n in range(1,6):
    h=Counter()
    for x,m in steps[n-1].items():
        for r in roots:h[add(x,r)]+=m
    steps[n]=h
@lru_cache(None)
def terms(n):
    h=Counter()
    for r in roots:
        if not r[3]:continue
        i=edge(r)
        h[i,i,0,0]+=steps[n-1][neg(r)]
        for s in roots:
            if not s[3]:continue
            j=edge(s)
            for l in range(n-1):
                for x,m in steps[l].items():
                    y=add(add(r,s),x)
                    c=steps[n-l-2][neg(y)]
                    if c:
                        t,u,v,_=add(y,x)
                        h[i,j,abs(t),abs(u+v)]+=r[3]*s[3]*m*c
    return [(i,j,t,w,c) for (i,j,t,w),c in h.items() if c]
def out(*vs):print(*(v.str(13) if isinstance(v,A) else v for v in vs))
kap=A(1)/10**6
ans=[]
for den in (3,2):
    k=A.pi()/den
    b=(k/2).cos()**2
    z=((2-b)/b).sqrt()
    E=2*z.acosh()
    a=[v/(2+v*v) for v in [z,b.sqrt(),b.sqrt()]]
    # beta=1 bare action, H0 = 8K, differentiation at fixed polarization
    der=8*(E/2).sinh()*(z*a[0]**2-a[0])
    out('k E H0 derivative',k,E,der)
    coeff=[]
    for n in range(2,7):
        p=sum((c*a[i]*a[j]*(E*t/2).cosh()*(k*w/2).cos() for i,j,t,w,c in terms(n)),A(0))
        if n<=3:assert p.contains(0)
        if n==4:assert not p.contains(0)
        out('length',n,'projected Hessian',p)
        coeff.append(p)
    v=24*kap*(E/2).exp()
    assert v<1
    # |J+J-| <= n^2 exp(n E/2), N_closed <= 24^(n-1)
    tail=v**7*(7-6*v)/(24*(1-v)**2)
    shift=-2*E*(sum(c*kap**n for n,c in enumerate(coeff,2))+A(0,tail))/der
    scaled=shift/(kap**4*(2*k*k)**3)
    assert not shift.contains(0)
    out('tail, delta E²/e², delta E²/(e² kappa^4 P^6)',tail,shift,scaled)
    ans.append(scaled)
assert not (ans[0]-ans[1]).contains(0)
out('held-out minus first',ans[1]-ans[0])
