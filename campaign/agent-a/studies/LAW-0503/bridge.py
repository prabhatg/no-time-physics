"""Exploratory doublet and vector comparison. Direct matrices, no fitting."""
from math import sin,cos,acos,sqrt,tan
import numpy as np
from words import angle
X=np.array([[0,1],[1,0]],complex)
I=np.eye(2)
B=np.kron(X,I)
D=np.eye(4)
Z=np.diag([1,-1])
A=[np.kron(Z,t) for t in (X,np.array([[0,-1j],[1j,0]]),Z)]
P='xyzzyx'
L=P*4+''.join(a.upper()*2 for a in P)+P*4
def fermion(w,M,k,mu,gain=1):
    m=M*mu/2
    C=cos(m)*D-1j*sin(m)*B
    U=C
    for sym in w:
        i='xyz'.index(sym.lower())
        x=gain*k[i]*(1 if sym.islower() else -1)
        U=(cos(x)*D-1j*sin(x)*A[i])@U
    U=C@U
    assert np.max(abs(U.conj().T@U-D))<1e-12
    return U
for w,M in [(P,2),(L,12)]:
    times=0
    for mu in [0,.01,.035]:
        for j in range(1,57):
            k=[.04*sin(j*a) for a in [1,2,3]]
            U=fermion(w,M,k,mu)
            y=cos(M*mu)*cos(angle([2*x for x in k],w)/2)
            assert np.max(abs((U+U.conj().T)/2-D*y))<1.e-12
            times+=1
    print('M',M,times,'matrix checks passed')
    for r in [.05,.1]:
        k=[r/sqrt(3)]*3
        v=angle(k,w)/(M*r)
        f=acos((np.trace(fermion(w,M,k,0)).real/4))/(M*r)
        print('r %.2f vector %.9f spinor %.9f error ratio %.5f'%(r,v,f,(f-1)/(v-1)))
    mu=.05
    f=acos((np.trace(fermion(w,M,[.0001,0,0],mu)).real/4))/M
    x=M*mu/tan(M*mu)
    assert abs((f*f-mu*mu)/1e-8-x)<1e-6
    print('curvature ratio %.8f'%x)
    print('common rotation spinor axial speed %.6f'%(acos((np.trace(fermion(w,M,[.01,0,0],0,.5)).real/4))/(M*.01)))
# Conditional equal-visibility Ramsey phase, positive packet against a reference, fixed r.
# Binomial contrast along chosen body diagonal in the M=2 free model.
r=.1
k=[r/sqrt(3)]*3
a=angle(k,P)
f=acos(np.trace(fermion(P,2,k,0)).real/4)
b=1000*(f-a)
q=(1+.8*sin(b))/2
print('body diagonal M=2 phase after 1000 words %.8f Pplus %.8f'%(b,q))
N=1000
def cdf(p,h):
    # Sum in log space to avoid underflow
    from math import exp,lgamma,log,log1p
    return sum(exp(lgamma(N+1)-lgamma(j+1)-lgamma(N-j+1)+j*log(p)+(N-j)*log1p(-p)) for j in range(h+1))
cut=max(j for j in range(400,501) if cdf(.5,j)<.01)
print('cutoff',cut,'size %.8f power %.8f'%(cdf(.5,cut),cdf(q,cut)))
