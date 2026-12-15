# Agent B independent check of the LAW-0188 causal rank bound (own sprinkling, own search).
import numpy as np
rng=np.random.default_rng(20261215)
# 1) algebra: [[0,B],[B^H,D]] with B upper triangular, nonzero diagonal, is nonsingular with inertia (r,r)
worst=1e9
for trial in range(200):
    r=int(rng.integers(1,9)); m=r
    B=np.triu(0.3*(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r))),1)
    B+=np.diag(np.exp(1j*rng.uniform(0,6.3,r))*(0.2 if trial%2 else 1.0))
    D=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m)); D=D+D.conj().T
    M=np.block([[np.zeros((r,r)),B],[B.conj().T,D]])
    ev=np.linalg.eigvalsh(M)
    assert (ev>0).sum()==r and (ev<0).sum()==r, trial
    det=np.linalg.det(M); target=(-1)**r*abs(np.linalg.det(B))**2
    assert abs(det-target)<1e-8*max(1,abs(target))
    worst=min(worst,abs(ev).min())
print("block algebra: 200 random cases, inertia (r,r) in all; smallest |eigenvalue|",f"{worst:.2e}")
# control: a nonzero a-a (contact or spacelike) entry can lower the rank
B=np.array([[1.0]]);M=np.array([[1.0,1.0],[1.0,1.0]]);print("control with nonzero contact: rank",np.linalg.matrix_rank(M),"< 2")
# 2) own sprinkle of a 3+1 diamond of duration 2, own witness search
def sprinkle(N,d):
    P=[]
    while len(P)<N:
        x=rng.uniform(-1,1,size=(4*N,d)); x[:,0]=x[:,0]+1
        ok=np.abs(x[:,0]-1)+np.linalg.norm(x[:,1:],axis=1)<1
        P.extend(x[ok])
    return np.array(P[:N])
def order(P):
    dt=P[None,:,0]-P[:,None,0]; dx=np.linalg.norm(P[None,:,1:]-P[:,None,1:],axis=2)
    R=(dt>dx)            # R[i,j]: i precedes j
    Ri=R.astype(np.int32); between=Ri@Ri
    L=R&(between==0)
    return R,L
def witness(R,L):
    N=len(R); best=0
    comp=R|R.T
    # longest-chain height from below and from above
    idx=np.argsort(np.where(R.any(0),0,0)+0)  # placeholder
    h=np.zeros(N,int)
    for j in np.argsort(R.sum(0)):           # predecessors-count order is a linear extension
        pr=np.where(R[:,j])[0]; h[j]=h[pr].max()+1 if len(pr) else 0
    for RR,LL in [(R,L),(R.T,L.T)]:
        for k in range(h.max()+1):
            A=np.where(h==k)[0] if RR is R else np.where(h==k)[0]
            if len(A)<2: continue
            up=RR[A].any(0); up[A]=False
            U=np.where(up)[0]
            if len(U)==0: continue
            minimal=[b for b in U if not (RR[U,b].any())]
            B=np.array(minimal)
            G=comp[np.ix_(A,B)].copy()     # comparable cross pairs, all covers by construction
            assert (LL[np.ix_(A,B)]|~RR[np.ix_(A,B)])[G].all()
            rows=list(range(len(A))); cols=list(range(len(B))); r=0
            alive_r=np.ones(len(A),bool); alive_c=np.ones(len(B),bool)
            while True:
                deg=G[alive_r][:,alive_c].sum(0)
                cidx=np.where(alive_c)[0]
                one=cidx[deg==1]
                if len(one):
                    c=one[0]; rr=np.where(G[:,c]&alive_r)[0][0]
                    alive_r[rr]=False; alive_c[c]=False; r+=1; continue
                cand=cidx[deg>0]
                if len(cand)==0: break
                rdeg=(G[:,alive_c]).sum(1)*alive_r
                alive_r[np.argmax(rdeg)]=False
            best=max(best,r)
    return best
for d in [4]:
    for N in [128,256,512]:
        out=[]
        for rep in range(6):
            R,L=order(sprinkle(N,d)); out.append(2*witness(R,L))
        budget=2*int(N**(1-1/d)//2)
        print(f"d={d} N={N} budget={budget} own lower bounds 2r: {sorted(out)} all exceed budget: {all(o>budget for o in out)}")
