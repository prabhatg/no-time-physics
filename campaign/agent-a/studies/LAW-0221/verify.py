from rows import P,rows,B
from flint import arb as A,ctx
from math import factorial as fac
import z3
ctx.prec=280
pi=A.pi()
def show(*xs):
    print(*[x.str(13) if isinstance(x,A) else x for x in xs])
def reject(label,*assumptions):
    s=z3.Solver()
    s.add(*assumptions)
    v=s.check()
    print(label,v)
    assert v==z3.unsat
base=60*A.const_catalan()/(pi**3*A(4).zeta())
C0=3/(2*pi*A.const_catalan())
c=C0*196/135
w=1/(2*pi*c)
raw=c*A(2).zeta()/A(3).zeta()
assert 1<base<2 and raw<2
show('density hard, total, saturated, w, raw',base,base*A(3).zeta(),c,w,raw)
# First null contribution alone. Delay cap one. Uniform over the source Palm law.
for al in ['2.125','2.5','3','3.5','4']:
    d=A(al)
    diag=w*A(d/2).zeta()/(2*d.zeta())
    show('alpha, direct diagonal power at depth 1',al,diag)
# Cost of the bounded-time matched-mode test. Use the common p,e bounds of LAW-0220.
def bounds(T,b):
    T=A(T)
    a=A(b)**2/12
    C=max((1+a*T*T)/(8*pi),a*(1+a*T**4/4)/(2*pi))
    # truncate by the number of timelike arrivals
    X=C*8*pi*T**4
    j=0
    while True:
        j+=1
        q=X/((4*j+1)*(4*j+2)*(4*j+3)*(4*j+4))
        if q<1:
            tail=(1+T**2/2)*X**j/fac(4*j)/(1-q)
            if tail<A('1e-5'):break
        assert j<3000
    degree=1+32*T*T
    H=2+degree*w*T*T*A('1.5').zeta()/A(3).zeta()
    K=1+8*pi*T*T*(raw+2*A(4).zeta()*A(2).zeta()*8*T*T*196/135)
    D=8*pi*T**4*K*C**2/base
    second=2*H*sum((2*D)**i*fac(i+1)**3/fac(4*i) for i in range(j))
    # Two readings, each error 1e-4. Independent preparations, no independence across readings.
    shots=(40*second*A(10)**8).log()/A(10).log()
    power=int(float(shots))+1
    assert shots<power
    show('T b layers (first omitted regular depth) tail, K, H, log10 shots, sufficient power',T,b,j,tail,K,H,shots,power)
for b in [0,1,40,240]:bounds(5,b)
# Hitting probability lower bound for the incoming-shell actual-site assay at a layer-one launch
# with all strictly timelike destinations in layer two. Unit time per increment.
def mass(s):
    if s==0:return A(1)/2
    v=(1-s).sqrt()
    return (v-s*((1+v)/s.sqrt()).log())/2
for h in map(A,['1e-6','1e-4','.01']):
    n=1024
    f=[mass(h*j/n) for j in range(n+1)]
    R=(2*sum(f[1:])/n).union(2*sum(f[:-1])/n)
    eps=h*(3-h.log())
    p=base*pi*h/8
    show('h, single deficit ends, symmetric deficit ends',h,(1-R).lower(),(1-R).upper(),(1-R**2).lower(),(1-R**2).upper())
    show('single/symmetric Lipschitz bounds, relative variance floor',eps,2*eps,1/p-1)
    if h<A('.001'): assert 2*eps<A('.01') and R**2>A('.99')
    else:assert R<A('.99')
# Support and noncommuting order of local operations.
u,v,h,r,s=z3.Reals('u v h r s')
reject('no small two-null turn on one layer',u>=1,u<=2,v>=1,v<=2,r>=1,s>0,s<z3.Q(1,2),s*u*v>=2*r)
reject('physical shell successor',u>0,h>0,s>=0,s<=h,r>=0,r*r==u*u-s,(u-r)*u>h)
reject('second power price',u>0,v>0,r>=0,s>0,r<=v,u*u<=r*s,u*u>v*s)
reject('doubled loss',r>=0,r<=1,1-r<=h,1-r*r>2*h)
# Comparison requested in #476. Heat series, qB=b. Rest and complete finite aperture.
def moments(n):
    M=[P/(k+1) for k in range(n+1)]
    for a,U,y,H,j,h in rows:
        assert h==0 and 0<a<U<1
        C=2*H
        D=2*(H-y)
        for k in range(n+1):
            M[k]+=j*(U**(k+1)*y**3-3*a*D/2)/(k+1)
            D=(U**(k+1)*y-a*C/2)/(k+1)
            C=D+a*C
    return [p/B for p in M]
