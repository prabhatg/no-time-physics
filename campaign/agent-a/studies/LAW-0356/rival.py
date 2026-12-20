"""Source-motion ambiguity. Independent harmonic evaluator, no input files."""
from math import exp,sin,cos,pi,log,sqrt
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp
q=exp(-1)/2
theta=pi/2
def prob(x,n):
    # radial triangular density. Up to 3 disjoint face corrections at r>1.
    R=exp(4*x)
    assert 0<R<sqrt(2)
    z,w=rule[n]
    def base(r):return r**2*(4*pi-6*pi*r+8*r*r-r**3)
    def moments(r):return np.array([(1-r/R)**2,8*r/R*(1-r/R),-32*r/R*(1-2*r/R)])
    s=min(R,1.)
    r=z*s
    m=moments(r)@(w*s*base(r))
    if R>1.:
        r=1+(R-1)*z*z
        # on an octant face integrate u from 1 to r via u=r-(r-1)t^2
        rr=r[:,None]
        u=rr-(rr-1)*z*z
        radial=z*np.sqrt((rr-1)*(rr+u))
        cap=((1-u)*(pi/2-2*radial+radial**2/2)*2*(rr-1)*z)@w
        m+=moments(r)@(w*2*(R-1)*z*(base(r)-24*r*cap))
    return np.array([1,0,0])-m
rule={n:tuple((v+d)/2 for v,d in zip(np.polynomial.legendre.leggauss(n),(1,0))) for n in (12,48)}
p0=prob(0,48)
assert abs(p0[1]+29/21)<1e-12
def deriv(v,n):
    x,a=v
    p,r,s=prob(x,n)*q
    d=47-2*cos(a);g=log(d/45);j=2*sin(a)/d
    c=r*j
    return np.array([4*x+r*g,p*j+sin(a-theta)]),np.array([[4+s*g,c],[c,cos(a-theta)+p*(2*cos(a)/d-j*j)]])
def compute(n):
    sol=root(lambda v:deriv(v,n)[0],[0,theta],jac=lambda v:deriv(v,n)[1],tol=1e-12)
    x,a=sol.x
    f,H=deriv(sol.x,n)
    assert max(abs(f))<1e-11
    lam,E=np.linalg.eigh(H)
    b=cos(a-theta)
    assert lam[0]>0 and lam[0]<b<lam[1]
    return np.array([x,a,-sin(a-theta),b,*np.sqrt(lam)]),H,lam,E
v,H,lam,E=compute(48)
b=v[3]
assert np.max(abs(v-compute(12)[0]))<1e-9
def out(name,*xs):print(name,*('%.10g'%x for x in xs))
out('x a J b low high',*v)
out('Hxx Hxa Haa',H[0,0],H[0,1],H[1,1])
def shape(w2,k):
    return np.linalg.solve(H-w2*np.eye(2),[0,b-k*w2])[0]
s0,s1=(shape(.75**2,k) for k in (0,1))
out('amplitudes .75 and ratio',s0,s1,s1/s0)
assert .43<s1/s0<.45
assert shape(b,1)==0 and abs(shape(b,0))>1.e-4
out('node frequency and transfers',sqrt(b),shape(b,0),shape(b,1))
T=3.
# Linear pulse sin^4(pi t/T) has zero velocity and acceleration at both ends.
# Shapes and energies are normalized by infinitesimal drive and drive squared.
def pulse(k):
    def rhs(t,z):
        r=pi*t/T
        f=sin(r)**4
        dd=4*(pi/T)**2*sin(r)**2*(3*cos(r)**2-sin(r)**2)
        return np.r_[z[2:],-H@z[:2]+[0,b*f+k*dd]]
    z=solve_ivp(rhs,(0,T),np.zeros(4),method='DOP853',rtol=2e-13,atol=2e-14).y[:,-1]
    return ((E.T@z[2:])**2+lam*(E.T@z[:2])**2)/2
a=pulse(0);s=pulse(1)
pred=(1-lam/b)**2
out('absolute work low high',*a)
out('relative work low high',*s)
out('ratios computed low high',*(s/a))
out('ratios predicted low high',*pred)
assert pred[0]<1e-6 and np.allclose(s/a,pred,rtol=1e-4,atol=0)
