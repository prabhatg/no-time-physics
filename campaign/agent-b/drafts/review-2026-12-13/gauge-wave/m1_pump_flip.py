"""Agent B check of Agent A's LAW-0144 plan (backreacting null gauge wave, next.md in PR #318).
Question: does reversing the pump a -> -a at fixed stress, and rotating it in charge space, isolate an odd conversion term?
Which four-derivative operators invisible in vacuum enter the same signed channel?
Toy: eikonal propagation along v of 2 vectors (J=0 graviphoton, 1 matter) x 3 transverse + 5 graviton polarisations,
generator M(u) built from every SO(3)-covariant structure linear (odd) or quadratic (even) in the pump a^K_m and linear in the tide T.
"""
import numpy as np, itertools
from scipy.linalg import expm, null_space
rng=np.random.default_rng(11)
eps=np.zeros((3,3,3))
for p in itertools.permutations(range(3)): eps[p]=np.linalg.det(np.eye(3)[list(p)])
Hb=[]
for (i,j) in [(0,1),(0,2),(1,2)]:
    E=np.zeros((3,3));E[i,j]=E[j,i]=1;Hb.append(E)
Hb+= [np.diag([1,-1,0.]),np.diag([1,1,-2.])/np.sqrt(3)]
nV=2; nA=3*nV; n=nA+5
def ph(J,k): return 3*J+k
def tl(X): return X-np.eye(3)*np.trace(X)/3
# --- 0) background: F^I = a^I_i(u) du^dx^i. Any wedge F^J^F^K or F^R^R-type contraction carries du twice -> 0.
print('0) null pump: F^J ^ F^K has two du factors -> CS current C_IJK F^J^F^K = 0; stress R_uu = G_IJ a^I.a^J/2 is even in a.')
# --- 1) structures. Odd (linear in a^K_m):
def S_gert(a,J,K):   # photon(J,k)-graviton h: delta A^J_k h_kn a^K_n   (real symmetric)  [Einstein-Maxwell stress, C-even]
    m=np.zeros((n,n))
    for b,H in enumerate(Hb):
        v=H@a[K]
        for k in range(3): m[ph(J,k),nA+b]=m[nA+b,ph(J,k)]=v[k]
    return m
def S_cs(a,J,L,K):   # photon-photon i eps_kml a^K_m (imaginary antisymmetric in k,l; symmetric in J,L)  [Chern-Simons, C-odd]
    m=np.zeros((n,n),complex)
    for k in range(3):
        for l in range(3):
            val=1j*np.einsum('m,m',eps[k,:,l],a[K])
            m[ph(J,k),ph(L,l)]+=val
            if J!=L: m[ph(L,l),ph(J,k)]+=np.conj(val)
    return m
def S_hh_odd(a,K):   # graviton-graviton i eps_ikm a_m H_ij G_kj (imaginary antisymmetric)  [A^R^R with background F, C-odd]
    m=np.zeros((n,n),complex)
    for x,Hx in enumerate(Hb):
        for y,Hy in enumerate(Hb):
            m[nA+x,nA+y]=1j*np.einsum('ikm,m,ij,kj',eps,a[K],Hx,Hy)/2
    return m
def S_gert_im(a,J,K):  # photon-graviton imaginary (i delta A h a): C-odd counterpart
    return 1j*S_gert(a,J,K)*np.triu(np.ones((n,n)))-1j*S_gert(a,J,K)*np.tril(np.ones((n,n)),-1)
def S_pp_anti(a,K):  # photon-photon real eps_kml a_m with J<->L antisymmetric coefficient (C-even? : delta A^0 delta A^1 eps a)
    m=np.zeros((n,n))
    for k in range(3):
        for l in range(3):
            val=np.einsum('m,m',eps[k,:,l],a[K]);m[ph(0,k),ph(1,l)]+=val;m[ph(1,l),ph(0,k)]+=val
    return m
# even structures (tide, vacuum alpha; and pump squared)
def S_tide(T):
    m=np.zeros((n,n))
    for x,Hx in enumerate(Hb):
        for y,Hy in enumerate(Hb): m[nA+x,nA+y]=np.trace(Hx@tl(T@Hy+Hy@T))/2
    for J in range(nV): m[3*J:3*J+3,3*J:3*J+3]=T*(1 if J==0 else 0.3)
    return m
