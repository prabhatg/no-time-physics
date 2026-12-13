# Agent B: cone of the kappa-symmetric D-brane fermion operator (M~^{-1})^{ab} Gamma_b k_a,
# M~ = g + Gamma11 F (Martucci et al. hep-th/0504041 eq. 15-17), 4D toy with gamma5 as the chirality matrix
import numpy as np
rng=np.random.default_rng(3)
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
I2=np.eye(2); Z=np.zeros((2,2))
g0=np.block([[Z,I2],[I2,Z]]).astype(complex)*1j        # gamma^0 with (g0)^2=-1
gs=[np.block([[Z,si],[-si,Z]])*1j for si in s]         # (gi)^2=+1
flat=[g0]+[x for x in gs]
for G in flat: pass
g5=flat[0]@flat[1]@flat[2]@flat[3]; g5=g5/np.sqrt((g5@g5)[0,0])
eta=np.diag([-1.,1,1,1])
assert all(np.allclose(flat[a]@flat[b]+flat[b]@flat[a],2*eta[a,b]*np.eye(4)) for a in range(4) for b in range(4))
assert np.allclose(g5@g5,np.eye(4)) and all(np.allclose(g5@x+x@g5,0) for x in flat)
worst=0; ratio=[]
for t in range(300):
    dphi=rng.normal(size=(t%5,4))*0.4; g=eta+dphi.T@dphi
    A=rng.normal(size=(4,4))*0.35; f=A-A.T; M=g+f
    if np.linalg.det(g)>=0 or -np.linalg.det(M)<=0: continue
    # vielbein e with e^T eta e = g
    w,V=np.linalg.eigh(np.linalg.inv(eta)@g) if False else (None,None)
    L=np.linalg.cholesky(g+10*np.eye(4)) if False else None
    # construct e by Lorentzian decomposition: g = V diag(lam) V^T, one negative eigenvalue
    lam,V=np.linalg.eigh(g); order=np.argsort(lam); lam,V=lam[order],V[:,order]
    e=(np.sqrt(abs(lam))[:,None]*V.T)   # e^I_a
    Gam=[sum(e[I,a]*flat[I] for I in range(4)) for a in range(4)]   # Gamma_a = e^I_a gamma_I
    Q=np.linalg.inv(M); Qt=Q.T; Pp=(np.eye(4)+g5)/2; Pm=(np.eye(4)-g5)/2
    S=(Q+Q.T)/2
    for _ in range(3):
        # random k, then a null k of S (solve for k0)
        k=rng.normal(size=4)
        def O(k):
            vp=Q.T@k; vm=Q@k     # v^b = (M^-1)^{ab} k_a  and with (M^T)^-1
            ginv=np.linalg.inv(g)
            Gup=[sum(ginv[b,c]*Gam[c] for c in range(4)) for b in range(4)]
            # (M~^-1)^{ab}Gamma_b k_a with Gamma_b lower index: v_b contraction uses Gamma_b with v^b -> need g_bc v^c Gamma^b; use v^b Gamma_b
            return Pp@sum(vp[b]*Gam[b] for b in range(4))+Pm@sum(vm[b]*Gam[b] for b in range(4))
        d=np.linalg.det(O(k)); kSk=k@S@k
        ratio.append(abs(d)/kSk**2)
        # null k: solve quadratic in k0
        a2=S[0,0]; a1=2*S[0,1:]@k[1:]; a0=k[1:]@S[1:,1:]@k[1:]
        r=np.roots([a2,a1,a0]); r=r[np.isreal(r)].real
        for k0 in r:
            kn=np.concatenate([[k0],k[1:]]); worst=max(worst,abs(np.linalg.det(O(kn)))/np.linalg.norm(kn)**4)
print("max |det O| on open-cone null k (normalized):",worst)
ratio=np.array(ratio); print("|det O|/(k S k)^2 spread:",ratio.min(),ratio.max())
