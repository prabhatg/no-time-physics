from sector import key,weights,sqrt,pi,np
from scipy.linalg import eigvalsh
from scipy.integrate import solve_ivp
n=4
P=key(n); idx={p:t for t,p in enumerate(P)}
j=n-np.array(P).sum(axis=1)
N=len(P)
M=np.zeros((N,N))
for k,p in enumerate(P):
    for i,v in enumerate(p):
        if v:
            q=list(p);q[i]-=1
            M[idx[tuple(q)],k]=v*sqrt((j[k]+1)/n)
M-=M.T.copy()
dist=((np.array(P)[:,None,:]-np.array(P)[None,:,:])**2).sum(axis=2)
B=np.array([float(weights(n).get(p,0)) for p in P]);B/=np.linalg.norm(B)
u=np.exp(2j*pi/3)
D=B*np.array([u**((b+2*c)%3) for a,b,c in P])
for p in [B,D]:
    chk=np.array([p[idx[b,c,a]] for a,b,c in P])
    assert np.linalg.norm(chk-(1 if p is B else u**(-n))*p)<1e-13
    assert np.max(abs(abs(p)**2-B**2))<1e-14
R=[np.outer(B,B),np.outer(D,D.conj()).real,np.diag(B**2)]
T=pi/sqrt(8+10/n)
def test(d,tol):
    def rhs(t,rho):
        rho=rho.reshape(3,N,N)
        return (M@rho-rho@M-d*dist*rho/2).ravel()
    out=solve_ivp(rhs,[0,T],np.array(R).ravel(),method='DOP853',rtol=tol,atol=tol*1e-3)
    assert out.success
    result=out.y[:,-1].reshape(3,N,N)
    for X in result:
        assert abs(np.trace(X)-1)<1e-9 and eigvalsh(X)[0]>-1e-9
    return np.array([np.diag(X) for X in result])
for d in [0,.01,.1,1,10,100]:
    probs=test(d,1e-9)
    second=test(d,1e-11)
    assert np.max(abs(probs-second))<1e-8
    print('d mean_j_fract B D counted and PrAny B D counted',d,
          *['%.8g'%v for v in [*(second@(j/n)),*second[:,j>0].sum(axis=1)]])
