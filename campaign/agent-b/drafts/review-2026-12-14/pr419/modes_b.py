"""Agent B: are the SJ modes of the order on-shell for a causal-set d'Alembertian?
2D diamond sprinkling, K = i(C - C^T)/2.  For eigenvectors psi of K (largest |lambda| = longest
wavelengths) compute ||D psi|| / ||D r|| for random unit r, restricted to interior rows, where
D is the Hermitian part of the smeared 2D Sorkin operator B_eps (nonlocality eps) or a random
Hermitian control with the same support.  Values << 1 mean the commutator's low modes satisfy
the local field equation; the conserved current of LAW-0192 then exists in that sector.
Usage: python modes_b.py N seeds"""
import sys, numpy as np
N=int(sys.argv[1]); seeds=int(sys.argv[2]); rng=np.random.default_rng(1920)
def sprinkle():
    u=rng.uniform(0,1,(N,2)); t=(u[:,0]+u[:,1])-1; x=(u[:,0]-u[:,1]); o=np.argsort(t); return np.column_stack([t,x])[o]
def sorkin(C,n,rho,eps):
    if eps is None:
        B=np.zeros_like(C)
        for k,c in ((0,1.),(1,-2.),(2,1.)): B+=c*((C>0)&(n==k))
        return 4*rho*(B.T-0.5*np.eye(len(C)))
    f=(1-eps)**n*(1-2*eps*n/(1-eps)+eps**2*n*(n-1)/(2*(1-eps)**2))
    return 4*eps*rho*(eps*(C*f).T-0.5*np.eye(len(C)))
res={}
for s in range(seeds):
    X=sprinkle(); dt=X[None,:,0]-X[:,None,0]; dx=np.abs(X[None,:,1]-X[:,None,1])
    C=((dt>0)&(dt>dx)).astype(float); n=C@C; rho=N/2.0
    inner=np.abs(X[:,0])+np.abs(X[:,1])<=0.6
    K=1j*0.5*(C-C.T); lam,V=np.linalg.eigh(K); top=np.argsort(-np.abs(lam))[:20:2]  # one of each +/- pair
    Rn=rng.normal(size=(N,40))+1j*rng.normal(size=(N,40)); Rn/=np.linalg.norm(Rn,axis=0)
    for name,eps in (('local',None),('eps=.3',.3),('eps=.1',.1),('eps=.03',.03)):
        B=sorkin(C,n,rho,eps); D=(B+B.T)/2
        for ctl in (False,True):
            DD=D
            if ctl:
                m=(D!=0)&~np.eye(N,dtype=bool); w=rng.normal(size=(N,N)); w=(w+w.T)/2; DD=D.copy(); DD[m]=w[m]*np.sqrt((D[m]**2).mean())
            base=np.linalg.norm((DD@Rn)[inner],axis=0).mean()
            r=np.linalg.norm((DD@V[:,top])[inner],axis=0)/base
            res.setdefault((name,ctl),[]).append(r)
print('N',N,'seeds',seeds,'columns: 10 longest-wavelength SJ modes; value = |D psi| / |D random| on interior')
for (name,ctl),v in res.items():
    v=np.array(v).mean(0); print('%-8s %-7s'%(name,'random' if ctl else 'sorkin'),np.round(v,3),' mean %.3f'%v.mean())