M=moments(26)
for rest in [True,False]:
    t=A(1) if rest else A('.99').union(A('1.01'))
    a=t*t
    z=A(0) if rest else A(0).union(a/10000)
    G=sum(M[j+3]*(-a/4)**j/(fac(j)*fac(j+1)) for j in range(20))+A(0,'1e-42')
    cone=sum(M[j+2]*(-a/4)**j/fac(j)**2 for j in range(20))+A(0,'1e-42')
    mag=sum(M[j+2]*(-a/4)**j/(fac(j)*fac(j+1)) for j in range(20))+A(0,'1e-42')
    exact=(z*cone/12+a*mag/24)/G
    a3=M[4]*a/8
    tail=M[5]*a*a/192/(1-a/48)
    # |x(u)| <= min(u,Tlab-u)+.01 Tlab including endpoint drift
    crude=(M[3]+a3+tail)*(a*A("1.0001"))**2/(8*G)
    cap=crude*A(".26")**2
    if not rest: show("earlier inconclusive area cap",crude.upper())
    if rest:
        cap=(a3/5760+tail/128)/G
        show('triangle-only contribution',a3/(5760*G))
    show('rest, minimal b^2 coefficient bounds, absolute Wilson cap',rest,exact.lower(),exact.upper(),cap.upper())
    assert exact>cap
    if rest: assert exact>1000*cap
# Source normalization, minimal induced curvature difference at cutoff one.
g,z1,z2,x,y=z3.Reals('g z1 z2 x y')
reject('additional square postulate',g>0,z1>0,g*g==z1,z1*g*g==1,z1!=1)
reject('reciprocal ports',4*x/4+y != x+4*y/4)
reject('congruence product floor',x>=z3.Q(3,2),x<=3,4*z3.If(x>2,x/2,1)>3*z3.If(x>2,2,x))
var=M[4]-M[3]**2/M[2]
curv=var*(-(-A(1)).ei())/(48*pi**2)
assert curv>A('1.94e-6')
show('variance mass, Planck square base minus tilt lower bound',var,curv)
def ein(t):
    return ((-t).exp()+t*(-t).ei())/(48*pi**2)
show('integer model Planck squares',4*ein(A(1)/4)+ein(A(1)),ein(A(1)/4)+4*ein(A(1)))
# Exponent reproductions across growing octave depths
from fractions import Fraction as F
from sympy import nextprime
for j in [1,4,16,64,128,256]:
    s=A(2)**(-j-1)
    H=(4/(3*s)).sqrt()
    p=int(nextprime(2**((5*j+11)//12)))
    assert p<2**((5*j+11)//12+1)
    eta=A(p)**(-A(1)/16)
    # nonzero null vector count in dimension 6, split or nonsplit
    sign=1 if p%4==1 else -1
    points=p**5+sign*(p-1)*p**2-1
    pair=A(2)/(points*p**4)
    # lower bound on D(A)*Z_total, upper bound on diagonal power/Z_total
    lower=6*(2*C0)*eta*pair*(A(4)/3).log()/s**3
    budget=pi**2*lower/(2*s)
    diag=s/(32*pi**2*lower)
    show('octave, prime, H, D times Z floor, scaled counts times Z floor, diagonal/Z cap',j,p,H,lower,budget,diag)
    assert budget>0
for low in (F(1,4),F(1,16)):
    H=F(6,5)
    m=8*H-9-low
    print('low, scaled count, high power, middle power',low,m,H-1-m,2*(H-1)-m)
    assert (m>2*(H-1))==(low==F(1,16))
show('geometric ratio for noise', A(2)**(-A(11)/192))
