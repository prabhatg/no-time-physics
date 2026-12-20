"""Before-probe finite depth preparation and physical lattice tests."""
from flint import arb,ctx
import numpy as np
from math import pi,acos,sqrt,cos,sin
ctx.prec=240
def poly(c,n):
    u=c*c
    A=P=v=w=1
    for j in range(1,n+1):
        v=v*u*(4*j-3)/(4*j)
        w=w*u*(4*j-5)/(4*j)
        A=A+v;P=P+w
    return A,P
def fmt(*xs):return ' '.join('%.10g'%x for x in xs)
for r in ['.95','.99','.9999']:
    c=arb(r)
    a=(1-c*c).root(4)**-1
    for n in (2,8,32,128,512):
        A,P=poly(c,n)
        q=1-A*P
        f=A/a;g=P*a
        # |E11|<=max(1-f,q) and q<=1-f.
        F=((1-f)**2+q*q*(1+a*a)+(g-1)**2).sqrt()
        bound=2*F+F*F
        # endpoint whitened shear, covariance and energy
        alpha=(f*(1+q))**2+(q/a)**2;beta=(a*q)**2+g*g
        gamma=f*(1+q)*a*q-g*q/a
        assert (alpha*beta-gamma*gamma).contains(1)
        err=(alpha+beta-2+((alpha-beta)**2+4*gamma**2).sqrt())/2
        def delay(l):
            y,z=arb(1),arb(0);s=(1-c*c).sqrt()
            for _ in range(l):y,z=y*c-z*s,y*s+z*c
            return abs(alpha*y*y+2*gamma*y*z+beta*z*z-1)
        print('r n bound endpoint lag3 lag11 energyExcess certifiedPass',r,n,*[u.str(9) for u in [bound,err,delay(3),delay(11),(alpha+beta)/2-1]],bound<arb('.01'))
for m in [.1,.5,1,2,3]:
    for k in [(0,0,0),(.1,0,0),(1,0,0),(pi,0,0),(pi,pi,pi)]:
        C=1-.125*(m**2+4*sum(sin(u/2)**2 for u in k))
        if abs(C)>=1:print('m k marginal_or_unstable',m,fmt(*k),C);continue
        omega=acos(C)*2;s=sqrt(1-C*C)
        w=sqrt(m**2+sum(u*u for u in k))
        vg=.5*sqrt(sum(sin(u)**2 for u in k))/s
        print('m k C frequency rel dispersion speed varianceRatio vacuumEnergy shadowEnergy',fmt(m,*k,C,omega,omega/w-1,vg,.5*w/s,s,omega/2))
print('Gibbs multiplier',fmt(1/np.tanh(.5)))
# Noncommuting whitening, predictions at lag 11, and response permutation.
B=np.array([[1.3,.4],[.4,.9]])
w,V=np.linalg.eigh(B);D=(V*w**.5)@V.T
C=np.array([[.2,.5],[.5,-.6]])
Q=D@C@D
assert np.max(abs(B@Q-Q@B))>.1
K=np.linalg.solve(D,np.linalg.solve(D,Q).T).T
R,T=np.zeros((2,2)),B
for _ in range(10):R,T=T,2*Q@np.linalg.solve(B,T)-R
u,V=np.linalg.eigh(K)
truth=D@((V*(np.sin(11*np.arccos(u))/np.sqrt(1-u*u)))@V.T)@D
print('mixed lag11 maxError',abs(T-truth).max()<1e-11)
assert np.allclose(T,truth,atol=1e-11)
# Gauge test on eight lattice sites with an Abelian pure frame.
M=np.eye(8)*.5+.19*(np.roll(np.eye(8),1,axis=0)+np.roll(np.eye(8),-1,axis=0))
U=np.diag(np.exp(1j*np.arange(8)**2))
def state(C):
    I=np.eye(len(C));A=P=v=w=I
    for j in range(1,33):
        v=v@C@C*(4*j-3)/(4*j)
        w=w@C@C*(4*j-5)/(4*j)
        A=A+v;P=P+w
    L=A@(2*I-A@P);R=A@P-I
    return (L@L+R@R)/2
assert np.max(abs(state(U@M@U.conj().T)-U@state(M)@U.conj().T))<1e-12
print('pure frame gate passed')
