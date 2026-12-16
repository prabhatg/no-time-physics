"""Paired moments and exterior transfer. Arb for algebra, SciPy for continuum."""
import numpy as np
from flint import arb as A,ctx
from scipy.integrate import quad
from scipy.special import kve,ive
from math import log,sqrt,exp,pi
ctx.prec=320
P,H,J=map(A,['.443923313481635','.0296930900839314','.00189014247736816'])
B=8*log(2)/3
def f(s):return 3/((1+s)*(1+4*s))
def r(s):return (s+1)/(16*s+1)
def cap(p,h):return (16*h-p)/45
def two(x,y,p,h):
    a=(h-p*r(y))/(r(x)-r(y))
    b=p-a
    u,v=a/f(x),b/f(y)
    assert min(u,v)>0
    assert (u*f(x)+v*f(y)-p).contains(0)
    assert (u*f(4*x)+v*f(4*y)-h).contains(0)
    return u,v
def fmt(*args):return ' '.join('%.12g'%float(a) for a in args)
def kern(s,b):
    z=s.sqrt()*b
    return z*z.bessel_k(1)
for tol in [A(0),A('.01')]:
    p,h=P*(1-tol),H*(1+tol)
    print('tolerance, cap10, cap20 independent bounds',fmt(tol,cap(p,h),cap(H*(1-tol),J*(1+tol))))
    assert cap(p,h)<A('.001')
    for j in [2,4,6,8,12,16,30,40]:
        x=A(10)**(-j);y=A(10)**j
        u,v=two(x,y,p,h)
        val=u*kern(x,10)+v*kern(y,10)
        assert val<cap(p,h)
        print('j, light W, heavy W, excess10, slope M, third',j,fmt(u,v,val,u/x+v/y,u*f(16*x)+v*f(16*y)))
s0=(P-H)/(16*H-P)
W=P/f(s0)
print('atom s weight M',fmt(s0,W,W/s0))
print('same-pole mixed tail if aligned, reversed, orthogonal',fmt(*[a*A('155.6807759')/s0.sqrt() for a in [1,-1,0]]))
print('normalized Born relative error floor',fmt((P/5)**2))
for b in [10,20,64,1000,10**12]:
    print('b log10_gap2_upper slope10_upper',b,fmt(((cap(P,H)*1782).log()-b)/A(10).log(),A(20)/(b*b)))
print('old gap conservative log10 force ceiling',fmt((cap(P,H)*1782).log()/A(10).log()-A(10)**12/A(10).log()))
# Positive integrated density per squared mass in the five-mass case.
def weight(s):
    ans=0
    for x,S,D in [(.5,64,0),(1,0,64),(2,84,0),(4,0,11),(8,2,0)]:
        v=sqrt(max(0,1-4*x/s))
        ans+=S*v**5+D*v**3*(5-2*v*v)
    return ans/(30*B)
# m=sqrt(s) integration, fixed compact disk radius 1/4. Extra split crosscheck.
def val(b,R,j,step):
    def integrand(m):
        z=m*b
        disk=2*ive(1,m*R)/(m*R) if R else 1
        radial=[z*kve(1,z),m*m*kve(0,z),kve(0,z)-exp(-z)*kve(0,2*z)][j]
        return weight(m*m)*2*m*disk*exp(-m*(b-R))*radial
    a=[sqrt(2),2,sqrt(8),4,sqrt(32)]
    a+=list(np.arange(6,6+85/(b-R),step))+[6+85/(b-R)]
    return sum(quad(integrand,l,h,epsabs=1e-90,epsrel=5e-10,limit=200)[0] for l,h in zip(a,a[1:]))
print('b R five_force negative_laplacian extra_log_ratio atom_force')
for b in [.5,1,2,4,8,10,16,20,32,64]:
    for R in [0,.25]:
        data=[val(b,R,j,2) for j in range(3)]
        assert all(q>0 for q in data)
        assert abs(data[0]-val(b,R,0,.41))<1e-7*data[0]
        if b-R>=10:assert data[0]<float(cap(P,H))
        z=s0.sqrt()*A(R)
        mult=2*z.bessel_i(1)/z if R else 1
        print('beam',b,R,fmt(*data,W*kern(s0,b)*mult))
# Positive non-axial pulse. Independent angular integration at fixed external b.
for b in [1,4,12]:
    for m in [.05,1.,3.7]:
        ang=np.arange(4096)*2*pi/4096
        xy=[(.25,.3),(-.1+.2j,.7)]
        d=0
        for x,u in xy:
            rad=abs(b*np.exp(1j*ang)-x)
            d+=u*np.mean(b*(b-(x*np.exp(-1j*ang)).real)/rad*m*kve(1,m*rad)*np.exp(-m*rad))
        ans=sum(u*ive(0,m*abs(x))*exp(m*abs(x)) for x,u in xy)*b*m*kve(1,m*b)*exp(-m*b)
        assert abs(d-ans)<1e-11*ans
        print('nonaxial b m force',b,m,fmt(d))
