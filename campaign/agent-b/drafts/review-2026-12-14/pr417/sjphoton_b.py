"""Agent B: does a frame-free Sorkin-Johnston (SJ) vacuum induce a Maxwell-like
photon response on a causal set, where the triangular retarded determinant gives zero?

Sprinkle N points in a 4D causal diamond |t|+r<=1. Retarded operator:
  d=4: G = a * Link matrix (Johnston's massless causal-set Green function shape)
  d=2: G = 1/2 * causal matrix
Dress each nonzero entry (i precedes j) with the straight-line Wilson phase of a
constant field omega_ab:  theta_ij = (1/2) omega_ab X_j^a X_i^b.
iDelta = i (G - G^dagger) is Hermitian; any spectral functional is gauge invariant.
Functional: trace norm sum|lambda| (the SJ 'W + W-bar' mass).
Lorentz invariance would give curvature in omega_01 (electric) equal and opposite
to curvature in omega_12 (magnetic), since F.F = 2(B^2 - E^2).
Usage: python sjphoton_b.py d N seeds
"""
import sys, numpy as np
d=int(sys.argv[1]); N=int(sys.argv[2]); seeds=int(sys.argv[3])
def sprinkle(rng):
    P=[]
    while len(P)<N:
        x=rng.uniform(-1,1,(4*N,d))
        r=np.linalg.norm(x[:,1:],axis=1)
        x=x[np.abs(x[:,0])+r<=1]
        P.extend(x.tolist())
    P=np.array(P[:N]); return P[np.argsort(P[:,0])]
def order(X):
    dt=X[None,:,0]-X[:,None,0]          # t_j - t_i
    dr=np.linalg.norm(X[None,:,1:]-X[:,None,1:],axis=2)
    return (dt>0)&(dt>=dr)              # C[i,j]: i precedes j
def links(C):
    Ci=C.astype(np.int32); two=(Ci@Ci)>0
    return C&~two
def spec(G):
    K=1j*(G-G.conj().T)
    return np.linalg.eigvalsh(K)
INT=None
def local(G):
    # tr(P W): SJ two-point function W=positive part of iDelta, summed on interior events only
    K=1j*(G-G.conj().T); w,V=np.linalg.eigh(K); pos=w>0
    return float(((np.abs(V[INT][:,pos])**2)*w[pos]).sum())
def dressed(G0,X,a,b,w):
    th=0.5*w*(np.outer(X[:,b],X[:,a])-np.outer(X[:,a],X[:,b]))  # theta_ij=1/2 w (X_j^a X_i^b - X_j^b X_i^a)
    return G0*np.exp(1j*th)
rng=np.random.default_rng(20261215)
eps=0.05 if d==4 else 0.2
rows=[]
for s in range(seeds):
    X=sprinkle(rng); C=order(X)
    G0=(1/(2*np.pi*np.sqrt(6)))*links(C).astype(float) if d==4 else 0.5*C.astype(float)
    f0=np.abs(spec(G0.astype(complex))).sum()
    INT=np.abs(X[:,0])+np.linalg.norm(X[:,1:],axis=1)<=0.5
    l0=local(G0.astype(complex))
    # gauge check: pure gauge phases leave the spectrum unchanged
    chi=rng.normal(size=N); U=np.exp(1j*chi)
    Gg=G0*np.exp(1j*(chi[:,None]-chi[None,:]))
    gerr=np.max(np.abs(np.sort(spec(Gg))-np.sort(spec(G0.astype(complex)))))
    curv={}
    for name,(a,b) in {'E01':(0,1),'B12':(1,2)} .items() if d==4 else {'E01':(0,1)}.items():
        fp=np.abs(spec(dressed(G0,X,a,b,eps))).sum(); fm=np.abs(spec(dressed(G0,X,a,b,-eps))).sum()
        fp2=np.abs(spec(dressed(G0,X,a,b,2*eps))).sum(); fm2=np.abs(spec(dressed(G0,X,a,b,-2*eps))).sum()
        curv[name]=(-fp2+16*fp-30*f0+16*fm-fm2)/(12*eps**2)
        q=[local(dressed(G0,X,a,b,k*eps)) for k in (2,1,-1,-2)]
        curv['loc'+name]=(-q[0]+16*q[1]-30*l0+16*q[2]-q[3])/(12*eps**2)
    # contrast: triangular determinant of I - G is field independent
    det_dep=abs(np.linalg.slogdet(np.eye(N)-dressed(G0,X,0,1,0.3))[1]-np.linalg.slogdet(np.eye(N)-G0)[1])
    rows.append(curv); print(s,{k:round(v,6) for k,v in curv.items()},'trnorm0',round(f0,4),'gauge_err %.1e'%gerr,'logdet_change %.1e'%det_dep,flush=True)
for k in rows[0]:
    v=np.array([r[k] for r in rows]); print(k,'mean',round(v.mean(),6),'sd',round(v.std(ddof=1)/np.sqrt(len(v)),6))
if d==4:
    for p in ('','loc'):
        r=np.array([r[p+'E01']/r[p+'B12'] for r in rows]); print(p or 'global','E/B per sample',np.round(r,3),'opposite',int((r<0).sum()),'/',len(r))
