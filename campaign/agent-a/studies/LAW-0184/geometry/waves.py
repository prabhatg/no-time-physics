import numpy as np
from itertools import combinations
from scipy.linalg import eigh
from numpy.linalg import norm
def fmt(a):return ' '.join(f'{x:.8f}' for x in np.atleast_1d(a))
def check(x):
    assert norm(x)<1e-9, x
def V(s,n):
    p=np.r_[np.sqrt(complex(s)),n]
    e=np.eye(4)
    L=np.array([p[i]*e[j]-p[j]*e[i] for i,j in combinations(range(4),2)])
    check(L@p)
    check(L.T@L-((s+1)*np.eye(4)-np.outer(p,p)))
    return np.einsum('ia,ib->iab',L,L)
def N(s,n):
    W=V(s,n).reshape(6,16)
    tr=W@np.eye(4).ravel()
    R=W@W.T-.5*np.outer(tr,tr)
    check(R.imag)
    return R.real
def reduced(n,d,mq=0.):
    # q=1, s=p0²/q² and mq=m_aux/q. U projects the external sources on TT.
    x=np.cross(n,np.eye(3)[np.argmin(abs(n))]); x/=norm(x)
    y=np.cross(n,x)
    T=np.array([np.outer(x,x)-np.outer(y,y),np.outer(x,y)+np.outer(y,x)])/np.sqrt(2)
    U=T.reshape(2,9)@V(-1,n)[:,1:,1:].reshape(6,9).T
    check(U.imag)
    U=U.real
    check(U.T@U-N(-1,n))
    N2=(N(1,n)+N(-1,n))/2-N(0,n)
    # Keep the off-shell metric TT components instead of shifting the field
    U0=(T.reshape(2,9)@V(0,n).real[:,1:,1:].reshape(6,9).T)
    U1=U0-U
    Q=np.eye(6)-d*d*(N2-U1.T@U1)
    C=(1+mq**2)*np.eye(6)-d*d*(N(0,n)-U0.T@U0)
    M=np.block([[np.eye(2),d*U1],[d*U1.T,Q]])
    H=np.block([[np.eye(2),d*U0],[d*U0.T,C]])
    for s in (.432,-.75,-2.5):
        W=s*M+H
        check(W[2:,2:]-W[2:,:2]@W[:2,2:]/(1+s)-
              ((1+s+mq**2)*np.eye(6)-d*d*N(s,n)/(1+s)))
    lam,b=eigh(H,M)
    assert min(lam)>0 and min(eigh(M,eigvals_only=True))>0
    # Alternatively invert the static constraint exchange via u.
    W=V(0,n).real
    a=W[:,0,0]-W.trace(axis1=1,axis2=2)/2
    D=.5+d*d*a@np.linalg.solve((1+mq**2)*np.eye(6)-d*d*N(0,n),a)
    check(b[:2]@b[:2].T-np.linalg.inv(M)[:2,:2])
    return np.sqrt(lam),np.sum(b[:2]**2,axis=0),D
print('direction mixing mass/q, frequencies/q, grouped weights, static response / Einstein')
for z in ([0,0,1],[1,1,0],[1,1,1],[1,2,3]):
    n=np.array(z)/norm(z)
    for d in (0,.5):
        for mq in ([0,1,10,100] if d else [0]):
            c,w,D=reduced(n,d,mq)
            labels=np.unique(c.round(9))
            grouped=np.array([sum(w[c.round(9)==k]) for k in labels])
            print(z,d,mq,fmt(c),'|',fmt(grouped),'|',fmt(2*D))
            if z==[0,0,1] and mq==0:
                check(c[[0,-1]]**2-(1+np.array([-1,1])*d*np.sqrt(2-d*d))/(1-d*d))
                check(2*D-1-2*d*d*((2/3)/(1-d*d)+(1/12)/(1+d*d/2)))
rng=np.random.default_rng(184)
for d in [.5,.99]:
    c=[]
    for z in rng.normal(size=(400,3)):
        n=z/norm(z)
        v,w,g=reduced(n,d)
        c.append([min(v),max(v),2*g])
    print('mixing',d,'sample low',fmt(np.min(c,0)),'sample high',fmt(np.max(c,0)))
