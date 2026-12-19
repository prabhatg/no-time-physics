"""Condition on the Poisson count. Test the trace bounds and finite area dressing."""
from history import ck,log,np
from scipy.special import j0
from math import prod,factorial
from scipy.linalg import solve_triangular
def absolute(J):
    x,v=np.linalg.eigh(1j*J)
    return ((v*np.abs(x))@v.conj().T).real
def test(n,r):
    eye=np.eye(n)
    s=np.sign(np.subtract.outer(np.arange(n),np.arange(n)))
    t=s[np.ix_(r,r)]
    C=((s+t)>0).astype(float)
    J=(s+t)/4
    K=C/2
    V=absolute(J)/2
    M=eye+K/n
    L=solve_triangular(M,eye,lower=True)
    A=L@K
    B=A-A.T
    ck(B,L@J@L.T,1e-8)
    W=L@V@L.T
    P=(eye+C@C.T)/4
    Y=L@P@L.T
    ck(Y,(L@L.T+4*n*n*(eye-L)@(eye-L).T)/4,1e-8)
    assert np.linalg.eigvalsh(W-.5j*B).min()>-1e-8
    ii=r.argsort()
    ck(np.linalg.inv(M[np.ix_(ii,ii)]),L[np.ix_(ii,ii)],1e-8)
    return [np.trace(V)/n,np.trace(W)/n,np.trace(absolute(B))/(2*n),np.trace(P)/n,np.trace(Y)/n,W.mean(),Y.mean(),L.sum()/n]
rng=np.random.default_rng(31501)
for n in [8,16,32,64,128,256]:
    upper=np.abs(1/np.tan((np.arange(n)+.5)*np.pi/n)).mean()/4
    target=sum((-1/(2*n))**k*prod(range(n-k,n))/factorial(k+1)**2 for k in range(min(n,25)))
    rows=[]
    for i in range(32):
        y=test(n,rng.permutation(n))
        assert y[0]<=upper+1e-9 and y[2]<=y[1]+1e-9
        rows.append(y)
        log('sample',n,i,*y)
    m,e=np.mean(rows,0),np.std(rows,0,ddof=1)/np.sqrt(32)
    log('mean n upper drive-target then means',n,upper,target,*m)
    log('se',n,*e)
    assert m[0]+6*e[0]>=upper/2 and abs(m[-1]-target)<6*e[-1]+1e-8
    assert abs(m[3]-(1+(n-1)/4)/4)<6*e[3]+1e-8
def endpoint(pts,d):
    v=pts[pts[:,0].argsort(),1]
    u=np.ones(len(v))
    for i in range(len(v)):u[i]-=u[:i][v[:i]<v[i]].sum()/(2*d)
    return 1-u.sum()/(2*d)
for d in [8,32,128]:
    for b in [1,4,16]:
        x=[]
        for j in range(512):
            pts=rng.random((rng.poisson(d),2))*[b*np.sqrt(2),np.sqrt(2)/b]
            q=endpoint(pts,d)
            if j<10:ck(q,endpoint(pts*[16,1/16],d))
            x.append(q)
            if j%128==127:log('endpoint block',d,b,j,sum(x[-128:]),sum(a*a for a in x[-128:]))
        m,e=np.mean(x),np.std(x,ddof=1)/np.sqrt(len(x))
        if b==1:y,z=m,e
        log('endpoint',d,b,m,e,(m-y)/np.hypot(e,z),j0(np.sqrt(2)))
        assert abs(m-y)<6*np.hypot(e,z)+1e-8 and abs(m-j0(np.sqrt(2)))<6*e+1e-8
