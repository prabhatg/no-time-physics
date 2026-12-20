"""Closed positive Hamiltonian on fluctuating induced causal subsets."""
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.stats import binomtest
from flint import arb as R,ctx
ctx.prec=224
rng=np.random.default_rng(367775)
N=512
bits=(np.arange(N)[:,None]>>np.arange(9))&1
K=bits.reshape(N,3,3).sum(2)
T=(K+1)**.25
def point():
    while True:
        p=rng.uniform(-1,1,4)
        if abs(p[0])+np.linalg.norm(p[1:])<1:return p
def host(mode):
    xyz=np.array([[0.,0,0],[3.,0,0],[6.,0,0]])
    Q=np.array([point() for i in range(3)])
    U=[]
    for u in xyz:
        pts=Q if mode<2 else [point() for _ in range(3)]
        U.extend(pts+np.r_[0,u])
    U.extend(np.r_[s,u] for u in xyz for s in [-1,1])
    if mode==1:U.extend([[-12,3,0,0],[12,3,0,0]])
    if mode==2:
        while len(U)<51:
            y=rng.uniform([-5,-2,-2,-2],[5,8,2,2])
            if abs(y[0])+np.linalg.norm(xyz-y[1:],axis=1).min()>1: U.append(y)
    U=np.array(U)
    r=U[None,:,:]-U[:,None,:]
    M=r[:,:,0]>np.linalg.norm(r[:,:,1:],axis=2)
    assert np.all((M@M)<=M)
    return M,np.min(abs(r[:,:,0]-np.linalg.norm(r[:,:,1:],axis=2))[~np.eye(len(U),dtype=bool)])
def action(M):
    active=np.column_stack([bits,np.ones((N,len(M)-9),dtype=int)])
    S=active.sum(1)
    for i,j in zip(*M.nonzero()):
        c=active[:,M[i]&M[:,j]].sum(1)
        S+=active[:,i]*active[:,j]*np.array([-1,9,-16,8,0])[np.minimum(c,4)]
        if i in [9,11,13] and j==i+1:assert np.array_equal(c,K[:,(i-9)//2])
    # independent layer count on selected suborders
    for row in [0,17,201,511]:
        mask=active[row].astype(bool)
        Z=M[mask][:,mask].astype(int)
        cnt=(Z@Z)[Z==1]
        assert S[row]==len(Z)+np.bincount(cnt,minlength=4)[:4]@[-1,9,-16,8]
    return S
i,j=np.nonzero(1-bits)
k=i+2**j
def compute(S):
    p=np.exp(-S/100.)
    g=np.sqrt(p/p.sum())
    h=p[k]/(p[i]+p[k])
    v=-np.sqrt(h*(1-h))
    Q=coo_matrix((np.r_[h,1-h,v,v],(np.r_[i,k,i,k],np.r_[i,k,k,i])),shape=(N,N)).tocsr()
    assert np.max(abs(Q@g))<1e-13
    E,U=eigh(Q.toarray())
    assert abs(E[0])<1e-12 and E[1]>0
    means=(g*g)@T
    f=g*(T[:,0]-means[0])
    x=U[:,1:]@((U[:,1:].T@f)/E[1:])
    slope=-2*(x*g)@(T-means)/means
    return Q,E[1],x,slope,g
def certify(S,x):
    # Exact matrix on the computed finite relation, up to rigorous ball radii.
    p=[(-R(int(s))/100).exp() for s in S]
    lower=min(p)/max(p)
    tot=sum(p)
    g=[(v/tot).sqrt() for v in p]
    X=[R(float(v)) for v in x]
    T4=[R(l+1).root(4) for l in range(4)]
    t=[[T4[c] for c in column] for column in K.T]
    mean=[sum(v*r for v,r in zip(p,b))/tot for b in t]
    residual=[(r-mean[0])*a for a,r in zip(g,t[0])]
    for l,r in zip(i,k):
        h=p[r]/(p[l]+p[r])
        v=-(h*(1-h)).sqrt()
        residual[l]-=h*X[l]+v*X[r]
        residual[r]-=(1-h)*X[r]+v*X[l]
    err=2*sum(q*q for q in residual).sqrt()/lower
    ans=[-2*sum(a*(v-b)*u for a,v,u in zip(g,z,X))/b+R(0,err.upper()) for z,b in zip(t,mean)]
    return ans
def finite(Q):
    vals=[]
    for m in [-.0001,0,.0001]:
        H=Q.toarray()+np.diag(m*T[:,0])
        _,V=eigh(H,subset_by_index=[0,0])
        vals.append((V[:,0]**2)@T)
    return (vals[2]-vals[0])/.0002/vals[1]
def simulate(Q,g):
    for m in (0,.1):
        H=Q.toarray()+np.diag(m*T[:,0])
        e=g@H@g
        for t in (.25,1,4):
            v=expm_multiply(-1j*t*H,g)
            assert abs(np.vdot(v,H@v)-e)<1.e-10 and abs(np.vdot(v,v)-1)<1.e-10
            print('step',m,t,*['%.10f'%s for s in (abs(v)**2-g*g)@K])
def shape(b,c):
    r=np.array([-b,-c])
    y=np.array([1.,.5])
    a=max(0.,r@y/(r@r)) if r@r>1.e-20 else 0.
    return np.sum(((a*r-y)/.05)**2)+2
print('block Smin Smax gap lower_margin_of_input_cones local near far radius_bound pass score')
passed=0
scores=[]
for n in range(-2,32):
    M,margin=host(min(n+2,2))
    S=action(M)
    Q,gap,x,s,g=compute(S)
    vals=certify(S,x)
    a,b,c=vals
    assert a<0 and margin>1e-9
    assert max(abs(float(q)-y) for q,y in zip(vals,s))<1.e-9
    ok=b<R('-1e-8') and c<R('-1e-8') and b<=R('1.8')*c and b>=R('2.2')*c
    fail=b>R('-1e-8') or c>R('-1e-8') or b>R('1.8')*c or b<R('2.2')*c
    assert ok or fail
    if n>=0:
        passed+=int(ok)
        scores.append(shape(float(b),float(c)))
    assert max(q.rad() for q in vals)<R('1e-9')
    print(n,S.min(),S.max(),'%.7g %.4g'%(gap,margin),*['%.11f'%z for z in vals],'<1e-9',int(ok),'%.7f'%shape(float(b),float(c)))
    if n==-2:assert b.contains(0) and c.contains(0)
    if n==-1:assert b.overlaps(c)
    if n in [-1,0]:
        u=finite(Q)
        print('centered',*['%.10f'%z for z in u])
        assert abs(u-s).max()<1.e-6
        simulate(Q,g)
ci=binomtest(passed,32).proportion_ci(.99)
print('passes',passed,32,'99pct %.7f %.7f'%(ci.low,ci.high))
print('mean shape diagnostic independently optimized quantum, GR, gas','%.7g'%np.mean(scores),2,500)
