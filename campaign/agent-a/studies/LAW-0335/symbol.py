"""4D original BD, unit density. Positive Euclidean sign. See order.md."""
from flint import arb as A,acb as C,ctx
from math import factorial,pi,sqrt
from scipy.integrate import quad
from scipy.special import kv
ctx.prec=320
P=A.pi()
c=P/24
norm=4/A(6).sqrt()
def moments(k):
    l=1+A(k)/2
    H=-A(4)/3*(l-A(1)/2)*(l-1)*(l-A(3)/2)
    dH=-4*(l-1)**2+A(1)/3
    w=l.gamma()/(4*c**l*4**k*factorial(k)*factorial(k+1))
    a=H*w
    b=(dH+H*(l.digamma()-c.log()-2*(A(k+1).digamma()+A(k+2).digamma())))*w/4
    if k>=100:assert 100*k**4*w*64**k< A('1e-65')
    return a,b
tab=[moments(k) for k in range(102)]
print('IR constant, slope', (norm*(1-2*P*tab[0][1])).str(9),(-norm*2*P*tab[1][1]).str(9))
assert tab[0][0]==tab[1][0]==0
print('Z^2 log Z, Z^2',(-norm*P*tab[2][0]).str(12),(-2*norm*P*(tab[2][1]-A(2).log()*tab[2][0])).str(12))
def symbol(z):
    assert A('.000001')<abs(z)<=64
    lg=(C(z).log()/2-A(2).log())
    acc=C(0)
    for a,b in reversed(tab[:100]):acc=acc*z+a*lg+b
    eps=A(0,'1e-62')
    return norm*(1-2*P*acc)+C(eps,eps)
def ref(z):
    def part(r):
        v=pi*r**4/24
        return r*r*kv(1,r*sqrt(z))*(1-9*v+8*v**2-4*v**3/3)*__import__('math').exp(-v)
    return 4/sqrt(6)*(1-4*pi/sqrt(z)*quad(part,0,7,epsabs=2e-12,epsrel=2e-12)[0])
xs=[A(1)/4**i for i in range(6)]
h=[]
for x in xs:
    F=symbol(x).real
    assert abs(F-ref(float(x)))<1e-9
    h.append(x/F)
    print('x F G=H',float(x),F.str(15),h[-1].str(15))
def E(y,n):
    return sum(y[i]*weight(i,n) for i in range(n))
def weight(i,n):
    w=A(1)
    for j in range(n):
        if i!=j:w*=xs[j]/(xs[j]-xs[i])
    return w
for n in range(3,7):
    mass=E([x/(x+A('.01')) for x in xs],n)
    print('N, common BD extrapolation, Einstein, massive lower and upper',n,E(h,n).str(13),E([A(1)]*6,n).str(10),0,(3*mass/4).str(9))
    assert E([A(1)]*6,n).contains(1)
for s in [.0625,.25,1,2,4,8,12,16,24,32,48,64]:
    F=symbol(A(-s))
    rho=-(1/F).imag/P
    assert rho>0 or rho<0
    print('s ReF ImF rho',s,*[v.str(12) for v in (F.real,F.imag,rho)])
M=A('.01')
print('additive on nominal shell', (symbol(-M)+M).str(12))
a,b=A('.009'),A('.011')
for i in range(100):
    x=(a+b)/2
    if symbol(-x).real+M>0:a=x
    else:
        assert symbol(-x).real+M<0
        b=x
print('zero real part s, imag',a.union(b).str(15),symbol(-a).imag.str(12))
