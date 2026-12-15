"""Agent B: LAW-0192's conservation condition is an on-shell condition.
Identity: K[P_v,D]K = a b^+ - b a^+, a=K e_v, b=K D e_v.  It vanishes iff b = lam_v a with lam_v real,
i.e. K (D - Lam) e_v = 0 with a real diagonal Lam: the commutator must solve the field equation
(D - Lam) phi = 0 with a site-dependent mass.  So the obstruction says the commutator solves no
local field equation.  Test whether that is a discreteness (high-mode) effect:
2D diamond sprinkling, K = i(G - G^T) with G = C/2 (Johnston's massless 2D causal-set Green function,
the same base as LAW-0192), D = Hermitian part of Sorkin's 2D causal-set d'Alembertian B.
Keep only eigenmodes of K with |lambda| >= tau*max (the standard SJ truncation) and measure the
normalized on-shell residual on interior columns with the best real Lam per column.
Control: random Hermitian D with the same sparsity and diagonal.  Usage: python onshell_b.py N seeds"""
import sys, numpy as np
N=int(sys.argv[1]); seeds=int(sys.argv[2]); rng=np.random.default_rng(192)
def sprinkle():
    u=rng.uniform(0,1,(N,2)); t=(u[:,0]+u[:,1])-1; x=(u[:,0]-u[:,1])   # uniform in diamond |t|+|x|<=1
    o=np.argsort(t); return np.column_stack([t,x])[o]
def resid(Kt,D,cols):
    num=den=0.
    for v in cols:
        a=Kt[:,v]; b=Kt@D[:,v]; lam=np.real(np.vdot(a,b))/np.vdot(a,a).real
        num+=np.linalg.norm(b-lam*a)**2; den+=np.linalg.norm(b)**2
    return np.sqrt(num/den)          # 0: on-shell with some mass; 1: no overlap
taus=[0,1e-3,1e-2,3e-2,1e-1]
out={'sorkin':[], 'random':[]}
for s in range(seeds):
    X=sprinkle(); dt=X[None,:,0]-X[:,None,0]; dx=np.abs(X[None,:,1]-X[:,None,1])
    C=((dt>0)&(dt>dx)).astype(float)                 # C[i,j]: i before j
    n=(C@C)                                          # elements strictly between i and j
    rho=N/2.0
    B=np.zeros((N,N))                                # B[j,i] acts on past i of j (row = later)
    for k,c in ((0,1.),(1,-2.),(2,1.)): B+=c*((C>0)&(n==k)).T
    B=4*rho*(B-0.5*np.eye(N))
    D=(B+B.T)/2
    R=D.copy(); mask=(D!=0)&~np.eye(N,dtype=bool); w=rng.normal(size=(N,N)); w=(w+w.T)/2
    R[mask]=w[mask]*np.abs(D[mask]).mean()
    K=1j*0.5*(C-C.T); lam,V=np.linalg.eigh(K)
    cols=np.flatnonzero(np.abs(X[:,0])+np.abs(X[:,1])<=0.6)
    for name,DD in (('sorkin',D),('random',R)):
        row=[]
        for tau in taus:
            keep=np.abs(lam)>=tau*np.abs(lam).max(); Vk=V[:,keep]
            Kt=(Vk*lam[keep])@Vk.conj().T
            row.append(resid(Kt,DD,cols))
        out[name].append(row)
    print(s,'kept modes',[int((np.abs(lam)>=t*np.abs(lam).max()).sum()) for t in taus],flush=True)
print('N',N,'interior columns',len(cols),'truncation tau',taus)
for name in out:
    a=np.array(out[name]); print('%-7s residual mean'%name,np.round(a.mean(0),4),'sd',np.round(a.std(0),4))
