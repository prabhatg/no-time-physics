"""Bare and dressed calibrations, separated propagation, pulse and noise."""
from flint import arb as A,ctx
from math import pi,sqrt,log,exp
from scipy.integrate import quad
from scipy.special import k1,roots_legendre
import numpy as np
ctx.prec=192
def out(*a):return ' '.join('%.10g'%float(x) for x in a)
P,H,J=map(A,['.443923313481635','.0296930900839314','.00189014247736816'])
s0=(P-H)/(16*H-P)
W=P*(1+s0)*(1+4*s0)/3
a=float(s0);g=sqrt(a);B=8*log(2)/3
print('atom mass squared, w, gate, bare pole q, bare maximum g',out(s0,W/s0,W,s0/(W-1),(s0/W).sqrt()))
assert W>100
print('threshold, h residue ratio vs matched, mixed/record, exclusion 1 percent')
for x in [2,4,8,16,32]:
    print(x,out(a/x,-g/x),abs(a/x-1)>.01)
print('smallest common fractional band for endpoints',out(A(30)/34))
for j in [8,12,20,32]:
    s=A(10)**(-j)
    def p(q):return 12*q*q*s/((s+q)*(s+4*q))
    vals=[p(A(1)/n)/obs for obs,n in [(P,4),(H,16),(J,64)]]
    z=s.sqrt()*20
    force=s0*z*z.bessel_k(1)
    assert max(vals)<A('.01') and force>13
    print('light w=1, 10^-j, shifts P H J, added kick at 20, curvature',j,out(*vals,force,1/s))
rows=[(.5,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]
def weight(s):
    total=0.
    for x,n,d in rows:
        v=sqrt(max(0,1-4*x/s))
        total+=n*v**5+d*v**3*(5-2*v*v)
    return total/(30*B)
def massint(f,b,step):
    nodes=[sqrt(2),2,sqrt(8),4,sqrt(32)]
    nodes+=list(np.arange(6,6+85/b,step))+[6+85/b]
    return sum(quad(lambda m:2*m*weight(m*m)*f(m),l,r,epsabs=1e-60,epsrel=5e-10)[0] for l,r in zip(nodes,nodes[1:]))
curv=sum(quad(lambda v:(n*v**5+d*v**3*(5-2*v*v))*v/(60*x*B),0,1)[0] for x,n,d in rows)
print('curvature atom and five, conditional ceiling at b20 for budget 1',out(W/(s0*s0),curv,2*a/400))
print('b matched one_metric ratio')
for b in [.5,1,2,4,8,10,20]:
    F=lambda m:b*m*k1(b*m)
    old=massint(F,b,2)
    new=massint(lambda m:a/(m*m)*F(m),b,2)
    check=massint(lambda m:a/(m*m)*F(m),b,.47)
    assert abs(new/check-1)<1e-7
    print(b,out(old,new,new/old))
def pulse(w):
    r=w/pi
    return sum(c*(np.sinc(r-i)+np.sinc(r+i)) for i,c in enumerate([.375,.5,.125]))
def win(w,n,shift):
    x,v=roots_legendre(n)
    v=v*(15/16)
    trig=np.sin(w[:,None]*(2+shift+.25*x))
    R=trig@(v*(1-x*x)**2)
    D=trig@(v*((12*x*x-4)*16+.25*(1-x*x)**2))
    return R,D
def integrated(M,n,nw,shift=0):
    x,v=roots_legendre(n)
    edges=np.r_[np.sqrt(np.array([2,4,8,16,32])+.25),np.arange(6,M+1)]
    L=edges[:-1,None];H=edges[1:,None]
    w=((L+H+x*(H-L))/2).ravel()
    s=w*w-.25
    z=(v*(H-L)/2).ravel()*pulse(w)*np.array([weight(i) for i in s])*2*s
    R,D=win(w,nw,shift)
    return np.array([z@np.sin(2*w),(-g*z/s)@np.sin(2*w),z@R,(-g*z/s)@D,(-g*z/s)@R])
w=sqrt(a+.25)
Z=a*float(W)*pulse(w)/w
print('pulse columns X(3),mixed(3), averaged X, filtered mixed, averaged mixed')
for shift in [0,-.1,.1]:
    R,D=win(np.array([w]),32,shift)
    atom=[Z*np.sin(2*w),-g*Z/a*np.sin(2*w),Z*R[0],-g*Z/a*D[0],-g*Z/a*R[0]]
    assert abs(atom[3]-g*atom[2])<1e-9
    print('atom',shift,out(*atom))
    for M,n,nw in [(80,28,48),(160,40,64),(320,56,96)]:
        c=integrated(M,n,nw,shift)
        assert abs(c[3]-g*c[2])<1e-9
        print('five',shift,M,out(*c))
    print('residuals aligned, reversed, orthogonal',out(c[3]-g*c[2],-c[3]-g*c[2],-g*c[2]))
L=15/16*(16*32/(3*sqrt(3)))+.25
C=25/B*6*pi**4
print('L1 filter upper, omitted raw, omitted weighted X bound at 320',out(L,C/(2*320**2),C*(L-.25)/(4*320**4)))
print('trials, normalized error, axis chosen, two axes, selective shared threshold')
for m in [100,1000,10000,1000000]:
    e=(2*A(40).log()/m).sqrt()/A('.8')
    e2=(2*A(80).log()/m).sqrt()/A('.8')
    print(m,out(e),2*e<A('.65'),2*e2<A('.65')/A(2).sqrt(),out(1-A('.65')/2))
print('window worst bound, atom envelope Z, 95% trials when |X|<=Z and |mixed|<=Z/g')
D=241
R,_=win(np.array([w]),32,0)
print(out(D,Z,2*log(40)*(2*D/(.8*a*abs(R[0])))**2))
