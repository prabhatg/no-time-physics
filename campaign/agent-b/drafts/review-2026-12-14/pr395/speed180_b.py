# Agent B independent check of LAW-0180 external-response speeds sqrt(kappa/I) for
# Wilson (r=1) and Kogut-Susskind staggered lattice Dirac carriers, kinetic scale 1, half filling.
# Graded Gauss-Legendre product grid (sinh map) so small masses are resolved; k+q evaluated directly.
# kappa from K(q)-K(0) = -[para(q)-para(0)] pointwise (removes the diamagnetic term), Richardson in q.
import numpy as np, sys
s=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]],complex)]
Z2=np.zeros((2,2)); al=[np.block([[Z2,si],[si,Z2]]) for si in s]; be=np.diag([1,1,-1,-1]).astype(complex)
subl=[(a,b,c) for a in (0,1) for b in (0,1) for c in (0,1)]; sid={t:i for i,t in enumerate(subl)}
def wilson(kx,ky,kz,m):
    M=m+3-np.cos(kx)-np.cos(ky)-np.cos(kz)
    return (np.sin(kx)[...,None,None]*al[0]+np.sin(ky)[...,None,None]*al[1]+np.sin(kz)[...,None,None]*al[2]+M[...,None,None]*be)
def wilson_dkx(kx):   # dH/dkx and d2H/dkx2 (only x terms depend on kx)
    return np.cos(kx)[...,None,None]*al[0]+np.sin(kx)[...,None,None]*be
def stag(kx,ky,kz,m):
    H=np.zeros(kx.shape+(8,8),complex); ks=[kx,ky,kz]
    for t in subl:
        i0=sid[t]; H[...,i0,i0]=m*(-1)**sum(t)
        for d in range(3):
            eta=(-1)**sum(t[:d]); t2=list(t); t2[d]^=1; j0=sid[tuple(t2)]
            ph=np.exp(1j*ks[d])
            H[...,i0,j0]+=-0.5j*eta*ph; H[...,j0,i0]+=0.5j*eta*np.conj(ph)
    return H
def stag_dkx(kx):
    D=np.zeros(kx.shape+(8,8),complex)
    for t in subl:
        i0=sid[t]; t2=list(t); t2[0]^=1; j0=sid[tuple(t2)]; ph=np.exp(1j*kx)
        D[...,i0,j0]+=-0.5j*1j*ph; D[...,j0,i0]+=0.5j*(-1j)*np.conj(ph)
    return D
def grid(K,n,a):
    u,w=np.polynomial.legendre.leggauss(n)
    k=K*np.sinh(a*u)/np.sinh(a); dk=K*a*np.cosh(a*u)/np.sinh(a)*w
    return k,dk
def run(model,m,n,a,qs):
    if model=='wilson': Hf,Df,K,nb,vol=wilson,wilson_dkx,np.pi,4,(2*np.pi)**3
    else:               Hf,Df,K,nb,vol=stag,stag_dkx,np.pi/2,8,(2*np.pi)**3   # reduced zone, 8 sites per cell
    ho=nb//2; k,dk=grid(K,n,a)
    KY,KZ=np.meshgrid(k,k,indexing='ij'); WYZ=np.outer(dk,dk)
    I=0.0; dpara={q:0.0 for q in qs}
    def para(e1,V1,e0,V0,j):
        M=np.einsum('...ib,ij,...ja->...ba',V1.conj(),j,V0)
        t1=np.abs(M[...,ho:,:ho])**2/(e1[...,ho:,None]-e0[...,None,:ho])
        t2=np.abs(M[...,:ho,ho:])**2/(e0[...,None,ho:]-e1[...,:ho,None])
        return (t1.sum((-1,-2))+t2.sum((-1,-2)))
    for kx,wx in zip(k,dk):
        KX=np.full_like(KY,kx); j=Df(np.array(kx))
        e,V=np.linalg.eigh(Hf(KX,KY,KZ,m))
        M=np.einsum('...ib,ij,...ja->...ba',V.conj(),j,V)
        gap=e[...,ho:,None]-e[...,None,:ho]
        I+=wx*(WYZ*(2*np.abs(M[...,ho:,:ho])**2/gap**3).sum((-1,-2))).sum()
        p0=para(e,V,e,V,j)
        for q in qs:
            e2,V2=np.linalg.eigh(Hf(KX,KY+q,KZ,m))
            dpara[q]+=wx*(WYZ*(para(e2,V2,e,V,j)-p0)).sum()
    kap={q:-dpara[q]/vol/q**2 for q in qs}
    I/=vol
    q1,q2=qs; kx=(4*kap[q2]-kap[q1])/3
    return I,kap,kx
model=sys.argv[1]; n=int(sys.argv[2])
for m in [float(x) for x in sys.argv[3].split(',')]:
    a=np.arcsinh(40*np.pi/m)/1.0 if m<0.5 else 3.0
    pass
    qs=[m/4,m/8]
    I,kap,kx=run(model,m,n,a,qs)
    print(f"{model} n {n} m {m:g} I {I:.6f} kappa(q=m/4,m/8) {kap[qs[0]]:.6f} {kap[qs[1]]:.6f} extrap {kx:.6f} speed {np.sqrt(kx/I):.6f}",flush=True)
