"""Tree quotient, finite Jacobi moments, physical ports, and a recoil test."""
from math import sqrt,pi
import numpy as np
from scipy.special import roots_chebyu
from sympy import Matrix,zeros,Rational
for b in [2,3,4,5]:
    D=4
    N=(b**(D+1)-1)//(b-1)
    levels=np.array([D-int(i) for i in range(D+1) for j in range(b**i)])
    P=np.eye(D+1)[levels]/np.sqrt(np.array([b**(D-j) for j in range(D+1)]))
    # Verify restriction without imposing it on evolution
    edge=P[1:]-P[np.arange(N-1)//b]
    action=np.zeros_like(P)
    action[1:]+=edge/b
    np.add.at(action,np.arange(N-1)//b,-edge/b)
    a=1/sqrt(b)
    Q=(np.eye(D+1,k=1)-a*np.eye(D+1))[:-1]
    M=Q.T@Q
    assert np.max(abs(P.T@P-np.eye(D+1)))<1e-12
    assert np.max(abs(action-P@M))<1e-12
    assert np.max(abs(M@a**np.arange(D+1)))<1.e-12
    print('arity',b,'nodes',N,'leaves',b**D,'a %.7f S_D %.7f S_inf %.7f'%(a,N/b**D,1/(1-a*a)))
a=Rational(1,2)
for n in range(1,9):
    Q=zeros(n-1,n)
    for j in range(n-1):Q[j,j]=-a;Q[j,j+1]=1
    M=Q.T*Q
    port=Matrix([1]+[0]*(n-1))
    K=Matrix.hstack(*[M**j*port for j in range(n)])
    det=(K.T*K).det()
    assert det==a**(n*(n-1))
    print('rank',n,'Hankel det',det)
# Infinite limit by independent semicircle quadrature
x,weights=roots_chebyu(768)
s=1.25-x
mass=weights/(2*pi*.75*s)
def obs(s,w):
    return np.array([1+sum(w*np.exp(-sqrtR*np.sqrt(s))) for sqrtR in (1,6,20)]+
                    [2*sum(w*np.maximum(0,1-2*s)),
                     sum(w*np.sin(np.sqrt(s)*40)/np.sqrt(s))])
limit=obs(s,mass)
print('infinite P1 P6 P20 excess-cut impulse40',' '.join('%.10g'%v for v in limit))
for n in [2,3,4,5,8,12,16,24,32,48,64,128,256,512]:
    t=np.arange(1,n)*pi/n
    s=1.25-np.cos(t)
    zero=.75/(1-.25**n)
    w=.5*np.sin(t)**2/(n*s*zero)
    assert abs(1+sum(w)-1/zero)<1e-13
    d=obs(s,w)-limit
    d[abs(d)<1e-10]=0  # display floor for finite truncation check
    print('sites',n,'leaves 4^%d'%(n-1),'signed errors',' '.join('%.7g'%v for v in d))
# Emission at rest, matched moving receiver, positive energy including recoil.
M,N=12.,10.
for m in (0.,.5,1.,1.5):
    e=(M*M-N*N+m*m)/(2*M)
    k=sqrt(e**2-m*m)
    back=(M*M-N*N-m*m)/(2*N)
    assert abs(sqrt(k*k+N*N)+e-M)<1e-12
    assert abs(sqrt(k*k+M*M)-e-N)>1e-3
    print('mass',m,'emit %.8f k %.8f recoil %.8f rest detuning %.8f'%(e,k,M-e-N,back-e))
# A rare growth mechanism: total-order link path after a fan of external sources
u=np.array([4.,0,0,0,0])
Q=(np.eye(5,k=1)-.5*np.eye(5))[:-1]
for i in range(7):
    print('chain step',i,'boundary %.7g'%abs(u[0]))
    prev=abs(u[0])
    u=-((Q.T@Q)@u+4*float(u[0])**2*np.eye(5)[0])
    assert abs(u[0])>=2*prev and np.linalg.norm(u,np.inf)<=2*abs(u[0])
# Gauge covariance on a single path. SU(3) noncommuting rotations.
I=np.eye(3,dtype=complex)
U=np.diag([1j,-1j,1])
V=np.roll(I,1,axis=0)
g,h,k=V,U,U@V
assert np.allclose((k@V@h.conj().T)@(h@U@g.conj().T),k@(V@U)@g.conj().T)
assert abs(np.linalg.det(V)-1)<1e-12 and not np.allclose(V@U,U@V)
print('ordered SU3 transports Frobenius difference %.6f'%np.linalg.norm(V@U-U@V))
