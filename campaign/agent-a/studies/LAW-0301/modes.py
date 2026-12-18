"""Analytical series, complex interval checks on the minimal four-dimensional mean operator."""
from flint import arb as A,acb as C,ctx
from math import factorial
ctx.prec=256
pi=A.pi(); a=pi/24
def coeff(k):
    u=A(k+2)/2
    h=1-9*u+8*u*(u+1)-4*u*(u+1)*(u+2)/3
    dh=-9+8*(2*u+1)-4*(3*u**2+6*u+2)/3
    w=4*pi*u.gamma()/(4*a**u*2**(2*k+1)*factorial(k)*factorial(k+1))
    c=((u.digamma()-a.log())/4-A(2).log()-(A(k+1).digamma()+A(k+2).digamma())/2)*h+dh/4
    return w*c,w*h/2
pair=[coeff(k) for k in range(90)]
def fun(z):
    y=0
    for b,c in pair[::-1]:
        y=y*z+(complex(b)+complex(c)*__import__('cmath').log(z))
    return y-1
def value(z):
    f=C(0);d=C(0)
    for b,c in pair[::-1]:
        d=d*z+f+c/z
        f=f*z+b+c*z.log()
    return f-1,d
center=C('-25.38404131','3.79522482')
for i in range(5):
    v,g=value(center)
    center=(center-v/g).mid()
print('zero estimate',center.str(24))
def major(k):
    u=A(k+2)/2
    w=4*pi*u.gamma()/(4*a**u*2**(2*k+1)*factorial(k)*factorial(k+1))
    return w*32*(k+1)**4*27**k
tail=2*(major(90)+major(91))
assert a>A(1)/8 and 2*27**2*8<8*91**3
rr=A('1e-20')
ball=center+C(A(0,rr),A(0,rr))
assert abs(ball)+1<27 and ball.imag>3
f,df=value(center)
_,fd=value(ball)
error=abs(f)+tail+rr*(abs(fd-df)+tail)
print('tail residual derivative discrepancy boundary lhs rhs',*(z.str(9) for z in (tail,abs(f),abs(fd-df),error,rr*abs(df))))
assert error<rr*abs(df)
print('one frequency (negative gives growth) at p=0, in inverse nonlocal lengths',(-ball).sqrt().str(14))
print('positive growth absolute',abs((-ball).sqrt().imag).str(12))
for k,(b,c) in enumerate(pair[:3]):
    print('series b c',k,b.str(12),c.str(12))
for r in (A(11)/8,A(3)/2):
    print('efold / ell', (r/abs((-ball).sqrt().imag)).str(12))
# Independent numerical Hankel integral
from scipy.integrate import quad_vec
from scipy.special import kv
import numpy as np
for z in [1.e-3+0j,1.+0j,complex(center)]:
    def term(s):
        y=np.pi*s**4/24
        return np.exp(-y)*(1-9*y+8*y*y-4*y**3/3)*s*s*kv(1,np.sqrt(z)*s)
    v,er=quad_vec(term,0,8,epsabs=1.e-11,epsrel=1.e-11)
    ans=4*np.pi/np.sqrt(z)*v-1
    assert abs(ans-complex(value(C(z))[0]))<1e-9
print('three quadrature controls passed')
D=A(6).sqrt()/4
b=pair[2][0]/D
c=-pair[2][1]/D
cut=((b-D)/c).exp()
assert c>0 and cut>0
print('positive spectral D b c cutoff mass',*(v.str(13) for v in [D,b,c,cut,cut.sqrt()]))
for z in (A('.001'),A(1),A(10),A(20)):
    pos=D+1/z+c*(1+cut/z).log()
    old=-D/value(C(z))[0].real
    print('Z, old G, new G, lower',*(v.str(11) for v in [z,old,pos,D+1/z]))
for k in [10,20]:
    z=C(k)
    v=value(z)[0]
    old=-D/(v.real+A(0,tail.upper()))
    assert old<D+1/A(k)
    assert D+1/A(k)+c*(1+cut/A(k)).log()>D+1/A(k)
print('positive spectral test fails at 10 and 20 for the minimal kernel including tails')
