"""Full noncentral one-vector transfer. Arb, energies in natural log units."""
from flint import arb as A,ctx
ctx.prec=175
from spectrum import C,star,labels,reps,zero,fusion,show
from functools import lru_cache
a=4*A(3).log()
X=labels(3)
def smaller(x,y):
    # Interval minimum, including ties
    return (x+y-abs(x-y))/2
def minimum(xs):
    y=next(xs)
    for x in xs:y=smaller(x,y)
    return y
@lru_cache(None)
def level(x,y,t):
    return min(sum(r) for z in fusion(x,star(y)) for r in fusion(z,t))
def check(k,sig):
    m=[-(k.bessel_i(l+2)/k.bessel_i(2)).log() for l in range(15)]
    assert m[1]<m[2]<2*m[1]+a+sig
    assert all(m[i]<m[i+1] for i in range(14))
    assert k/4<=1
    def slope(t):return a*C(t)/4+sig*int((t[0]-t[1])%3!=0)
    g=a+sig
    show('k sigma M1 M2 M2-2M1 maxError',k,sig,m[1],m[2],m[2]-2*m[1],48*k)
    def dp(W,ext):
        v={zero:A(0)}
        for j in range(W+1):
            t=ext.get(j,zero)
            v={y:slope(y)+minimum((cost+m[level(x,y,t)] for x,cost in v.items())) for y in (X if j<W else [zero])}
        return v[zero]
    for name,t in reps.items():
        S=slope(t);M=m[sum(t)]
        single=dp(24,{2:t})
        assert (single-M).contains(0) and single.rad()<A('1e-22')
        show('rep short ratio mass full-crossing',name,S/g,M,max(2*M/S,(2*M-2*m[1])/g))
        for R in range(1,21):
            E=dp(R+4,{2:t,2+R:star(t)})
            pred=min(R*S,R*g+2*m[1],2*M)
            assert (E-pred).contains(0) and E.rad()<A('1e-22')
            show('rep R E error',name,R,E,2*(R+4)*k)
for k in [A(6)/3**12,A(4)]:
    for sig in [-(A(17)/20).log(),A(0)]:check(k,sig)
