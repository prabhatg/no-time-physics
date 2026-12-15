"""Free U=1 controls of the coarse scalar of the positive face construction."""
import numpy as np
from functools import lru_cache
from itertools import product
K=1.5
Q=2/3
M=.1
ISO=(Q,)*4
TILT=(1.44*Q,)*3+(Q,)
FOUR=tuple(tuple(Q*(1.44 if i==j else 1) for i in range(4)) for j in range(4))
RAYS=((0,0,0),(1,0,0),(2,0,0),(1,1,0),(2,2,0))
def ray(r):return ''.join(str(i) for i in r)
@lru_cache(None)
def points(L):
    return np.indices((L,)*3).reshape(3,-1).T
def mode(p,m=M,q=ISO):
    b=np.prod(1-q[:3]*np.sin(p/2)**2,axis=-1)
    d=K*b*q[3]/2
    a=m*m+K*(1-b)
    return np.arccosh(1+a/d),d
def split(L,r,w=(0,0,0)):
    P=2*np.pi*np.asarray(r)/L
    k=(points(L)+np.asarray(w))*(2*np.pi/L)
    return P,k,P-k
def model(L,r,w=(0,0,0),m2=M,q1=ISO,q2=ISO):
    P,k,l=split(L,r,w)
    a,d=mode(k,M,q1)
    b,e=mode(l,m2,q2)
    f=np.column_stack([np.ones(len(k)),np.sqrt(2)*np.cos(k-P/2),np.sqrt(2)*np.cos(2*k-P)])
    z=1/(d*np.sinh(a)*e*np.sinh(b)*len(k))
    return a,b,f,z
def periodic(E,T,t):
    return (np.exp(-E*t)+np.exp(-E*(T-t)))/(-np.expm1(-E*T))
def weight(A,T,t,project=False):
    a,b,f,z=A
    return z*(periodic(a+b,T,t) if project else periodic(a,T,t)*periodic(b,T,t))
def matrix(A,T,project=False):
    f=A[2]
    return np.array([f.T@(f*weight(A,T,t,project)[:,None]) for t in range(T//2+1)])
def acosh(c,t):
    return np.arccosh((c[t-1]+c[t+1])/(2*c[t]))
def basis(c,n):
    # Freeze the operator at (t0,t1)=(1,2).
    d,B=np.linalg.eigh(c[1,:n,:n])
    ok=d>1e-11*d.max()
    W=B[:,ok]/np.sqrt(d[ok])
    H=W.T@c[2,:n,:n]@W
    _,V=np.linalg.eigh((H+H.T)*.5)
    v=W@V[:,-1]
    return int(ok.sum()),v,np.einsum('i,tij,j->t',v,c[:,:n,:n],v)
def bare_twist(E,T,t,u):
    # Sum images for momenta (2*pi*n + u)/T.
    return np.exp(-E*t)/(1-np.exp(-E*T-1j*u))+np.exp(-E*(T-t)+1j*u)/(1-np.exp(-E*T+1j*u))
def roots(A,T,t,J):
    a,b,f,z=A
    return z*sum(bare_twist(a,T,t,u)*bare_twist(b,T,t,-u) for u in 2*np.pi*np.arange(J)/J)/J
def finite_sum(p,m,q,T,t,u):
    omega=(2*np.pi*np.arange(T)+u)/T
    b=np.prod(1-q[:3]*np.sin(p/2)**2,axis=-1)
    H=m*m+K*(1-b[:,None]*(1-q[3]*np.sin(omega/2)**2))
    return (np.exp(1j*t*omega)/H).mean(axis=1)
def threshold(A):
    a,b=A[:2]
    s=a+b
    low=s.min()
    mask=s<low+1e-10
    next_=s[~mask].min() if (~mask).any() else np.nan
    return low,int(mask.sum()),next_-low
def speed(E,E0,P):
    return np.sqrt(E*E-E0*E0)/np.linalg.norm(P)
def photon(P):
    return 4*np.arcsinh(np.linalg.norm(np.sin(P/4)))
def infer(L,r,value):
    if not np.isfinite(value):return np.nan
    def y(c):
        q=(Q*c*c,)*3+(Q,)
        return threshold(model(L,r,q1=q,q2=q))[0]
    lo,hi=.01,np.sqrt(1.4999)
    if not y(lo)<=value<=y(hi):return np.nan
    for _ in range(43):
        mid=(lo+hi)/2
        if value<y(mid):hi=mid
        else:lo=mid
    return (lo+hi)/2
def shell(A,v):
    a,b,f,z=A
    low=threshold(A)[0]
    return abs(a+b-low)<1e-10,(f[:,:len(v)]@v)**2
def composition(A,T,t,v,project=False):
    a,b,f,z=A
    ok,o=shell(A,v)
    total=o*weight(A,T,t,project)
    normal=o*z*(np.exp(-(a+b)*t)+np.exp(-(a+b)*(T-t)))/((1-np.exp(-a*T))*(1-np.exp(-b*T)))
    if project:normal=total
    return normal[ok].sum()/total.sum(),1-normal.sum()/total.sum()
