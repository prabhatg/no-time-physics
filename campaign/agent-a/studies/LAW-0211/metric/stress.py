from core import *
from flint import arb as A,ctx
ctx.prec=192
def arb(r):return A(r.numerator)/r.denominator
a=F(1,8)
plus=radial(a,1);minus=radial(a,-1)
assert plus[:2]==minus[:2]
I=plus[1]
f=1+a*(1-x*x)/2
p=poly(x*x*f*(1-x*x)**2)
c=moment(p,1)/moment(p)
rho=poly(4*x*x*f*(1-x*x)**2*(x*x-c))
assert moment(rho)==0 and moment(rho,1)>0
P=[[v-w for v,w in zip(l,r)] for l,r in zip(plus[2:5],minus[2:5])]
terms=[]
N=31
for j in range(N):
    t,u,w=[moment(b,j) for b in P]
    w+=plus[5]-minus[5];d=2*j+1
    assert 2*t/(d+2)-(t+u)/d-w/(d*(d+2))==0
    rel=-(t+3*u)/(2*d)-w/(2*d*d)
    b=moment(rho,j-1) if j else F(0)
    assert rel==-2*j*j*b/d
    terms.append((rel-3*j*b,16*j*b))
assert terms[0]==terms[1]==(0,0)
assert -terms[2][0]/terms[2][1]==F(19,80)
def compute(q):
    z=F(q,2)
    def entry(k):
        v=sum((-1)**j*z**(2*j)*pair[k]/factorial(2*j) for j,pair in enumerate(terms))
        # Both coefficient magnitudes <= 16j sum|rho|. Tail ratio < 1/2.
        err=32*N*sum(map(abs,rho))*z**(2*N)/factorial(2*N)
        assert err<F(1,10**40)
        return arb(v/(a*a*I))+A(-1).union(1)*arb(err/(a*a*I))
    return entry(0),entry(1)
waves={q:compute(q) for q in [0,2,4,6,8]}
print('zero base slope',*waves[0]);assert waves[0]==(0,0)
fits={q:-v/b for q,(v,b) in waves.items() if q}
def pr(k,*vs):print(k,*[v.str(12) for v in vs])
for q,fitted in fits.items():
    v,b=waves[q]
    assert b>0
    pr('qR '+str(q)+' base slope zeroXi intervalLo intervalHi',v,b,fitted,fitted-A('.01')/b,fitted+A('.01')/b)
for nm,y in [('minimal',A(0)),('conformal',A(1)/6),('partner',A(1)/4),
             ('quartic',A(19)/80),('fit4',fits[4])]:
    vals=[u+b*y for u,b in waves.values()]
    for z in vals:assert abs(z)<A('.01') or abs(z)>A('.01')
    pr(nm,*vals)
    print('above gate',*[int(abs(z)>A('.01')) for z in vals])
assert all(not fits[q].overlaps(fits[4]) for q in (2,6,8))
t=(fits[6]-fits[4])/20
pr('slope in (qR)^2, intercept',t,fits[4]-16*t)
pr('fit 4 and 6',*[v+b*(fits[4]+t*(q*q-16)) for q,(v,b) in waves.items()])
l=max(fits[q]-A('.01')/waves[q][1] for q in fits)
r=min(fits[q]+A('.01')/waves[q][1] for q in fits)
pr('common xi gate lo hi',l,r)
x0=A('.0019');y0=A('.0038');g=fits[4]
pr('eta if force strength equals fit4',2*g*(x0-y0)/(2+g*(x0+y0)))