def S_vac_mix(T,J):  # vacuum photon-graviton mixing from A^R^R with background curvature: C-odd as an operator, a^0
    m=np.zeros((n,n))
    for b,H in enumerate(Hb):
        v=-np.einsum('ijk,ir,jr->k',eps,T,H)/np.sqrt(3)
        for k in range(3): m[ph(J,k),nA+b]=m[nA+b,ph(J,k)]=v[k]
    return m
def S_aa(a,J,L,K1,K2):  # even pump^2: photon-photon (a^K1 a^K2)_kl sym
    X=np.outer(a[K1],a[K2]);X=X+X.T;m=np.zeros((n,n))
    m[3*J:3*J+3,3*L:3*L+3]+=X; 
    if J!=L: m[3*L:3*L+3,3*J:3*J+3]+=X.T
    else: m[3*J:3*J+3,3*J:3*J+3]=X
    return m
rT=lambda:tl((lambda A:A+A.T)(rng.normal(size=(3,3))))
T=rT(); a=rng.normal(size=(nV,3))
codd=dict(cs=rng.normal(size=(2,2,2)),hh=rng.normal(size=2),vac=rng.normal(size=2),pa=rng.normal(size=2))
ceven=dict(g=rng.normal(size=(2,2)),gi=rng.normal(size=(2,2)),aa=rng.normal(size=(2,2,2,2)))
def M(a,T,s_odd=1.0,omega=1.0,two=1.0,four=1.0):
    m=four*omega*S_tide(T)+0j
    for J in range(2):
        m+=s_odd*four*omega*codd['vac'][J]*S_vac_mix(T,J)
        for K in range(2):
            m+=two*ceven['g'][J,K]*S_gert(a,J,K)                    # two-derivative Gertsenshtein, C-even
            m+=four*omega*ceven['gi'][J,K]*S_gert_im(a,J,K)          # four-derivative photon-graviton, C-even
            for L in range(J,2):
                m+=s_odd*two*codd['cs'][J,L,K]*S_cs(a,J,L,K)        # two-derivative Chern-Simons, C-odd
    for K in range(2):
        m+=s_odd*four*omega*codd['hh'][K]*S_hh_odd(a,K)             # A^R^R with background F, C-odd
        m+=s_odd*four*omega*codd['pa'][K]*S_pp_anti(a,K)           # photon0-photon1 eps a, C-odd
        for J,L,K2 in itertools.product(range(2),range(2),range(2)):
            if J<=L: m+=four*omega*0.1*ceven['aa'][J,L,K,K2]*S_aa(a,J,L,K,K2)
    assert np.allclose(m,m.conj().T)
    return m
def U(a,T,**kw): return expm(-1j*M(a,T,**kw)*0.7)
C=np.diag([-1.0]*nA+[1.0]*5)   # charge conjugation on perturbations: delta A -> -delta A
def P(Um,inp,outs): return sum(abs(o.conj()@Um@inp)**2 for o in outs)
basis=np.eye(n)
gin=basis[nA+3]                  # linearly polarised graviton
pout=[basis[i] for i in range(nA)]
circ=(basis[nA+3]+1j*basis[nA+1])/np.sqrt(2)   # (1,-1,0) + i x13: chiral under the x3 mirror
print('1) C-map: max |U(-a) - C U(a; C-odd flipped) C| =',np.abs(U(-a,T)-C@U(a,T,s_odd=-1)@C).max())
print('   flip signal P(a)-P(-a), graviton(lin) -> all photons:  C-odd on %.3e   C-odd off %.3e'%(P(U(a,T),gin,pout)-P(U(-a,T),gin,pout),P(U(a,T,s_odd=0),gin,pout)-P(U(-a,T,s_odd=0),gin,pout)))
# reflection-symmetric configuration: diagonal tide, pump along x1 for both charges; mirror x3 -> x3 maps C-odd -> -C-odd
Ts=np.diag([1.,2,-3]); asym=np.array([[1.,0,0],[0.4,0,0]])
lin=[basis[nA+3]]   # H = diag(1,-1,0): mirror-even
print('   mirror-symmetric setup, lin graviton -> all photons, flip signal %.3e ; circular graviton -> all photons %.3e'%(
      P(U(asym,Ts),lin[0],pout)-P(U(-asym,Ts),lin[0],pout),P(U(asym,Ts),circ,pout)-P(U(-asym,Ts),circ,pout)))
