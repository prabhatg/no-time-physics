"""Frozen benchmarks. Numbers in SI. No empirical detector records."""
from flint import arb as R,ctx
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
ctx.prec=320
print('plan',sha256(Path(__file__).with_name('sourceplan.md').read_bytes()).hexdigest())
def show(tag,*xs):
    print(tag,*(x.str(13) if isinstance(x,R) else x for x in xs))
G=R('6.67430e-11')
c=R(299792458)
h=R('6.62607015e-34')
hb=h/(2*R.pi())
m=R('90.7e-6')
mr=R('86.9091805310')*R('1.66053906892e-27')
T=R('.1')
a,b=R('.15'),R('.30')
M=R(60)
eps=R(1000)/c**2
d=R('1e-6')
q=R('.29')
alpha=2*d*d*q*q
L=[R('.9'),R('1.2')]
r0=R('.05')
def sh(t):
    return t.sinh()/t if not t.contains(0) else R(1)
def ball(t):
    return 3*(t*t.cosh()-t.sinh())/t**3 if not t.contains(0) else R(1)
def shell(x,k,z):
    return ((-k*(x-z)).exp()-(-k*(x+z)).exp())/(2*k*x*z) if k else 1/x
def force(x,k):
    return (-k*x).exp()*(1+k*x)/x**2
def grad(x,f):
    e=R('1e-15')
    return (f(x-e)-f(x+e))/(2*e)
show('1kJ moved kg',eps)
for x in L:
    y=G*eps*(1/a-1/b)/c**2
    show('R, Newton y, Rb phase',x,y,y*mr*c*c*T/hb)
    for k in (0,2):
        for qa in (q,R(1)):
            def pot(v):
                return q*shell(v,k,b)-qa*shell(v,k,a)
            amp=q*sh(k*b)-qa*sh(k*a)
            assert pot(x).overlaps(amp*(-k*x).exp()/x)
            ds=amp*force(x,k)
            if ds.contains(0):assert grad(x,pot).contains(0)
            else:assert abs(grad(x,pot)/ds-1)<R('1e-20')
            fa=G*m*eps*2*d*d*q*ds
            show('k qa alpha_shape force_N',k,qa,2*d*d*q*amp,fa)
# Octahedron, receiver along [100], [110], [111].
w=[F(2,7),F(16,35),F(9,35)]
assert sum(w)==1
# Angular average of the projections of all six vertices onto the observation axis.
for n in range(1,5):
    z=sum(p*F(j,3)*F(1,j)**n for j,p in enumerate(w,1))
    print('moment',2*n,z,'sphere',F(1,2*n+1))
    assert (z==F(1,2*n+1))==(n<4)
def grid(j,r,x,k):
    pot=f=R(0)
    for i in range(6):
        co=R((-1)**i)/R(j).sqrt() if i<2*j else R(0)
        D=(x*x+r*r-2*x*r*co).sqrt()
        pot+=(-k*D).exp()/D/6
        f+=force(D,k)*(x-r*co)/D/6
    return pot*ball(k*r0), f*ball(k*r0)
def delta(j,x,k):
    v,f=grid(j,b,x,k)
    u,g=grid(j,a,x,k)
    return v-u,f-g
def mix(x,k):
    return sum(R(p.numerator)/p.denominator*delta(j,x,k)[1] for j,p in enumerate(w,1))
vref=delta(3,L[0],0)[0]
B=1/a-1/b+vref
phi=G*M*B*mr*T/hb
show('mechanical y, phase, equiv Earth height, 1% differential trap Hz',G*M*B/c**2,phi,G*M*B/R('9.81'),phi/(2*R.pi()*T*100))
show('one 87Rb arm reciprocal energy work, one optical gap 430THz work J',phi*hb/T,G*M*B*h*R('4.30e14')/c**2)
show('self binding work J six spheres',G*(M/6)**2*(12/R(2).sqrt()+R(3)/2)*(1/a-1/b))
for x in L:
    show('R',x)
    for j in range(1,4):
        u,v=delta(j,x,0)
        fi=G*M*m*v
        fp=phi*hb*m*v/(mr*T*B)
        assert fp.overlaps(fi)
        assert abs(grad(x,lambda t:delta(j,t,0)[0])/v-1)<R('1e-8')
        show('orientation Newton force and predicted N',j,fi,fp)
    f=mix(x,0)*G*M*m
    fy=mix(x,2)*G*M*m*alpha
    ideal=(sh(2*b)-sh(2*a))*force(x,2)*G*M*m*alpha
    show('mean Newton, scalar, continuous shell scalar (point/ball), fraction Newton',f,fy,ideal,ideal*ball(2*r0),f/(G*M*m/x**2))
    show('1pct radial error in axis response m',abs(delta(1,x,0)[1]/grad(x,lambda t:delta(1,t,0)[1]))/100)
    show('axis weight shift to body to spoof scalar',fy/(G*M*m*(delta(3,x,0)[1]-delta(1,x,0)[1])))
    show('scalar y added with q=.29',G*M*alpha*(ball(2*r0)*((-2*a).exp()/a-(-2*b).exp()/b)+delta(3,x,2)[0])/c**2)
show('Rb phase from 1kJ compared to mass analogue',eps/M)
show('support mass 1mm displacement for 1 pct center potential kg',B*M/R(100)/(1/a-1/(a+R('.001'))))
# Exploratory short-arm lattice sensitivity, after the main design.
cs=R('132.90545196')*R('1.66053906892e-27')
dz=R('35e-6')
off=R('.060')
z=R('.380')
def short(u,r,k,dx):
    v=R(0)
    for i in range(6):
        P=[dx,R(0),u]
        P[i//2]+=(-1)**i*r
        dist=sum(t*t for t in P).sqrt()
        v+=(-k*dist).exp()/dist/6
    return ball(k*r0)*v
def small(u,k,dx):
    def W(l):return short(l,b,k,dx)-short(l,a,k,dx)
    return (W(u-dz/2)-W(u+dz/2))/dz
s=small(z,0,off)
sy=small(z,2,off)
acc=G*M*s
psi=acc*cs*T*dz/hb
show('Cs raw acceleration phase relative shape Y/N',acc,psi,sy/s)
fr=R('.5')*(-T*dz*6/R('120e-6')).exp()
show('contrast and ideal atoms for 5 noise units (two arms source contrast)',fr,(R(10)/fr/psi)**2)
show('1 pct source link geometry z, transverse shift m',abs(s/grad(z,lambda l:small(l,0,off)))/100,abs(s/grad(off,lambda dx:small(z,0,dx)))/100)
for x in L:
    n=delta(1,x,0)[1]
    pred=psi*hb*m*n/(cs*T*dz*s)
    assert pred.overlaps(G*M*m*n)
    show('axis from Cs, unabsorbed scalar residual N',pred,G*M*m*alpha*(delta(1,x,2)[1]-n*sy/s))
show('space clearance m',off-r0)
