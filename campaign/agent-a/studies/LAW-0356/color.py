"""Cartan return, all SU(3) tangents and independent frame transport."""
from math import exp,pi,cos,sin,log,sqrt
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq
rng=np.random.default_rng(356714)
q=exp(-1)/2
p=1-quad(lambda r:(4*pi*r*r-6*pi*r**3+8*r**4-r**5)*(1-r)**2,0,1)[0]
dp=-29/21
eta=dp/p
t=pi/2
def G(x):return log((47-2*cos(x))/45)
def j(x):return 2*sin(x)/(47-2*cos(x))
def a(th):return brentq(lambda x:q*p*j(x)+sin(x-th),th-.05,th+.05,xtol=2e-15)
def pieces(th):
    z=a(th)
    return 2*q*dp*G(z),2*(1-cos(z-th))
z=a(t); b=cos(z-t)
d=q*p*(2*cos(z)/(47-2*cos(z))-j(z)**2)
ap=b/(b+d)
J=2*q*p*j(z)
hm,hr=pieces(t)
def out(n,*v):print(n,*('%.10g'%x for x in v))
out('p theta a ap J',p,t,z,ap,J)
out('h_m h_return_per_lambda h_mixed_m_over_3J',hm,hr,eta*ap/3)
assert hm<0 and 0<2*hr<-.1*hm
for L in (0,-1,2):
    def h(th):
        m,r=pieces(th)
        return m+L*r
    s=1e-5
    num=(h(t+s)-h(t-s))/(6*J*s)
    pred=(eta*ap+L*(1-ap))/3
    out('lambda partial_load total_load partial_mixed total_mixed fd',L,L*hr,h(t),L*(1-ap)/3,pred,num)
    assert abs(num-pred)<1e-7
out('lambda_static lambda_mixed',-hm/hr,-eta*ap/(1-ap))
out('area for static cancellation, remaining mixed/3J',-hm/2,eta*ap/3)
assert ap>1
I=np.eye(3,dtype=complex)
def dag(A):return A.conj().T
def project(A):return A-I*np.trace(A)/3
def hol(u):return np.diag(np.exp(1j*np.array([u,-u,0.])))
V=hol(z);D=hol(t)
basis=[]
for k in range(3):
    for l in range(k):
        A=I[:,k,None]*I[None,l,:]
        basis.extend([A+dag(A),1j*(A-dag(A))])
basis.extend([np.diag([1,-1,0]),np.diag([1,1,-2])/sqrt(3)])
def frame():return expm(1j*np.einsum('i,ijk->jk',rng.normal(size=8),basis))
def forces(U,T):
    P=47*I-U-dag(U)
    W=U@dag(T)
    return project(-1j*q*p*(U-dag(U))@np.linalg.inv(P)),project((W-dag(W))/(2j))
def action(U,T):
    return q*p*np.linalg.slogdet((47*I-U-dag(U))/45)[1]+3-np.trace(U@dag(T)).real
def components(U,T):
    X,Y=forces(U,T)
    return np.array([np.trace(H@(X+Y)).real for H in basis])
s=2e-5
hess=np.array([(components(expm(1j*s*H)@V,D)-components(expm(-1j*s*H)@V,D))/(2*s) for H in basis])
assert np.max(abs(hess-hess.T))<1e-8
ev=np.linalg.eigvalsh(hess)
out('8D local Hessian range',ev.min(),ev.max())
assert ev.min()>1.9
err=[];bad=[]
for _ in range(12):
    gs=[frame() for i in range(4)]
    # four-edge cycle. An inverse orientation can be used for the last two links
    U=[gs[i]@(V if i==0 else I)@dag(gs[(i+1)%4]) for i in range(4)]
    W=np.linalg.multi_dot(U); T=gs[0]@D@dag(gs[0])
    X,Y=forces(W,T)
    err.append(abs(X+Y).max())
    # cut at each vertex for the matter term
    Js=[forces(np.linalg.multi_dot(U[i:]+U[:i]),I)[0] for i in range(4)]
    for i in range(4):
        err.append(abs(Js[i]-dag(U[i-1])@Js[i-1]@U[i-1]).max())
    bad.append(max(abs(Js[i]-Js[i-1]).max() for i in range(4)))
    for H in basis:
        def f(r):return action(expm(1j*r*H)@W,T)
        assert abs((f(s)-f(-s))/(2*s))<1e-8
assert max(err)<1e-10 and min(bad)>1e-5
print('all 12 frames balance <1e-10, min untransported divergence %.9g'%min(bad))