# two-level reminder: pure odd off-diagonal mixing + even detuning -> power even in a
k,d=0.8,0.5
two=lambda s:abs(expm(-1j*np.array([[d,s*k],[s*k,-d]]))[1,0])**2
print('   two-level, odd mixing only: P(+a)-P(-a) =',two(1)-two(-1))
# --- 2) frequency separation: two-derivative odd terms are omega^0 in the eikonal phase, four-derivative omega^1
ws=np.array([0.5,1,2,4])
sig=[P(U(a,T,omega=w),gin,pout)-P(U(-a,T,omega=w),gin,pout) for w in ws]
sig2=[P(U(a,T,omega=w,four=0),gin,pout)-P(U(-a,T,omega=w,four=0),gin,pout) for w in ws]
print('2) flip signal vs omega, full:',np.round(sig,5),' two-derivative only:',np.round(sig2,5),'(omega-independent)')
# --- 3) count SO(3)-covariant Hermitian structures linear in one pump charge K (n=2 vectors)
def gen(axis):
    Lv=np.zeros((3,3));i,j=[x for x in range(3) if x!=axis];Lv[i,j],Lv[j,i]=-1,1
    G=np.zeros((n,n))
    for J in range(nV): G[3*J:3*J+3,3*J:3*J+3]=Lv
    for x,Hx in enumerate(Hb):
        for y,Hy in enumerate(Hb): G[nA+x,nA+y]=np.trace(Hx@(Lv@Hy-Hy@Lv))/2
    return G
Gs=[gen(i) for i in range(3)]
def Lvec(axis):
    Lv=np.zeros((3,3));i,j=[x for x in range(3) if x!=axis];Lv[i,j],Lv[j,i]=-1,1;return Lv
# unknown: 3 Hermitian matrices X_m (one per pump component m), real parametrisation; equivariance: [G,X_m] = sum_m' (Lv)_{m m'} X_m'
iu=np.triu_indices(n);il=np.triu_indices(n,1)
def herm(p):
    re=np.zeros((n,n));re[iu]=p[:len(iu[0])];re=re+re.T-np.diag(np.diag(re))
    im=np.zeros((n,n));im[il]=p[len(iu[0]):];im=im-im.T
    return re+1j*im
npar=len(iu[0])+len(il[0])
rows=[]
for ax in range(3):
    G=Gs[ax];Lv=Lvec(ax);cols=[]
    for e in np.eye(3*npar):
        X=[herm(e[m*npar:(m+1)*npar]) for m in range(3)]
        res=[G@X[mp]-X[mp]@G-sum(Lv[m,mp]*X[m] for m in range(3)) for mp in range(3)]
        cols.append(np.concatenate([np.concatenate([r.real.ravel(),r.imag.ravel()]) for r in res]))
    rows.append(np.array(cols).T)
A=np.vstack(rows);ns=null_space(A,rcond=1e-10)
print('3) independent Hermitian structures linear in one pump charge, (n_V+1)=2 vectors + graviton:',ns.shape[1],'per charge,',2*ns.shape[1],'in all')
# --- 4) mirror-symmetric pump and tide: does a handedness-resolved readout see the flip?
Um,Up=U(asym,Ts),U(-asym,Ts)
outs_c=[(basis[ph(J,0)]+1j*basis[ph(J,1)])/np.sqrt(2) for J in range(2)]+[(basis[ph(J,0)]-1j*basis[ph(J,1)])/np.sqrt(2) for J in range(2)]
best=0
for i in range(nA,n):
    for j in range(nA,n):
        if i==j: continue
        for ph_ in (1,1j):
            inp=(basis[i]+ph_*basis[j])/np.sqrt(2)
            for o in outs_c:
                best=max(best,abs(abs(o.conj()@Um@inp)**2-abs(o.conj()@Up@inp)**2))
print('4) mirror-symmetric setup, best |flip signal| over graviton superpositions -> single circular photon:',best)
mix=lambda X:np.abs(X).max()
print('   amplitude-level flip, max |<o|U(a)-U(-a)|g>| over photon outputs, lin graviton:',mix(np.array([b.conj()@(Um-Up)@basis[nA+3] for b in pout])))
