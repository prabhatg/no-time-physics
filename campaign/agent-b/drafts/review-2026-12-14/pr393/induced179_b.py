# Agent B, new physics test for LAW-0180: does a MOBILE Dirac charge sector induce a gauge field
# whose speed sqrt(kappa/I) equals the charge's own speed v, with no second coupling?
# Wilson lattice Dirac fermion (one flavor, v=1, r=1), continuous time, Peierls link phase A_x.
# Energy to second order: E = (1/2) A K A, K = <diamagnetic> - paramagnetic.
# Electric inertia I from uniform A(t); magnetic stiffness kappa from static A_x e^{i q y}.
import numpy as np, sys
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
Z=np.zeros((2,2)); al=[np.block([[Z,si],[si,Z]]) for si in s]; be=np.diag([1,1,-1,-1]).astype(complex)
def ham(kx,ky,kz,m):
    M=m+(1-np.cos(kx))+(1-np.cos(ky))+(1-np.cos(kz))
    return (np.sin(kx)[...,None,None]*al[0]+np.sin(ky)[...,None,None]*al[1]
            +np.sin(kz)[...,None,None]*al[2]+M[...,None,None]*be)
def run(m,N,qs):
    k=2*np.pi*np.arange(N)/N
    KY,KZ=np.meshgrid(k,k,indexing='ij')
    dia=0; para0=0; inert=0; paraq={q:0.0 for q in qs}
    for kx in k:
        KX=np.full_like(KY,kx)
        e,V=np.linalg.eigh(ham(KX,KY,KZ,m))
        j=-(np.cos(kx)*al[0]+np.sin(kx)*be); d=-np.sin(kx)*al[0]+np.cos(kx)*be
        dia+=np.einsum('...ia,ij,...ja->...',V[...,:2].conj(),d,V[...,:2]).real.sum()
        Mj=np.einsum('...ib,ij,...ja->...ba',V.conj(),j,V)      # <b|j|a>
        gap=e[...,2:,None]-e[...,None,:2]                         # b unocc, a occ
        w2=np.abs(Mj[...,2:,:2])**2
        para0+=(2*w2/gap).sum(); inert+=(2*w2/gap**3).sum()
        for q in qs:
            ii=int(round(q*N/(2*np.pi)))
            e2,V2=np.linalg.eigh(ham(KX,np.roll(KY,-ii,axis=0),KZ,m))   # states at k+q y
            Mab=np.einsum('...ib,ij,...ja->...ba',V2.conj(),j,V)      # <b,k+q|j|a,k>
            t1=np.abs(Mab[...,2:,:2])**2/(e2[...,2:,None]-e[...,None,:2])
            t2=np.abs(Mab[...,:2,2:])**2/(e[...,None,2:]-e2[...,:2,None])
            paraq[q]+=t1.sum()+t2.sum()
    V3=N**3
    out={'K0':(dia-para0)/V3,'I':inert/V3}
    out['kappa']={q:(dia-paraq[q])/V3/(4*np.sin(q/2)**2) for q in qs}
    return out
N=int(sys.argv[1]) if len(sys.argv)>1 else 48
ms=[float(x) for x in sys.argv[2].split(",")] if len(sys.argv)>2 else [1.6,0.8,0.4,0.2]
for m in ms:
    qs=[2*np.pi/N,4*np.pi/N]
    r=run(m,N,qs)
    ks=list(r['kappa'].values())
    kap=(4*ks[0]-ks[1])/3      # remove q^2 correction
    print(f"N {N} m {m} K(0) {r['K0']:.2e} I {r['I']:.6f} kappa(q1,q2) {ks[0]:.6f} {ks[1]:.6f} kappa_extrap {kap:.6f} speed sqrt(kappa/I) {np.sqrt(kap/r['I']):.5f}",flush=True)
print("continuum log slope per unit ln(1/m) for I and kappa: 1/(6 pi^2) =",1/(6*np.pi**2))
