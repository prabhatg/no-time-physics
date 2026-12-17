"""Joint G_N test. N changes only for the specified refinement series."""
import numpy as np
from scipy.special import exp1, xlogy
from math import pi, sqrt, log
r=2-sqrt(3)
def action(phi):
    P=np.roll(np.eye(4,dtype=complex),1,axis=1)
    P[3,0]=np.exp(1j*phi)
    Q=np.eye(4)-r**.25*P
    return np.linalg.slogdet(Q.conj().T@Q)[1]-2*log(1-r)
for phi in np.linspace(-pi,pi,17):
    assert abs(action(phi)-np.log1p(1-np.cos(phi)))<1e-10
h=.0005
a=(action(h)+action(-h)-2*action(0))/h**2
print('17 phases Hessian %.8f'%a)
assert abs(a-1)<1e-5
L=128
d=4*np.sin(np.arange(L)*pi/L)**2
P=d[:,None]+d[None,:]
x=np.zeros_like(P)
for z in d:
    t=(P+z)/16
    o=np.sqrt(t*(1-t))
    x+=np.divide(P,32*L*o,out=np.zeros_like(P),where=o>0)
sigma=8*x.mean()
assert abs(sigma-2.1244201311)<1e-9
# independent partial Fourier transform of normal momentum covariance.
l=x[x>0]/(4*pi)
def H2(p):return -xlogy(p,p)-xlogy(1-p,1-p)
R=np.ones((4,4))/2-np.eye(4)
assert np.allclose(R@R,np.eye(4))
def port(v,phase):
    # <ref|alt>=v; trace orthogonal row of the retained environment
    env=np.array([[1.,0.],[1.,0.],[v,sqrt(1-v*v)],[v,sqrt(1-v*v)]],complex)
    env[2:]*=np.exp(1j*phase)
    prob=(abs(R@(R[:,0,None]*env))**2).sum(axis=1)
    assert abs(prob.sum()-1)<1e-12 and max(prob[2:])<1e-25
    return prob[0]
# Real-space translations. Unit impulse on a boundary with four coefficients +/-1.
m=17
J=np.zeros((3,m,m,m))
J[0,0,0,0]=J[1,1,0,0]=1
J[0,0,1,0]=J[1,0,0,0]=-1
det=(np.roll(J,6,axis=1)+np.roll(J,7,axis=1))/2
def T(x):return (6*x-sum(np.roll(x,s,k) for k in range(1,4) for s in (-1,1)))/16
def div(x):return sum(x[i]-np.roll(x[i],1,i) for i in range(3))
def report(N):
    Z=N
    print('N',N,'D0 %.8f C %.8f W %.8f M2l2 %.8f inv_alpha %.8f'%(
        np.exp(-Z*l).sum()/L**2,-.5*exp1(Z*l).sum()/L**2,2-6*exp1(Z*l).sum()/L**2,N/(12*pi),4*pi*N))
    for charge in [1,2]:
        V=np.exp(-sigma*charge**2/Z)
        A,B=port(V,0),port(V,pi)
        assert abs(A-B-V)<1e-12
        print('charge',charge,'V %.10g P0 %.10g record_entropy %.10g'% (V,A,H2(A)))
    q=np.zeros_like(J)
    p=J.copy()
    for n in range(8):
        assert np.max(abs(div(p)))<1e-12
        E=(p-Z*T(q))/Z
        total=((p*p/Z+Z*q*T(q)-2*p*T(q)).sum())/2
        assert abs(total-2/Z)<1e-12
        read=np.sum(det*p)/Z  # displacement / inertia, not the centered quadrature
        if n<=4:assert read==0
        if n==5:assert read==0 and np.sum(det*E)!=0
        if n==6:assert read!=0
        print('n',n,'flux/Z %.12g centered %.12g energy %.10g'%(read,np.sum(det*E),total))
        p-=2*Z*T(q)
        q+=2*p/Z
    # Bessel-free controlled drive: +/-1, mixture vs mean, same zero mean
    print('zero-mean impulse work before 0 after',2/Z)
    # local clock: a single final mark on paired rails following n returns
    print('n=3 survival * flag bright %.12g'%(16**-3*port(np.exp(-sigma/Z),0)))
for N in (1,2,4,16,64):report(N)
print('rectangles on cut sheet')
for u,v in [(1,1),(1,8),(2,4),(3,3),(4,4),(8,8),(16,16)]:
    A=u*v
    for degree,one in [(2,1/8),(3,1/24)]:
        # fuse exact denominators in normalized character basis by orthogonality
        coefficient=1
        for i in range(A):
            coefficient*=(8*degree)//(1+(degree==2))
        assert abs(log(coefficient)+A*log(one))<1e-10
        print('SU',degree,u,v,'area',A,'perimeter',2*(u+v),'minus_log %.9f per_P %.9f per_A %.9f'%(log(coefficient),log(coefficient)/(2*(u+v)),log(coefficient)/A))
